"""
TestLedgerDevicesHandedOver tests what was written by hand on 2026-12-15 so
that a QIODevice handed to Qt, as the QBuffer of 'QPixmap.save', is removed
once nothing uses it: until then each stayed in memory for good, with all it
held. Each device tells as it is removed. It has to be there for as long as
Qt reads or writes it, and gone after. Nothing here plays a sound, opens a
window, or reaches the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import gc
import glob
import io
import os
import sys
import tempfile
import wave
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

import cutienator
from cutienator.QtCore import QBuffer, QByteArray, QCborStreamReader
from cutienator.QtCore import QCborStreamWriter, QCoreApplication
from cutienator.QtCore import QCryptographicHash, QDataStream, QDebug
from cutienator.QtCore import QElapsedTimer, QEvent, QIODevice
from cutienator.QtCore import QIODeviceBase, QMessageAuthenticationCode
from cutienator.QtCore import QMimeDatabase, QSize, QTextStream, QUrl
from cutienator.QtCore import QXmlStreamReader, QXmlStreamWriter
from cutienator.QtGui import QImage, QImageIOHandler, QImageIOPlugin
from cutienator.QtGui import QImageReader, QImageWriter, QMovie, QPainter
from cutienator.QtGui import QPdfWriter, QPicture, QPixmap, QTextDocument
from cutienator.QtGui import QTextDocumentWriter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

_Mode = QIODeviceBase.OpenModeFlag
_GREEN = 0xff00ff00
#  A picture of two frames of one point each, as the file format has it.
_FRAME = (
  b'!\xf9\x04\x00\x01\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00'
  b'\x02\x02D\x01\x00')
_GIF = (
    b'GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff'
    b'!\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00' + _FRAME + _FRAME + b';')
_SCXML = (
  b'<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" '
  b'initial="a"><state id="a"/></scxml>')
_FORM = (
  b'<ui version="4.0"><class>W</class><widget class="QWidget" name="W"/>'
  b'</ui>')
#  The functions that still give a QIODevice away: Qt takes over what a
#  responder writes and what a cache made itself, and the others are of HTTP,
#  CoAP and MQTT, deferred.
_LEFT = [
  'QAbstractNetworkCache.insert', 'QCoapClient.post', 'QCoapClient.put',
  'QFormDataPartBuilder.setBodyDevice', 'QHttpPart.setBodyDevice',
  'QHttpServerResponder.write', 'QHttpServerResponder.write',
  'QMqttClient.setTransport', 'QNetworkDiskCache.insert',
  'QRestAccessManager.get', 'QRestAccessManager.patch',
  'QRestAccessManager.post', 'QRestAccessManager.put',
  'QRestAccessManager.sendCustomRequest',
]


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


def _sound(seconds: float) -> bytes:
  """Gives a Wave file of silence."""
  out = io.BytesIO()
  with wave.open(out, 'wb') as file:
    file.setnchannels(1)
    file.setsampwidth(2)
    file.setframerate(44100)
    file.writeframes(b'\0\0' * int(44100 * seconds))
  return out.getvalue()


class _Own(QIODevice):
  """A device of a program: reads from bytes, and notes what is written."""

  def __init__(self, data: bytes, written: List[bytes]) -> None:
    """The bytes to read, and the list to write into."""
    super().__init__()
    self.source = io.BytesIO(data)
    self.length = len(data)
    self.written = written

  def isSequential(self) -> bool:
    """Any place of it can be read."""
    return False

  def size(self) -> int:
    """How many bytes there are to read."""
    return self.length

  def seek(self, pos: int) -> bool:
    """Goes to a place."""
    self.source.seek(pos)
    return super().seek(pos)

  def readData(self, data: memoryview, maxlen: int) -> int:
    """Gives the next bytes."""
    got = self.source.read(maxlen)
    data[:len(got)] = got
    return len(got)

  def writeData(self, data: bytes) -> int:
    """Notes them."""
    if self.written is None:
      raise ValueError('full')
    self.written.append(bytes(data))
    return len(data)


class _Called:
  """Stands in for the Ugly of an object no test can have here."""

  def __init__(self, given: Any = None) -> None:
    """What each ritual gives."""
    self.given = given
    self.calls = []

  def call(self, ritual: str, *args: Any) -> Any:
    """Notes the call."""
    self.calls.append(args)
    return self.given

  @staticmethod
  def isOurs() -> bool:
    """Qt made it."""
    return False

  @staticmethod
  def isOwned() -> bool:
    """Python does not remove it."""
    return False

  @staticmethod
  def isWatched() -> bool:
    """Nobody tells when it goes."""
    return False


class TestLedgerDevicesHandedOver(BaseTest):
  """A device lives as long as Qt uses it, and no longer."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  def setUp(self) -> None:
    """No device is gone yet."""
    self._settle()
    self.gone = []

  def tearDown(self) -> None:
    """What a test left goes."""
    self._settle()

  @staticmethod
  def _settle() -> None:
    """Has Python and Qt remove what nothing needs any more."""
    gc.collect()
    for _ in range(3):
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()

  @staticmethod
  def _wait(done: Callable, limit: int = 20000) -> bool:
    """Lets Qt's events run until something is so."""
    clock = QElapsedTimer()
    clock.start()
    while clock.elapsed() < limit:
      QCoreApplication.processEvents()
      if done():
        return True
    return False  # pragma: no cover

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where a package is not on
    this machine."""
    try:
      return call()
    except NotImplementedError as error:  # pragma: no cover
      self.skipTest(str(error).split('\n')[0])

  def _noting(self, device: QIODevice, name: str) -> QIODevice:
    """Opens a device, which notes its name as it is removed."""
    device.open(_Mode.ReadWrite)
    gone = self.gone
    device.destroyed.connect(lambda *_: gone.append(name))
    return device

  def _buffer(self, data: bytes = b'', name: str = 'a') -> QBuffer:
    """An open QBuffer."""
    out = QBuffer()
    out.setData(data)
    return self._noting(out, name)

  def _own(self, data: bytes, written: Any, name: str = 'a') -> _Own:
    """An open device of Python."""
    return self._noting(_Own(data, written), name)

  def _assertGone(self, *names: str) -> None:
    """Those devices alone are gone, in whatever order."""
    self._settle()
    self.assertEqual(sorted(self.gone), [*names])

  @staticmethod
  def _picture() -> QImage:
    """A small green picture."""
    out = QImage(8, 8, QImage.Format.Format_RGB32)
    out.fill(_GREEN)
    return out

  def _png(self) -> bytes:
    """The picture as a file."""
    into = QBuffer()
    into.open(_Mode.WriteOnly)
    self.assertTrue(self._picture().save(into, 'PNG'))
    return bytes(into.data())

  #@ PUBLIC METHODS

  def test_picture_saved_and_loaded(self) -> None:
    """The device of a picture goes with the call."""
    self.assertTrue(QPixmap(8, 8).save(self._buffer(), 'PNG'))
    self._assertGone('a')
    into = self._buffer(name='b')
    self.assertTrue(self._picture().save(into, 'PNG'))
    data = bytes(into.data())
    del into
    self._assertGone('a', 'b')
    back = QImage()
    self.assertTrue(back.load(self._buffer(data, 'c'), None))
    self._assertGone('a', 'b', 'c')
    self.assertEqual(back.pixel(3, 3), _GREEN)

  def test_qpicture(self) -> None:
    """So does that of a QPicture."""
    picture = QPicture()
    painter = QPainter(picture)
    painter.drawLine(0, 0, 5, 5)
    painter.end()
    into = self._buffer()
    self.assertTrue(picture.save(into))
    data = bytes(into.data())
    del into
    self.assertTrue(QPicture().load(self._buffer(data, 'b')))
    self._assertGone('a', 'b')

  def test_image_reader(self) -> None:
    """A QImageReader holds its device until it is handed another one."""
    data = self._png()
    self.assertEqual(
        bytes(QImageReader.imageFormat(self._buffer(data, 'format'))),
        b'png')
    self._assertGone('format')
    self.gone.clear()
    reader = QImageReader(self._buffer(data))
    self._assertGone()
    self.assertEqual(reader.read().width(), 8)
    reader.setDevice(self._buffer(data, 'b'))
    self._assertGone('a')
    self.assertEqual(reader.read().pixel(1, 1), _GREEN)
    self.assertIsInstance(reader.device(), QBuffer)
    del reader
    self._assertGone('a', 'b')

  def test_image_writer(self) -> None:
    """And so does a QImageWriter, or until it is handed None."""
    into = self._buffer()
    writer = QImageWriter(into, QByteArray(b'png'))
    self.assertTrue(writer.write(self._picture()))
    self.assertTrue(bytes(into.data()).startswith(b'\x89PNG'))
    del into
    self._assertGone()
    writer.setDevice(self._buffer(name='b'))
    self._assertGone('a')
    writer.setDevice(None)
    self._assertGone('a', 'b')

  def test_data_stream(self) -> None:
    """A QDataStream writes into the device nothing else holds."""
    into = self._buffer()
    stream = QDataStream(into)
    stream << 'abc'
    self.assertEqual(bytes(into.data()), b'\0\0\0\4abc\0')
    del into
    self._assertGone()
    stream << 'abc'
    stream.setDevice(self._buffer(name='b'))
    self._assertGone('a')
    stream << 'abc'
    del stream
    self._assertGone('a', 'b')

  def test_text_stream_last_text(self) -> None:
    """What a QTextStream still holds is written as it goes, into a device
    nothing else holds."""
    written = []
    QTextStream(self._own(b'', written)) << 'abc'
    self._assertGone('a')
    self.assertEqual(written, [b'abc'])
    stream = QTextStream()
    stream.setDevice(self._own(b'', written, 'b'))
    stream << 'def'
    self._assertGone('a')
    stream.setDevice(self._own(b'', written, 'c'))
    self._assertGone('a', 'b')
    self.assertEqual(written, [b'abc', b'def'])
    stream << 'ghi'
    del stream
    self._assertGone('a', 'b', 'c')
    self.assertEqual(written, [b'abc', b'def', b'ghi'])

  def test_debug(self) -> None:
    """The copy of a QDebug holds the device both write into, and so do two
    that swap."""
    written = []
    one = QDebug(self._own(b'', written))
    two = QDebug(one)
    del one
    self._assertGone()
    two << 'abc'
    del two
    self._assertGone('a')
    self.assertEqual(b''.join(written), b'"abc" ')
    one = QDebug(self._buffer(name='b'))
    two = QDebug(self._buffer(name='c'))
    one.swap(two)
    del one
    self._assertGone('a')
    two << 'abc'
    del two
    self._assertGone('a', 'b', 'c')

  def test_xml_streams(self) -> None:
    """The two of XML."""
    into = self._buffer()
    writer = QXmlStreamWriter(into)
    writer.writeStartElement('a')
    writer.writeEndDocument()
    data = bytes(into.data())
    del into
    self._assertGone()
    writer.setDevice(self._buffer(name='b'))
    self._assertGone('a')
    del writer
    reader = QXmlStreamReader(self._buffer(data, 'c'))
    self._assertGone('a', 'b')
    self.assertTrue(reader.readNextStartElement())
    self.assertEqual(str(reader.name()), 'a')
    reader.setDevice(self._buffer(data, 'd'))
    self._assertGone('a', 'b', 'c')
    self.assertTrue(reader.readNextStartElement())

  def test_cbor_streams(self) -> None:
    """The two of CBOR."""
    into = self._buffer()
    writer = QCborStreamWriter(into)
    writer.append(5)
    data = bytes(into.data())
    self.assertEqual(data, b'\5')
    del into
    self._assertGone()
    writer.setDevice(None)
    self._assertGone('a')
    reader = QCborStreamReader(self._buffer(data, 'b'))
    self._assertGone('a')
    self.assertTrue(reader.isInteger())
    reader.setDevice(self._buffer(data, 'c'))
    self._assertGone('a', 'b')
    self.assertTrue(reader.isInteger())

  def test_hashes_and_mime_types(self) -> None:
    """What reads a device for the call alone."""
    sha = QCryptographicHash.Algorithm.Sha1
    one = QCryptographicHash(sha)
    self.assertTrue(one.addData(self._buffer(b'abc')))
    self._assertGone('a')
    self.assertEqual(
        bytes(one.result()).hex(),
        'a9993e364706816aba3e25717850c26c9cd0d89d')
    two = QMessageAuthenticationCode(sha, QByteArray(b'key'))
    self.assertTrue(two.addData(self._buffer(b'abc', 'b')))
    base, data = QMimeDatabase(), self._png()
    found = base.mimeTypeForData(self._buffer(data, 'c'))
    self.assertEqual(found.name(), 'image/png')
    found = base.mimeTypeForFileNameAndData('a', self._buffer(data, 'd'))
    self.assertEqual(found.name(), 'image/png')
    self._assertGone('a', 'b', 'c', 'd')

  def test_document_writer(self) -> None:
    """A QTextDocumentWriter."""
    page = QTextDocument()
    page.setPlainText('abc')
    into = self._buffer()
    writer = QTextDocumentWriter(into, QByteArray(b'plaintext'))
    self.assertTrue(writer.write(page))
    self.assertEqual(bytes(into.data()), b'abc')
    del into
    self._assertGone()
    writer.setDevice(self._buffer(name='b'))
    self._assertGone('a')
    self.assertTrue(writer.write(page))

  def test_movie(self) -> None:
    """A QMovie reads its device again and again."""
    movie = QMovie(self._buffer(_GIF))
    self.assertTrue(movie.isValid())
    movie.start()
    for _ in range(6):
      self._assertGone()
      movie.jumpToNextFrame()
    movie.setDevice(self._buffer(_GIF, 'b'))
    self._assertGone('a')
    self.assertTrue(movie.jumpToFrame(0))
    del movie
    self._assertGone('a', 'b')

  def test_pdf_writer(self) -> None:
    """A PDF file is whole though the painter goes first, and nothing holds
    the writer or the device but the painter."""
    written = []
    QPainter(QPdfWriter(self._own(b'', written))).drawLine(0, 0, 9, 9)
    self._assertGone('a')
    self.assertTrue(b''.join(written).rstrip().endswith(b'%%EOF'))

  def test_svg_generator(self) -> None:
    """Qt takes no other device while a QSvgGenerator is painted on."""
    from cutienator.QtSvg import QSvgGenerator
    generator = self._orSkip(QSvgGenerator)
    generator.setOutputDevice(self._buffer())
    painter = QPainter(generator)
    painter.drawLine(0, 0, 9, 9)
    generator.setOutputDevice(self._buffer(name='b'))
    self._assertGone('b')
    painter.end()
    data = bytes(generator.outputDevice().data())
    self.assertTrue(data.rstrip().endswith(b'</svg>'))
    generator.setOutputDevice(None)
    self._assertGone('a', 'b')

  def test_sax(self) -> None:
    """A QXmlSimpleReader that reads on later holds what it reads."""
    from cutienator.QtCore5Compat import QXmlInputSource, QXmlSimpleReader
    source = self._orSkip(
        lambda: QXmlInputSource(self._buffer(b'<a><b/></a>')))
    self._assertGone()
    self.assertEqual(source.data(), '<a><b/></a>')
    del source
    reader, count = QXmlSimpleReader(), 0
    self.assertTrue(reader.parse(
        QXmlInputSource(self._buffer(b'<a></a>', 'b')), True))
    self._assertGone('a')
    while reader.parseContinue() and count < 50:
      count += 1
    reader.parse(QXmlInputSource(self._buffer(b'<a></a>', 'c')), True)
    self._assertGone('a', 'b')
    del reader
    self._assertGone('a', 'b', 'c')

  def test_scxml(self) -> None:
    """A QScxmlCompiler holds the QXmlStreamReader that holds the device."""
    from cutienator.QtScxml import QScxmlCompiler, QScxmlStateMachine
    compiler = self._orSkip(
        lambda: QScxmlCompiler(QXmlStreamReader(self._buffer(_SCXML))))
    self._assertGone()
    machine = compiler.compile()
    self.assertEqual([*machine.stateNames()], ['a'])
    del compiler
    self._assertGone('a')
    other = QScxmlStateMachine.fromData(self._buffer(_SCXML, 'b'))
    self._assertGone('a', 'b')
    self.assertEqual([*other.stateNames()], ['a'])

  def test_dom(self) -> None:
    """The three forms of 'setContent'."""
    from cutienator.QtXml import QDomDocument
    one = self._orSkip(QDomDocument)
    self.assertTrue(one.setContent(self._buffer(b'<a/>'), False)[0])
    self.assertTrue(one.setContent(self._buffer(b'<a/>', 'b'), None)[0])
    self.assertTrue(one.setContent(self._buffer(b'<a/>', 'c')))
    self._assertGone('a', 'b', 'c')
    self.assertEqual(one.documentElement().tagName(), 'a')

  def test_form(self) -> None:
    """A form QUiLoader makes a widget of."""
    from cutienator.QtUiTools import QUiLoader
    loader = self._orSkip(QUiLoader)
    widget = loader.load(self._buffer(_FORM), None)
    self._assertGone('a')
    self.assertEqual(widget.objectName(), 'W')
    widget.deleteLater()

  def test_ssl(self) -> None:
    """Certificates and keys are read for the call alone."""
    from cutienator.QtNetwork import QSsl, QSslCertificate
    from cutienator.QtNetwork import QSslDiffieHellmanParameters, QSslKey
    self._orSkip(lambda: QSslCertificate(self._buffer()))
    self.assertEqual(
        len(QSslCertificate.fromDevice(self._buffer(name='b'))), 0)
    QSslKey(self._buffer(name='c'), QSsl.KeyAlgorithm.Rsa)
    QSslDiffieHellmanParameters.fromEncoded(self._buffer(name='d'))
    key, certificate = QSslKey(), QSslCertificate()
    QSslCertificate.importPkcs12(
        self._buffer(name='e'), key, certificate)
    self._assertGone('a', 'b', 'c', 'd', 'e')
    self.assertTrue(key.isNull())

  def test_network(self) -> None:
    """The reply holds what is sent, until Qt removes the reply."""
    from cutienator.QtNetwork import QNetworkAccessManager
    from cutienator.QtNetwork import QNetworkRequest
    manager = self._orSkip(QNetworkAccessManager)
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a.txt')
      reply = manager.put(
          QNetworkRequest(QUrl.fromLocalFile(path)),
          self._buffer(b'abc' * 9))
      self.assertTrue(self._wait(reply.isFinished))
      with open(path, 'rb') as file:
        self.assertEqual(file.read(), b'abc' * 9)
    self._assertGone()
    reply.deleteLater()
    self._assertGone('a')

  def test_wave_decoder(self) -> None:
    """A QWaveDecoder holds the device it was made with: Qt does nothing
    with the one of 'setIODevice'."""
    from cutienator.QtMultimedia import QAudioFormat, QWaveDecoder
    sound = self._orSkip(QAudioFormat)
    sound.setSampleRate(8000)
    sound.setChannelCount(1)
    sound.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    into = self._buffer()
    one = QWaveDecoder(into, sound)
    one.setIODevice(self._buffer(name='b'))
    self._assertGone('b')
    self.assertTrue(one.open(_Mode.WriteOnly))
    one.write(QByteArray(bytes(100)))
    one.close()
    data = bytes(into.data())
    self.assertTrue(data.startswith(b'RIFF'))
    del one, into
    self._assertGone('a', 'b')
    two = QWaveDecoder(self._buffer(data, 'c'))
    self._assertGone('a', 'b')
    del two
    self._assertGone('a', 'b', 'c')

  def test_nmea(self) -> None:
    """Qt takes the first device alone, and so does the holding."""
    from cutienator.QtPositioning import QNmeaPositionInfoSource
    from cutienator.QtPositioning import QNmeaSatelliteInfoSource
    for cls in (QNmeaPositionInfoSource, QNmeaSatelliteInfoSource):
      with self.subTest(cls=cls.__name__):
        self.gone.clear()
        mode = cls.UpdateMode.SimulationMode
        one = self._orSkip(lambda: cls(mode))
        one.setDevice(self._buffer())
        one.setDevice(self._buffer(name='b'))
        self._assertGone('b')
        self.assertIsInstance(one.device(), QBuffer)
        del one
        self._assertGone('a', 'b')

  def test_pdf_document(self) -> None:
    """A QPdfDocument reads its device as pages are drawn, until 'close'."""
    from cutienator.QtPdf import QPdfDocument
    document = self._orSkip(QPdfDocument)
    into = QBuffer()
    into.open(_Mode.WriteOnly)
    writer = QPdfWriter(into)
    painter = QPainter(writer)
    painter.drawText(99, 99, 'abc')
    writer.newPage()
    painter.drawText(99, 99, 'abc')
    painter.end()
    data = bytes(into.data())
    document.load(self._buffer(data))
    self._assertGone()
    self.assertEqual(document.pageCount(), 2)
    self.assertFalse(document.render(1, QSize(50, 70)).isNull())
    document.load(self._buffer(data, 'b'))
    self._assertGone('a')
    self.assertFalse(document.render(1, QSize(50, 70)).isNull())
    document.close()
    self._assertGone('a', 'b')

  def test_image_handler(self) -> None:
    """A QImageIOHandler of a program, and the one a plugin of Qt gives."""

    class Handler(QImageIOHandler):
      """Reads nothing."""

      def canRead(self) -> bool:
        """Never."""
        return False

      def read(self, image: QImage) -> bool:
        """Never."""
        return False

    handler = Handler()
    handler.setDevice(self._buffer())
    self._assertGone()
    self.assertIsInstance(handler.device(), QBuffer)
    plugin = QImageIOPlugin.__new__(QImageIOPlugin)
    plugin.__ugly_side__ = _Called(0)
    plugin.capabilities(self._buffer(name='b'), QByteArray(b'png'))
    self._assertGone('b')
    plugin.__ugly_side__ = _Called(handler.uglySide.getAddress())
    given = plugin.create(self._buffer(name='c'), QByteArray(b'png'))
    self.assertIs(given, handler)
    self._assertGone('a', 'b')
    del given, handler
    self._assertGone('a', 'b', 'c')

  def test_raised_while_handed_over(self) -> None:
    """What a device of a program raises as it is let go of does not leave
    the stream with a device nobody holds."""
    stream = QTextStream(self._own(b'', None))
    stream << 'abc'
    with self.assertRaises(ValueError):
      stream.setDevice(self._buffer(name='b'))
    self._assertGone()
    stream << 'abc'
    stream.flush()
    stream.setDevice(None)
    self._assertGone('a', 'b')

  def test_player(self) -> None:
    """A QMediaPlayer let go of at any moment goes on reading a device of a
    program on its own thread until Qt has removed it."""
    from cutienator.QtMultimedia import QMediaPlayer
    data = _sound(1)
    for index in range(8):
      player = self._orSkip(QMediaPlayer)
      player.setSourceDevice(self._own(data, [], 'a%d' % index))
      clock = QElapsedTimer()
      clock.start()
      self._wait(lambda: clock.elapsed() >= 4 * index)
      del player
      self._settle()
      self.assertEqual(len(self.gone), index + 1)

  def test_player_sources(self) -> None:
    """Another source lets go of the device, and a slot that raises does
    not."""
    from cutienator.QtMultimedia import QMediaPlayer
    player = self._orSkip(QMediaPlayer)
    player.setSourceDevice(self._buffer(_sound(1)))
    self._assertGone()
    player.setSourceDevice(self._buffer(_sound(1), 'b'))
    self._assertGone('a')
    player.setSource(QUrl())
    self._assertGone('a', 'b')

    def slot(*_: Any) -> None:
      """Raises."""
      raise ValueError('slot')

    player.sourceChanged.connect(slot)
    with self.assertRaises(ValueError):
      player.setSourceDevice(
          self._buffer(_sound(1), 'c'), QUrl('file:///a.wav'))
    player.sourceChanged.disconnect(slot)
    self._assertGone('a', 'b')
    player.setSourceDevice(None)
    self._assertGone('a', 'b', 'c')

  def test_player_of_qml(self) -> None:
    """A QMediaPlayer of QML holds its device though the program holds no
    cute object for it."""
    from cutienator.QtQml import QQmlApplicationEngine
    engine = self._orSkip(QQmlApplicationEngine)
    engine.loadData(QByteArray(b'import QtMultimedia\nMediaPlayer {}'))
    if not len(engine.rootObjects()):  # pragma: no cover
      self.skipTest('QML finds no QtMultimedia here')
    engine.rootObjects()[0].setSourceDevice(self._buffer(_sound(1)))
    self._assertGone()
    engine.rootObjects()[0].setSourceDevice(
        self._buffer(_sound(1), 'b'))
    self._assertGone('a')
    del engine
    self._assertGone('a', 'b')

  def test_decoder(self) -> None:
    """A QAudioDecoder reads all of a device nothing else holds."""
    from cutienator.QtMultimedia import QAudioDecoder
    decoder = self._orSkip(QAudioDecoder)
    if not decoder.isSupported():  # pragma: no cover
      self.skipTest('no plugin of this system decodes sound')
    heard, ended = [], []
    decoder.bufferReady.connect(
        lambda: heard.append(decoder.read().frameCount()))
    decoder.finished.connect(lambda: ended.append(True))
    decoder.setSourceDevice(self._own(_sound(0.5), []))
    self._assertGone()
    decoder.start()
    self.assertTrue(self._wait(lambda: ended))
    self.assertEqual(sum(heard), 22050)
    decoder.setSource(QUrl())
    self._assertGone('a')
    decoder.deleteLater()

  def test_stand_ins(self) -> None:
    """What would play a sound, or is not on every machine, with no Qt under
    it: each holds its device until the next, or until it goes."""
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestJob
    for cls in (QAudioSink, QAudioSource, QWebEngineUrlRequestJob):
      with self.subTest(cls=cls.__name__):
        self.gone.clear()
        one = cls.__new__(cls)
        one.__ugly_side__ = _Called()
        hand = one.start if cls is not QWebEngineUrlRequestJob else (
            lambda device: one.reply(QByteArray(b'text/html'), device))
        hand(self._buffer())
        self._assertGone()
        hand(self._buffer(name='b'))
        self._assertGone('a')
        del one, hand
        self._assertGone('a', 'b')

  def test_remote_nodes(self) -> None:
    """A node takes several devices, and holds each."""
    from cutienator.QtRemoteObjects import QRemoteObjectHostBase
    from cutienator.QtRemoteObjects import QRemoteObjectNode
    names = {QRemoteObjectHostBase: 'addHostSideConnection',
             QRemoteObjectNode: 'addClientSideConnection'}
    for cls, name in names.items():
      with self.subTest(cls=cls.__name__):
        self.gone.clear()
        node = cls.__new__(cls)
        node.__ugly_side__ = ugly = _Called()
        ugly.isWatched = ugly.isOurs = lambda: True
        getattr(node, name)(self._buffer())
        getattr(node, name)(self._buffer(name='b'))
        self._assertGone()
        del node
        self._assertGone('a', 'b')

  def test_those_left(self) -> None:
    """Every other function taking a QIODevice lends it."""
    folder, left = os.path.dirname(cutienator.__file__), []
    pattern = os.path.join(folder, 'Qt*', '**', '*.py')
    for path in glob.glob(pattern, recursive=True):
      with open(path, encoding='utf-8') as file:
        text = file.read()
      if 'QIODevice' not in text or '_addressOf(' not in text:
        continue
      lines = text.split('\n')
      for cls in ast.walk(ast.parse(text)):
        if not isinstance(cls, ast.ClassDef):
          continue
        for node in cls.body:
          if not isinstance(node, ast.FunctionDef):
            continue
          head = '\n'.join(lines[node.lineno - 1:node.body[0].lineno])
          body = '\n'.join(lines[node.lineno - 1:node.end_lineno])
          for arg in node.args.args:
            #  With None or without it, as Qt can do with none or not.
            if not any('%s: %s' % (arg.arg, kind) in head for kind in (
                'Optional[QIODevice]', 'QIODevice,', 'QIODevice)')):
              continue
            if '_addressOf(%s)' % arg.arg in body:
              left.append('%s.%s' % (cls.name, node.name))
    self.assertEqual(sorted(left), _LEFT)
