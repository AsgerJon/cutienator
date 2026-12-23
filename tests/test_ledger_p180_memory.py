"""
TestLedgerP180Memory tests the functions taking memory of Python that Qt
reads or writes as far as a count, a size or its own rules say, without a
look: memory shorter than that, and None where Qt reads or writes, are
refused with ValueError, and memory as large works as before. Cured by hand
on 2026-12-18 (the ledger's P180). The counts the tests hand over are
refused before Qt is asked: no test makes room for them.
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBuffer, QByteArray, QCborStreamReader
from cutienator.QtCore import QCborValue, QChar, QCoreApplication
from cutienator.QtCore import QDataStream, QIODevice, QList, QPoint
from cutienator.QtCore import QPointF, QRandomGenerator, QRandomGenerator64
from cutienator.QtCore import QRect, QSize, QStaticByteArrayMatcherBase
from cutienator.QtCore import QString, QStringDecoder, QStringEncoder, Qt
from cutienator.QtCore import QUuid
from cutienator.QtGui import QBitmap, QFont, QFontMetrics, QFontMetricsF
from cutienator.QtGui import QImage, QMatrix4x4, QPainter, QPixmap
from cutienator.QtGui import QRawFont, QRegion
from cutienator.QtWidgets import QApplication, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsScene, QStyleOptionGraphicsItem

#  Far more than the memory the tests hand over.
FAR = 1 << 28


class TestLedgerP180Memory(BaseTest):
  """Tests of memory shorter than what Qt reads or writes there."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _device(data: bytes = b'wxyz' * 16) -> QBuffer:
    """An open buffer holding some bytes."""
    device = QBuffer()
    device.setData(QByteArray(data))
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    return device

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DEVICES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_device_reads(self) -> None:
    """A device writes into memory as large as the count, and no more."""
    device = self._device()
    for name in ('read', 'readLine', 'peek', 'readData', 'readLineData'):
      with self.assertRaises(ValueError):
        getattr(device, name)(bytearray(3), 64)
      with self.assertRaises(ValueError):
        getattr(device, name)(None, 8)
    out = bytearray(8)
    self.assertEqual(device.peek(out, 8), 8)
    self.assertEqual(bytes(out), b'wxyzwxyz')
    self.assertEqual(device.read(out, 4), 4)
    self.assertEqual(device.read(bytearray(3), -1), -1)

  def test_device_char(self) -> None:
    """'getChar' writes one byte, and None drops it as in Qt."""
    device = self._device()
    with self.assertRaises(ValueError):
      device.getChar(bytearray(0))
    out = bytearray(1)
    self.assertTrue(device.getChar(out))
    self.assertEqual(bytes(out), b'w')
    self.assertTrue(device.getChar(None))

  def test_stream_raw_data(self) -> None:
    """'readRawData' writes as many bytes as it says."""
    stream = QDataStream(QByteArray(b'wxyz'))
    with self.assertRaises(ValueError):
      stream.readRawData(bytearray(3), 4)
    out = bytearray(4)
    self.assertEqual(stream.readRawData(out, 4), 4)
    self.assertEqual(bytes(out), b'wxyz')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CBOR # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_cbor_reader(self) -> None:
    """A reader takes memory as long as its length, and no length below
    0."""
    data = bytearray(b'\x83\x01\x02\x03')
    for length in (FAR, 5, -1):
      with self.assertRaises(ValueError):
        QCborStreamReader(data, length)
    with self.assertRaises(ValueError):
      QCborStreamReader(None, 4)
    self.assertTrue(QCborStreamReader(data, 4).isArray())
    reader = QCborStreamReader()
    with self.assertRaises(ValueError):
      reader.addData(data, FAR)
    reader.addData(data, 4)
    self.assertTrue(reader.isArray())

  def test_cbor_from_memory(self) -> None:
    """'fromCbor' reads its length, or up to a zero byte for one below 0."""
    with self.assertRaises(ValueError):
      QCborValue.fromCbor(array.array('B', [0x83, 1, 2]), FAR)
    with self.assertRaises(ValueError):
      QCborValue.fromCbor(array.array('B', [0x61, 0x41]), -1)
    found = QCborValue.fromCbor(array.array('B', [0x61, 0x41, 0]), -1)
    self.assertEqual(found.toString(), 'A')
    found = QCborValue.fromCbor(array.array('B', [0x83, 1, 2, 3]), 4)
    self.assertEqual(found.toArray().size(), 3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  RANDOM NUMBERS # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_random_seeds(self) -> None:
    """A seed of memory is as long as its length; two pieces of memory are
    no beginning and end."""
    seeds = array.array('I', [1, 2, 3])
    for made in (QRandomGenerator, QRandomGenerator64):
      for length in (FAR, 4, -5):
        with self.assertRaises(ValueError):
          made(seeds, length)
      with self.assertRaises(ValueError):
        made(seeds, array.array('I', [4]))
      self.assertEqual(made(seeds, 3).generate(), made(seeds, 3).generate())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_string_from_memory(self) -> None:
    """Letters of memory are as many as the size, or end in a zero."""
    letters = array.array('H', [65, 66, 67])
    for name in ('fromUtf16', 'fromRawData'):
      with self.assertRaises(ValueError):
        getattr(QString, name)(letters, FAR)
    with self.assertRaises(ValueError):
      QString.fromUtf16(letters, -1)
    with self.assertRaises(ValueError):
      QString.fromRawData(letters, -1)
    with self.assertRaises(ValueError):
      QString.fromUcs4(array.array('I', [65]), 2)
    self.assertEqual(QString.fromUtf16(letters, 3), 'ABC')
    self.assertEqual(
        QString.fromUtf16(array.array('H', [65, 66, 0, 67]), -1), 'AB')
    self.assertEqual(QString.fromUcs4(array.array('I', [65, 0]), -1), 'A')

  def test_string_set_utf16(self) -> None:
    """'setUtf16' reads as many letters as the size, and no size below 0."""
    for size in (FAR, -1):
      with self.assertRaises(ValueError):
        QString('a').setUtf16(array.array('H', [65, 66]), size)
    self.assertEqual(
        QString('a').setUtf16(array.array('H', [65, 66]), 2), 'AB')

  def test_encoder_append(self) -> None:
    """'appendToBuffer' writes into memory as large as 'requiredSpace'."""
    encoder = QStringEncoder(QStringEncoder.Encoding.Utf8)
    with self.assertRaises(ValueError):
      encoder.appendToBuffer(bytearray(3), 'abcd')
    with self.assertRaises(ValueError):
      encoder.appendToBuffer(None, 'ab')
    out = bytearray(encoder.requiredSpace(2))
    encoder.appendToBuffer(out, 'ab')
    self.assertEqual(bytes(out[:2]), b'ab')

  def test_decoder_one_letter(self) -> None:
    """'finalize' writes no more letters than one QChar holds."""
    decoder = QStringDecoder(QStringDecoder.Encoding.Utf8)
    decoder.decode(b'\xe2\x82')
    with self.assertRaises(ValueError):
      decoder.finalize(QChar('a'), 5)

  def test_byte_array_texts(self) -> None:
    """A length of the bytes of a text is no more than they are."""
    with self.assertRaises(ValueError):
      QByteArray(b'abc').replace(0, 1, 'xy', FAR)
    with self.assertRaises(ValueError):
      QByteArray(b'abc').replace(0, 1, 'xy', -1)
    with self.assertRaises(ValueError):
      QByteArray(b'abc').replace(0, 1, None, 2)
    with self.assertRaises(ValueError):
      QByteArray(b'abc').replace('a', FAR, 'b', 1)
    held = QByteArray(b'abc').replace(0, 1, 'xy', 2)
    self.assertEqual(bytes(held.data()), b'xybc')
    held = QByteArray(b'abc').replace('a', 1, 'zz', 2)
    self.assertEqual(bytes(held.data()), b'zzbc')
    raw = QByteArray()
    for size in (FAR, -1):
      with self.assertRaises(ValueError):
        raw.setRawData('abc', size)
    raw.setRawData('abc', 3)
    self.assertEqual(bytes(raw.data()), b'abc')
    with self.assertRaises(ValueError):
      QStaticByteArrayMatcherBase('abc', FAR)

  def test_parameter_types(self) -> None:
    """The types of a method's parameters are written one number each."""
    from cutienator.QtCore import QObject
    held = QObject()
    meta = held.metaObject()
    method = meta.method(meta.indexOfMethod('deleteLater()'))
    signal = meta.method(meta.indexOfSignal('destroyed(QObject*)'))
    with self.assertRaises(ValueError):
      signal.getParameterTypes(bytearray(3))
    with self.assertRaises(ValueError):
      signal.getParameterTypes(None)
    out = array.array('i', [0])
    signal.getParameterTypes(out)
    self.assertNotEqual(out[0], 0)
    method.getParameterTypes(None)

  def test_uuid_bytes(self) -> None:
    """A uuid is read from 16 bytes."""
    with self.assertRaises(ValueError):
      QUuid.fromBytes(b'abc')
    with self.assertRaises(ValueError):
      QUuid.fromBytes(None)
    found = QUuid.fromBytes(bytes(range(16)))
    self.assertEqual(found.toString(),
                     '{00010203-0405-0607-0809-0a0b0c0d0e0f}')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PICTURES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_image_memory(self) -> None:
    """A picture over memory needs as many bytes as its lines take."""
    Format = QImage.Format
    with self.assertRaises(ValueError):
      QImage(b'abc', 4000, 4000, Format.Format_ARGB32)
    with self.assertRaises(ValueError):
      QImage(b'abc', 4, 3, 16, Format.Format_ARGB32)
    with self.assertRaises(ValueError):
      QImage(bytes(23), 3, 2, Format.Format_RGB888)
    self.assertTrue(QImage(None, 4, 4, Format.Format_ARGB32).isNull())
    image = QImage(bytes([1, 2, 3, 255]) * 12, 4, 3, Format.Format_ARGB32)
    self.assertEqual(image.pixel(3, 2), 0xff030201)
    image = QImage(bytes(range(12)) * 2, 3, 2, Format.Format_RGB888)
    self.assertEqual(image.bytesPerLine(), 12)
    image = QImage(bytes(range(9)) * 2, 3, 2, 9, Format.Format_RGB888)
    self.assertEqual(image.pixel(2, 1), 0xff060708)

  def test_xpm_lines(self) -> None:
    """A picture of XPM has as many lines as its first line says."""
    lines = ['2 3 2 1', 'a c #000000', 'b c #ffffff', 'ab']
    with self.assertRaises(ValueError):
      QImage(lines)
    with self.assertRaises(ValueError):
      QPixmap(lines)
    with self.assertRaises(ValueError):
      QImage([])
    self.assertTrue(QImage(['no numbers']).isNull())
    lines[0] = '2 1 2 1'
    self.assertEqual(QImage(lines).pixel(1, 0), 0xffffffff)
    self.assertEqual(QPixmap(lines).width(), 2)

  def test_image_data(self) -> None:
    """A length of picture data is no more than the memory holds."""
    for length in (FAR, -1):
      with self.assertRaises(ValueError):
        QImage.fromData(b'\x89PNG', length)
      with self.assertRaises(ValueError):
        QImage().loadFromData(b'\x89PNG', length)
    with self.assertRaises(ValueError):
      QPixmap().loadFromData(b'\x89PNG', FAR)
    self.assertFalse(QImage().loadFromData(b'\x89PNG', 4))

  def test_bitmap_data(self) -> None:
    """A bitmap reads (width + 7) / 8 bytes for each line."""
    with self.assertRaises(ValueError):
      QBitmap.fromData(QSize(4000, 4000), b'abc')
    with self.assertRaises(ValueError):
      QBitmap.fromData(QSize(-100, 5), b'abc')
    made = QBitmap.fromData(QSize(9, 2), b'\xff\x01\x00\x00')
    self.assertEqual(made.size().width(), 9)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MATRICES AND SHAPES  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_matrix_values(self) -> None:
    """A matrix reads and writes 16 numbers, or what its form says."""
    with self.assertRaises(ValueError):
      QMatrix4x4(array.array('f', [1.0, 2.0]))
    with self.assertRaises(ValueError):
      QMatrix4x4(None)
    with self.assertRaises(ValueError):
      QMatrix4x4(array.array('f', [1.0, 2.0]), 4, 4)
    with self.assertRaises(ValueError):
      QMatrix4x4().copyDataTo(array.array('f', [0.0]))
    out = array.array('f', [0.0] * 16)
    QMatrix4x4(array.array('f', range(6)), 2, 3).copyDataTo(out)
    self.assertEqual(list(out[:8]), [0.0, 3.0, 0.0, 0.0, 1.0, 4.0, 0.0, 0.0])
    QMatrix4x4(array.array('f', range(16))).copyDataTo(out)
    self.assertEqual(list(out), [float(i) for i in range(16)])

  def test_one_object_counts(self) -> None:
    """One object a program made is one, where Qt reads a count of them."""
    region = QRegion()
    with self.assertRaises(ValueError):
      region.setRects(QRect(0, 0, 4, 4), 5)
    region.setRects(QRect(0, 0, 4, 4), 1)
    self.assertEqual(region.rectCount(), 1)
    region.setRects(None, 3)
    self.assertTrue(region.isEmpty())
    image = QImage(8, 8, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    engine = painter.paintEngine()
    with self.assertRaises(ValueError):
      engine.drawPoints(QPointF(1, 1), 5)
    with self.assertRaises(ValueError):
      engine.drawRects(None, 2)
    engine.drawRects(QRect(1, 1, 2, 2), 1)
    painter.end()

  def test_font_tabs(self) -> None:
    """The places of tabs end in a zero, which Qt reads them up to."""
    metrics = QFontMetrics(QFont())
    with self.assertRaises(ValueError):
      metrics.boundingRect(QRect(0, 0, 99, 99), 0, 'a\tb', 0,
                           array.array('i', [8, 16]))
    with self.assertRaises(ValueError):
      QFontMetricsF(QFont()).size(0, 'a\tb', 0, array.array('i', [8]))
    found = metrics.boundingRect(QRect(0, 0, 99, 99), 0, 'a\tb', 0,
                                 array.array('i', [8, 16, 0]))
    self.assertGreater(found.width(), 0)

  def test_raw_font(self) -> None:
    """Glyphs are read and written as many as the count, and the indexes
    of letters are found where Qt was told there is no room."""
    font = QRawFont.fromFont(QFont())
    if not font.isValid():
      self.skipTest('no font')
    with self.assertRaises(ValueError):
      font.advancesForGlyphIndexes(array.array('I', [1]), QPointF(), 5)
    with self.assertRaises(ValueError):
      font.advancesForGlyphIndexes(array.array('I', [1, 2]), QPointF(), 2)
    with self.assertRaises(ValueError):
      font.glyphIndexesForChars(QChar('a'), 1, bytearray(3))
    out = array.array('I', [0])
    self.assertEqual(font.glyphIndexesForChars(QChar('a'), 1, out),
                     (True, 1))
    self.assertNotEqual(out[0], 0)
    advance = QPointF()
    self.assertTrue(font.advancesForGlyphIndexes(out, advance, 1))
    self.assertGreater(advance.x(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OTHER PACKAGES # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_host_address(self) -> None:
    """An address of IPv6 is read from 16 bytes."""
    from cutienator.QtNetwork import QHostAddress, QLocalSocket
    with self.assertRaises(ValueError):
      QHostAddress(b'abc')
    with self.assertRaises(ValueError):
      QHostAddress().setAddress(None)
    with self.assertRaises(ValueError):
      QHostAddress(None).toString()
    self.assertEqual(QHostAddress(bytes(range(16))).toString(),
                     '1:203:405:607:809:a0b:c0d:e0f')
    #  Since P206 it takes bytes, as every other device, and counts them
    #  itself: no count can be too great.
    with self.assertRaises(TypeError):
      QLocalSocket().writeData(b'abc', FAR)

  def test_audio_sample(self) -> None:
    """One sample is read as the format says."""
    from cutienator.QtMultimedia import QAudioFormat
    sample = QAudioFormat()
    sample.setSampleFormat(QAudioFormat.SampleFormat.Float)
    with self.assertRaises(ValueError):
      sample.normalizedSampleValue(b'a')
    sample.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    value = sample.normalizedSampleValue(array.array('h', [16383]))
    self.assertAlmostEqual(value, 0.5, places=3)

  def test_graphics_items(self) -> None:
    """Items and their options are read as many as the count."""
    image = QImage(8, 8, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    with self.assertRaises(ValueError):
      QGraphicsScene().drawItems(painter, FAR, array.array('Q', [0]),
                                 QStyleOptionGraphicsItem())
    painter.end()
    item = QGraphicsRectItem()
    with self.assertRaises(ValueError):
      item.isBlockedByModalPanel(bytearray(1))
    self.assertFalse(item.isBlockedByModalPanel(bytearray(8)))

  def test_volume_slice(self) -> None:
    """A slice of a volume is as large as the texture across the axis."""
    from cutienator.QtGraphs import QCustom3DVolume
    volume = QCustom3DVolume()
    volume.setTextureDimensions(4, 4, 4)
    with self.assertRaises(ValueError):
      volume.setSubTextureData(Qt.Axis.ZAxis, 0, bytes(64))
    images = [QImage(4, 4, QImage.Format.Format_ARGB32) for _ in range(4)]
    volume.createTextureData(QList[QImage](images))
    with self.assertRaises(ValueError):
      volume.setSubTextureData(Qt.Axis.XAxis, 2, bytes(63))
    for axis in (Qt.Axis.XAxis, Qt.Axis.YAxis, Qt.Axis.ZAxis):
      volume.setSubTextureData(axis, 1, bytes(64))
    self.assertEqual(volume.textureDataWidth(), 16)
