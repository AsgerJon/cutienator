"""
TestWaves reads and writes a file of sound with Qt's own decoder, asks the
stretches of a time range, and has a program give the memory of a picture.
By hand: Charon has no words for these, and writes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import io
import struct
import wave
from copy import copy
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QDebug, QIODevice, QRectF, QSize, Qt
from cutienator.QtGui import QColor, QImage, QPainter

from tests.kept_test import KeptTest

if 'QtMultimedia' not in Rituals.getInstalledParts():
  raise SkipTest('QtMultimedia is not installed here')

from cutienator.QtMultimedia import QAbstractVideoBuffer  # noqa: E402
from cutienator.QtMultimedia import QAudioBuffer  # noqa: E402
from cutienator.QtMultimedia import QAudioBufferOutput  # noqa: E402
from cutienator.QtMultimedia import QAudioDecoder  # noqa: E402
from cutienator.QtMultimedia import QAudioFormat, QCameraFormat  # noqa: E402
from cutienator.QtMultimedia import QMediaMetaData  # noqa: E402
from cutienator.QtMultimedia import QMediaTimeRange  # noqa: E402
from cutienator.QtMultimedia import QVideoFrame  # noqa: E402
from cutienator.QtMultimedia import QVideoFrameFormat  # noqa: E402
from cutienator.QtMultimedia import QVideoSink, QWaveDecoder  # noqa: E402

READ = QIODevice.OpenModeFlag.ReadOnly
WRITE = QIODevice.OpenModeFlag.WriteOnly
RATE, KIND = 8000, QAudioFormat.SampleFormat
SAMPLES = [((at * 37) % 2000 - 1000) * 8 for at in range(RATE // 4)]
RANGE, MAP = QMediaTimeRange.Interval, QVideoFrame.MapMode


def sound() -> bytes:
  """Gives a quarter of a second as Python's own 'wave' writes it."""
  held = io.BytesIO()
  with wave.open(held, 'wb') as file:
    file.setnchannels(1)
    file.setsampwidth(2)
    file.setframerate(RATE)
    file.writeframes(struct.pack('<%dh' % len(SAMPLES), *SAMPLES))
  return held.getvalue()


def spoken(channels: int, kind: Any) -> QAudioFormat:
  """Gives a format."""
  form = QAudioFormat()
  form.setSampleRate(RATE)
  form.setChannelCount(channels)
  form.setSampleFormat(kind)
  return form


class Picture(QAbstractVideoBuffer):
  """The memory of a picture, four pixels wide and two high."""

  def __init__(self, notes: List[Any], hasMemory: bool) -> None:
    """Its bytes are the numbers from 0, where it gives them."""
    super().__init__()
    self.hasMemory = hasMemory
    self.notes, self.held = notes, bytearray(range(32))
    self.shape = QVideoFrameFormat(
        QSize(4, 2), QVideoFrameFormat.PixelFormat.Format_BGRX8888)

  def format(self) -> QVideoFrameFormat:
    """What it is."""
    return self.shape

  def map(self, mode: Any) -> Any:
    """Gives the memory."""
    self.notes.append(('map', mode))
    data = QAbstractVideoBuffer.MapData()
    data.planeCount = 1
    if self.hasMemory:
      data.bytesPerLine = [16, 0, 0, 0]
      data.dataSize = [32, 0, 0, 0]
      data.data = [self.held, None, None, None]
    return data

  def unmap(self) -> None:
    """Takes it back."""
    self.notes.append(('unmap',))
    super().unmap()


