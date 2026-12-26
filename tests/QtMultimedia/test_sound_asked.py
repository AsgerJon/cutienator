"""
TestSoundAsked asks a decoder of sound, the memory of a picture and who
tells of devices what Qt asks of them, on objects that pass for such as Qt
made or that Qt did make. By hand: Charon has no sound, no memory and no
device to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import io
import struct
import wave
from ctypes import memmove, string_at
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QMetaMethod, QSize
from cutienator.QtCore import qInstallMessageHandler

from tests.called_by_name import asQts
from tests.charon_test import CharonTest
from tests.kept_test import KeptTest

if 'QtMultimedia' not in Rituals.getInstalledParts():
  raise SkipTest('QtMultimedia is not installed here')

from cutienator.QtMultimedia import QAbstractVideoBuffer, QAudioFormat
from cutienator.QtMultimedia import QCamera, QMediaDevices, QVideoFrame
from cutienator.QtMultimedia import QVideoFrameFormat, QWaveDecoder

READ = QIODevice.OpenModeFlag.ReadOnly
WRITE = QIODevice.OpenModeFlag.WriteOnly
MAP, PIXEL = QVideoFrame.MapMode, QVideoFrameFormat.PixelFormat
SAMPLES = [at * 11 - 5000 for at in range(1000)]
#  How long the heading of a file of sound is.
HEAD = 44


def sound() -> bytes:
  """Gives an eighth of a second as Python's own 'wave' writes it."""
  held = io.BytesIO()
  with wave.open(held, 'wb') as file:
    file.setnchannels(1)
    file.setsampwidth(2)
    file.setframerate(8000)
    file.writeframes(struct.pack('<%dh' % len(SAMPLES), *SAMPLES))
  return held.getvalue()


class Line(QBuffer):
  """Memory that can only be read from one end to the other."""

  def isSequential(self) -> bool:
    """Yes."""
    return True


class Memory(QAbstractVideoBuffer):
  """The memory of a picture, two pixels wide and two high."""

  def __init__(self) -> None:
    """Nobody asked yet."""
    super().__init__()
    self.asked, self.held = [], bytearray(range(10, 26))  # type: Any

  def format(self) -> QVideoFrameFormat:
    """What it is."""
    return QVideoFrameFormat(QSize(2, 2), PIXEL.Format_BGRX8888)

  def map(self, mode: Any) -> Any:
    """Gives it."""
    self.asked.append(mode)
    data = QAbstractVideoBuffer.MapData()
    data.planeCount = 1
    data.bytesPerLine = [8, 0, 0, 0]
    data.dataSize = [16, 0, 0, 0]
    data.data = [self.held, None, None, None]
    return data

  def unmap(self) -> None:
    """Takes it back."""
    self.asked.append('unmap')


class TestSoundAsked(KeptTest, CharonTest):
  """QWaveDecoder, QAbstractVideoBuffer, QMediaDevices and QCamera."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def decoder(self, held: QBuffer, *form: QAudioFormat) -> QWaveDecoder:
    """Gives a decoder that passes for one of Qt, not opened yet."""
    one = QWaveDecoder(held, *form)
    self.takeForQts(one)
    return one

  def test_read(self) -> None:
    """Opened it knows how much sound there is, where it stands and how
    much is left; closed it is no more than the file."""
    held, data = QBuffer(), sound()
    held.setData(QByteArray(data))
    self.assertTrue(held.open(READ))
    one, whole = self.decoder(held), 2 * len(SAMPLES)
    self.assertEqual(len(data), HEAD + whole)
    self.assertEqual((one.size(), one.bytesAvailable()), (len(data), 0))
    self.assertTrue(one.open(READ))
    self.assertTrue(one.isOpen())
    self.assertEqual((one.size(), one.pos(), one.bytesAvailable()),
                     (whole, HEAD, whole))
    self.assertFalse(one.isSequential())
    self.assertEqual([*struct.unpack('<10h', bytes(one.read(20)))],
                     SAMPLES[:10])
    self.assertEqual((one.pos(), one.bytesAvailable()),
                     (HEAD + 20, whole - 20))
    self.assertTrue(one.seek(HEAD + 1000))
    self.assertEqual((one.pos(), held.pos()), (HEAD + 1000,) * 2)
    self.assertEqual([*struct.unpack('<3h', bytes(one.read(6)))],
                     SAMPLES[500:503])
    self.assertFalse(one.seek(len(data) + 5000))
    one.close()
    self.assertFalse(one.isOpen())
    self.assertTrue(held.isOpen())
    self.assertEqual(one.size(), len(data))

  def test_read_from_a_line(self) -> None:
    """It can go back only where that which it reads can."""
    line = Line()
    self.assertTrue(self.decoder(line).isSequential())
    self.assertFalse(self.decoder(QBuffer()).isSequential())

  def test_written(self) -> None:
    """Opened to write it writes the heading, and closed how long it is
    into that. It takes numbers of 16 bits alone."""
    form, held = QAudioFormat(), QBuffer()
    form.setSampleRate(8000)
    form.setChannelCount(1)
    form.setSampleFormat(QAudioFormat.SampleFormat.Float)
    self.assertTrue(held.open(WRITE))
    self.assertFalse(self.decoder(held, form).open(WRITE))
    form.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    one = self.decoder(held, form)
    self.assertTrue(one.open(WRITE))
    self.assertEqual((one.size(), one.pos()), (HEAD, HEAD))
    words = struct.pack('<%dh' % len(SAMPLES), *SAMPLES)
    self.assertEqual(one.write(QByteArray(words)), len(words))
    one.close()
    with wave.open(io.BytesIO(bytes(held.data())), 'rb') as file:
      self.assertEqual(
          (file.getframerate(), file.getnchannels(), file.getsampwidth(),
           file.getnframes()), (8000, 1, 2, len(SAMPLES)))
      self.assertEqual(file.readframes(5000), words)

  def test_memory_of_a_program(self) -> None:
    """Who asks for the memory of a picture through Qt gets that of the
    program, and what is in it, and gives it back."""
    with asQts(Memory()) as one:
      for mode in (MAP.ReadOnly, MAP.WriteOnly):
        data = QAbstractVideoBuffer.map(one, mode)
        self.assertEqual(data.planeCount, 1)
        self.assertEqual([*data.bytesPerLine][:2], [8, 0])
        self.assertEqual([*data.dataSize][:2], [16, 0])
        self.assertEqual(
            string_at([*data.data][0], 16), bytes(range(10, 26)))
        QAbstractVideoBuffer.unmap(one)
    self.assertEqual(
        one.asked, [MAP.ReadOnly, 'unmap', MAP.WriteOnly, 'unmap'])

  def test_memory_of_qt(self) -> None:
    """The memory of a picture Qt has made is written by hand: what stands
    there then is the picture."""
    frame = QVideoFrame(QVideoFrameFormat(QSize(2, 2), PIXEL.Format_Y8))
    one = frame.videoBuffer()
    if one is None:
      self.skipTest('Qt hands out no memory of a picture here')
    self.assertFalse(one.uglySide.isOurs())
    data = one.map(MAP.ReadWrite)
    self.assertEqual(data.planeCount, 1)
    line, size = [*data.bytesPerLine][0], [*data.dataSize][0]
    self.assertGreaterEqual(line, 2)
    self.assertGreaterEqual(size, 2 * line)
    words = bytes(at % 251 for at in range(size))
    memmove([*data.data][0], words, size)
    one.unmap()
    self.assertTrue(frame.map(MAP.ReadOnly))
    self.assertEqual((frame.bytesPerLine(0), frame.mappedBytes(0)),
                     (line, size))
    self.assertEqual(bytes(frame.bits(0))[:size], words)
    frame.unmap()

  def heardBy(self, one: QMediaDevices) -> List[str]:
    """Gives of what classes those are whose signals come to an object, one
    for each signal, as Qt writes it for whoever looks for a fault."""
    said = []  # type: List[str]
    before = qInstallMessageHandler(lambda *args: said.append(args[-1]))
    try:
      one.dumpObjectInfo()
    finally:
      qInstallMessageHandler(before)
    self.assertIn('  SIGNALS IN', said)
    return [line.split('<--')[1].rpartition('::')[0].strip()
            for line in said if '<--' in line]

  def test_devices(self) -> None:
    """An object listens to the devices of this machine once it is told that
    somebody listens to it, and to no more of them than he does. Told more
    than once, it hears of each change once."""
    one = QMediaDevices()
    self.takeForQts(one)
    meta = one.metaObject()
    #  A function that is no signal of a device changes nothing.
    one.connectNotify(QMetaMethod())
    self.assertEqual(self.heardBy(one), [])
    for count, name in enumerate(('Outputs', 'Inputs'), 1):
      signal = meta.method(meta.indexOfSignal('audio%sChanged()' % name))
      self.assertTrue(signal.isValid())
      for _ in range(3):
        one.connectNotify(signal)
        heard = self.heardBy(one)
        self.assertEqual(len(heard), count, heard)
        #  Each system has a class of its own for them.
        self.assertTrue(all('AudioDevices' in kind for kind in heard), heard)

  def test_no_camera(self) -> None:
    """Without a camera the time a picture takes is not known, and nothing
    is brought into sight."""
    one = QCamera()
    if one.isAvailable():
      self.skipTest('there is a camera')
    self.assertEqual(one.exposureTime(), -1.)
    before = one.focusDistance()
    one.setFocusDistance(.25)
    self.assertEqual(one.focusDistance(), before)