class TestWaves(KeptTest):
  """QWaveDecoder, QMediaTimeRange.Interval, QAbstractVideoBuffer."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def memory(data: bytes, mode: Any) -> QBuffer:
    """Gives bytes that Qt reads as a file."""
    one = QBuffer()
    one.setData(QByteArray(data))
    one.open(mode)
    return one

  def decoder(self, data: bytes, mode: Any = READ) -> Any:
    """Gives a decoder, opened, with what it reads and what it told."""

    class Own(QWaveDecoder):
      """Hands on what Qt asks of a file, and notes it."""

      def __init__(self, *args: Any) -> None:
        """Nothing was asked."""
        self.notes = []  # type: List[str]
        super().__init__(*args)

      def close(self) -> None:
        """Notes it, and hands it on."""
        self.notes.append('close')
        super().close()

      def seek(self, at: int) -> bool:
        """Notes it, and hands it on."""
        self.notes.append('seek')
        return super().seek(at)

      def pos(self) -> int:
        """Notes it, and hands it on."""
        self.notes.append('pos')
        return super().pos()

      def size(self) -> int:
        """Notes it, and hands it on."""
        self.notes.append('size')
        return super().size()

      def isSequential(self) -> bool:
        """Notes it, and hands it on."""
        self.notes.append('isSequential')
        return super().isSequential()

      def bytesAvailable(self) -> int:
        """Notes it, and hands it on."""
        self.notes.append('bytesAvailable')
        return super().bytesAvailable()

    told, held = [], self.memory(data, mode)
    one = Own(held)
    one.formatKnown.connect(lambda: told.append('known'))
    one.parsingError.connect(lambda: told.append('wrong'))
    self.assertTrue(one.open(mode))
    return one, held, told

  def test_read(self) -> None:
    """What Python wrote as sound Qt reads as sound."""
    one, held, told = self.decoder(sound())
    self.assertEqual(told, ['known'])
    self.assertIs(one.getDevice(), held)
    self.assertEqual(one.audioFormat(), spoken(1, KIND.Int16))
    self.assertEqual((one.size(), one.duration()), (2 * len(SAMPLES), 250))
    self.assertFalse(one.isSequential())
    #  Where it stands is where the file stands: behind the heading.
    self.assertEqual((one.pos(), QWaveDecoder.headerLength()), (44, 44))
    self.assertEqual(one.bytesAvailable(), 2 * len(SAMPLES))
    first = bytes(one.read(200))
    self.assertEqual([*struct.unpack('<100h', first)], SAMPLES[:100])
    self.assertEqual(one.pos(), 244)
    self.assertTrue(one.seek(44 + 2 * 1000))
    place = bytearray(20)
    #  Only whole samples: 9 bytes are 4 of them and a half.
    self.assertEqual(one.readData(place, 9), 8)
    self.assertEqual(
        [*struct.unpack('<4h', bytes(place[:8]))], SAMPLES[1000:1004])
    self.assertEqual(bytes(place[8:]), bytes(12))
    one.close()
    self.assertFalse(one.isOpen())
    self.assertLessEqual({
        'close', 'seek', 'pos', 'size', 'isSequential', 'bytesAvailable'},
        {*one.notes})

    class Line(QBuffer):
      """Can only be read from one end to the other."""

      def isSequential(self) -> bool:
        """Yes."""
        return True

    #  The decoder is as what it reads.
    line = Line()
    self.assertTrue(type(one)(line).isSequential())

  def test_opened_by_a_program(self) -> None:
    """A class of a program may say how it is opened."""
    #  It was refused with a TypeError until 2026-12-26 (P344).

    class Own(QWaveDecoder):
      """Notes how, and hands it on."""

      def __init__(self, held: Any) -> None:
        """It was not opened yet."""
        self.notes = []  # type: List[Any]
        super().__init__(held)

      def open(self, mode: Any) -> bool:
        """Notes how."""
        self.notes.append(mode)
        return super().open(mode)

    one = Own(self.memory(sound(), READ))
    self.assertTrue(one.open(READ))
    self.assertEqual(one.notes, [READ])
    self.assertEqual(one.duration(), 250)

  def test_decoded(self) -> None:
    """The decoder of players says how long the sound is, and how far it
    has come."""
    one, times, ends = QAudioDecoder(), [], []
    if not one.isSupported():
      raise SkipTest('this Qt decodes no sound')
    self.assertEqual((one.position(), one.duration()), (-1, -1))
    held = self.memory(sound(), READ)
    one.setSourceDevice(held)

    def take() -> None:
      """Takes what is ready."""
      started = one.read().startTime()
      times.append((started // 1000, one.position(), one.duration()))

    one.bufferReady.connect(take)
    one.finished.connect(lambda: ends.append(1))
    one.start()
    self.until(lambda: ends)
    self.assertEqual(one.error(), QAudioDecoder.Error.NoError)
    self.assertTrue(times)
    for started, position, duration in times:
      self.assertEqual((position, duration), (started, 250))

  def test_no_sound(self) -> None:
    """What is no sound has no format."""
    one, _, told = self.decoder(b'needle in the hay' * 20)
    self.assertEqual(told, ['wrong'])
    self.assertFalse(one.audioFormat().isValid())
    self.assertEqual(
        (one.size(), one.duration(), one.bytesAvailable()), (0, 0, 0))
    self.assertEqual(one.readData(bytearray(8), 8), 0)

  def test_written(self) -> None:
    """What Qt writes as sound Python reads as sound."""
    held = QBuffer()
    held.open(QIODevice.OpenModeFlag.ReadWrite)
    data = struct.pack('<200h', *SAMPLES[:200])
    one = QWaveDecoder(held, spoken(2, KIND.Int16))
    self.assertTrue(one.open(WRITE))
    self.assertEqual(one.write(QByteArray(data[:300])), 300)
    self.assertEqual(one.writeData(data[300:]), 100)
    self.assertEqual(one.size(), 444)
    one.close()
    with wave.open(io.BytesIO(bytes(held.data())), 'rb') as file:
      self.assertEqual(
          (file.getnchannels(), file.getsampwidth(), file.getframerate(),
           file.getnframes()), (2, 2, RATE, 100))
      self.assertEqual(file.readframes(100), data)
    #  Only whole numbers of 16 bits are written.
    other = QWaveDecoder(QBuffer(), spoken(1, KIND.Float))
    self.assertFalse(other.open(WRITE))

  def test_told(self) -> None:
    """The two signals, told by the program."""
    one, _, told = self.decoder(sound())
    one.parsingError.emit()
    one.formatKnown.emit()
    self.assertEqual(told, ['known', 'wrong', 'known'])

  def test_stretch(self) -> None:
    """A stretch of time from one millisecond to another."""
    one = RANGE(10, 20)
    self.assertEqual((RANGE().start(), RANGE().end()), (0, 0))
    self.assertEqual(
        [one.contains(at) for at in (9, 10, 15, 20, 21)],
        [False, True, True, True, False])
    self.assertTrue(one.isNormal())
    self.assertTrue(RANGE(5, 5).isNormal())
    back = RANGE(20, 10)
    self.assertFalse(back.isNormal())
    #  Its end before its start: the time in between is in it all the same.
    self.assertTrue(back.contains(15))
    self.assertFalse(back.contains(21))
    self.assertEqual(
        (back.normalized().start(), back.normalized().end()), (10, 20))
    moved = one.translated(-4)
    self.assertEqual((moved.start(), moved.end()), (6, 16))
    self.assertEqual((one.start(), one.end()), (10, 20))
    for same in (RANGE(one), copy(one), back.normalized()):
      self.assertTrue(same == one)
      self.assertFalse(same != one)
    for other in (RANGE(10, 21), RANGE(9, 20), back):
      self.assertFalse(other == one)
      self.assertTrue(other != one)

  def test_stretches(self) -> None:
    """Stretches come into a time range, and go out of it."""

    def found(whole: Any) -> List[Any]:
      """Gives the stretches in it."""
      return [(each.start(), each.end()) for each in whole.intervals()]

    one = QMediaTimeRange(0, 10)
    one.addInterval(RANGE(20, 30))
    self.assertEqual(found(one), [(0, 10), (20, 30)])
    #  Whole milliseconds: 11 to 19 lies against both, and makes them one.
    one += RANGE(11, 19)
    self.assertEqual(found(one), [(0, 30)])
    one.removeInterval(RANGE(5, 6))
    self.assertEqual(found(one), [(0, 4), (7, 30)])
    one -= RANGE(25, 99)
    self.assertEqual(found(one), [(0, 4), (7, 24)])
    #  One that ends before it starts is not taken.
    one.addInterval(RANGE(60, 50))
    self.assertEqual(found(one), [(0, 4), (7, 24)])

  def test_own_picture(self) -> None:
    """A frame of video reads the memory a program gives, and gives it
    back."""
    notes = []  # type: List[Any]
    with self.assertRaises(Exception):
      QAbstractVideoBuffer()
    held = Picture(notes, False)
    frame = QVideoFrame(held)
    self.assertTrue(frame.isValid())
    self.assertEqual((frame.width(), frame.height()), (4, 2))
    self.assertEqual(
        frame.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_BGRX8888)
    self.assertFalse(frame.isMapped())
    #  One plane, and no memory for it: C++ would read at the address 0.
    with self.assertRaises(ValueError):
      frame.map(MAP.ReadOnly)
    self.assertEqual(notes, [('map', MAP.ReadOnly)])
    self.assertFalse(frame.isMapped())
    #  The form is said beside it, where C++ still takes that.
    more = Picture(notes, False)
    other = QVideoFrame(more, QVideoFrameFormat(
        QSize(8, 6), QVideoFrameFormat.PixelFormat.Format_Y8))
    self.assertEqual((other.width(), other.height()), (8, 6))
    self.assertEqual(
        other.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Y8)

  def test_memory_of_a_program(self) -> None:
    """What stands in the memory a program gives is the picture."""
    held = Picture([], True)
    frame = QVideoFrame(held)
    self.assertTrue(frame.map(MAP.ReadOnly))
    self.assertEqual((frame.planeCount(), frame.bytesPerLine(0),
                      frame.mappedBytes(0)), (1, 16, 32))
    self.assertEqual(bytes(frame.bits(0))[:32], bytes(range(32)))
    frame.unmap()
    picture = frame.toImage()
    self.assertEqual((picture.width(), picture.height()), (4, 2))
    #  The bytes are blue, green, red and one more.
    self.assertEqual(
        picture.pixelColor(1, 1).getRgb()[:3], (22, 21, 20))

  def test_memory_that_is_too_small(self) -> None:
    """Each is refused before Qt reads past it: the bytes said and not
    there, lines too short, too few of them, a plane left out."""
    form = QVideoFrameFormat.PixelFormat

    class Given(QAbstractVideoBuffer):
      """Gives what the test says."""

      def __init__(self, kind: Any, **parts: Any) -> None:
        """The parts of a MapData."""
        super().__init__()
        self.kind, self.parts = kind, parts

      def format(self) -> QVideoFrameFormat:
        """Four wide and two high."""
        return QVideoFrameFormat(QSize(4, 2), self.kind)

      def map(self, mode: Any) -> Any:
        """All of them set."""
        data = QAbstractVideoBuffer.MapData()
        for name, value in self.parts.items():
          setattr(data, name, value)
        return data

    for kind, count, lines, sizes, memory, isFine in (
        (form.Format_RGBX8888, 1, [16], [32], [bytes(32)], True),
        (form.Format_RGBX8888, 1, [16], [32], [bytes(31)], False),
        (form.Format_RGBX8888, 1, [15], [32], [bytes(32)], False),
        (form.Format_RGBX8888, 1, [16], [31], [bytes(32)], False),
        (form.Format_RGBX8888, 2, [16, 16], [32, 32], [bytes(32)] * 2,
         False),
        #  All planes in one piece, and each in its own.
        (form.Format_YUV420P, 1, [4], [12], [bytes(12)], True),
        (form.Format_YUV420P, 1, [4], [11], [bytes(12)], False),
        (form.Format_NV12, 1, [4], [12], [bytes(12)], True),
        (form.Format_NV12, 1, [4], [8], [bytes(12)], False),
        (form.Format_NV12, 2, [4, 4], [8, 4], [bytes(8), bytes(4)], True),
        (form.Format_NV12, 2, [4, 4], [8, 4], [bytes(8), None], False),
        (form.Format_NV12, 2, [4, 2], [8, 4], [bytes(8), bytes(4)], False)):
      with self.subTest(kind=kind.name, lines=lines, sizes=sizes):
        #  The program keeps its buffer for as long as the frame.
        buffer = Given(kind, planeCount=count, bytesPerLine=lines,
                       dataSize=sizes, data=memory)
        frame = QVideoFrame(buffer)
        if isFine:
          self.assertTrue(frame.map(MAP.ReadOnly))
          self.assertEqual(frame.mappedBytes(0), sizes[0] if (
              count > 1 or kind is form.Format_RGBX8888) else 8)
          frame.unmap()
        else:
          with self.assertRaises(ValueError):
            frame.map(MAP.ReadOnly)

  def test_arrays_of_a_plane(self) -> None:
    """Four places each: what is not said is 0, and more are refused."""
    one, held = QAbstractVideoBuffer.MapData(), bytearray(8)
    self.assertEqual(
        (one.bytesPerLine, one.dataSize, one.data),
        ([0] * 4, [0] * 4, [None] * 4))
    one.bytesPerLine, one.dataSize, one.data = (4, 2), [8], [held, None]
    self.assertEqual(
        (one.bytesPerLine, one.dataSize), ([4, 2, 0, 0], [8, 0, 0, 0]))
    place = one.data[0]
    self.assertGreater(place, 0)
    self.assertEqual(
        QAbstractVideoBuffer.MapData(one).data, [place, None, None, None])
    for name, value in (('bytesPerLine', [1] * 5), ('dataSize', [-1]),
                        ('dataSize', [2 ** 31])):
      with self.assertRaises(ValueError):
        setattr(one, name, value)
    for name, value in (('bytesPerLine', 5), ('dataSize', ['a']),
                        ('data', ['text'])):
      with self.assertRaises(TypeError):
        setattr(one, name, value)

  def test_mapped(self) -> None:
    """What a program says of its memory, and a copy of it."""
    one = QAbstractVideoBuffer.MapData()
    self.assertEqual(one.planeCount, 0)
    one.planeCount = 2
    same = QAbstractVideoBuffer.MapData(one)
    one.planeCount = 1
    self.assertEqual((one.planeCount, same.planeCount), (1, 2))

  def test_painted(self) -> None:
    """A frame is drawn into a part of a picture. Where a color is said, what
    is left of that part is black: Qt fills it so whatever the color, which
    only a frame of nothing shows."""
    picture = QImage(4, 2, QImage.Format.Format_RGB32)
    picture.fill(QColor(200, 40, 10))
    frame, kind = QVideoFrame(picture), QVideoFrame.PaintOptions
    plain = kind()
    self.assertEqual(
        plain.backgroundColor, QColor(Qt.GlobalColor.transparent))
    self.assertEqual(
        plain.aspectRatioMode, Qt.AspectRatioMode.KeepAspectRatio)
    plain.backgroundColor = QColor(0, 0, 250)
    same = kind(plain)
    self.assertEqual(same.backgroundColor, QColor(0, 0, 250))
    self.assertEqual(same.aspectRatioMode, plain.aspectRatioMode)
    for shown, options, wanted in (
        #  Twice as wide as high, in a square of 40: 10 above and below.
        (frame, same, ((0, 0, 0), (200, 40, 10), (9, 9, 9))),
        (frame, kind(), ((9, 9, 9), (200, 40, 10), (9, 9, 9))),
        (QVideoFrame(), same, ((0, 0, 250), (0, 0, 250), (9, 9, 9)))):
      ground = QImage(60, 60, QImage.Format.Format_RGB32)
      ground.fill(QColor(9, 9, 9))
      painter = QPainter(ground)
      shown.paint(painter, QRectF(10., 10., 40., 40.), options)
      painter.end()
      found = [ground.pixelColor(*at).getRgb()[:3]
               for at in ((30, 14), (30, 30), (4, 4))]
      self.assertEqual(found, [*wanted])
    self.assertEqual(
        frame.toImage().pixelColor(2, 1).getRgb()[:3], (200, 40, 10))

  def test_handed_on(self) -> None:
    """What only Qt tells of, told by the program: a sound, a frame and a
    format come out as they went in."""
    form, told = spoken(1, KIND.Int16), []
    buffer = QAudioBuffer(QByteArray(b'\1\0\2\0'), form, 77)
    one, sink = QAudioBufferOutput(form), QVideoSink()
    one.audioBufferReceived.connect(lambda each: told.append(
        (each.startTime(), each.frameCount(), each.format() == form)))
    one.audioBufferReceived.emit(buffer)
    self.assertEqual(told, [(77, 2, True)])
    picture = QImage(4, 2, QImage.Format.Format_RGB32)
    sink.videoFrameChanged.connect(
        lambda each: told.append((each.width(), each.height())))
    sink.videoFrameChanged.emit(QVideoFrame(picture))
    self.assertEqual(told[1:], [(4, 2)])
    self.assertFalse(sink.videoFrame().isValid())
    decoder = QAudioDecoder()
    decoder.formatChanged.connect(
        lambda each: told.append(each.sampleRate()))
    decoder.formatChanged.emit(form)
    self.assertEqual(told[2:], [RATE])

  def test_written_down(self) -> None:
    """What C++ writes of a format of a camera, and of what is known of a
    film."""

    def written(one: Any) -> str:
      """Gives the text."""
      said = []
      for write in (lambda debug: debug << one, one.__rlshift__):
        data = QByteArray()
        debug = QDebug(data)
        write(debug)
        del debug
        said.append(bytes(data).decode().strip())
      self.assertEqual(said[0], said[1])
      return said[0]

    #  Text goes to QDebug between quotes.
    self.assertEqual(written(QCameraFormat()), '"QCameraFormat(null)"')
    known = QMediaMetaData()
    known.insert(QMediaMetaData.Key.Title, 'needle')
    text = written(known)
    self.assertTrue(text.startswith('QMediaMetaData{'), text)
    self.assertIn('Title', text)
    self.assertIn('needle', text)
