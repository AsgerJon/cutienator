"""
TestSoundInFiles reads sound from files that Python has written, and plays
none. By hand: Charon leaves what works on files and devices to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import unittest
import wave

from cutienator.QtCore import QCoreApplication, QEventLoop, QTimer, QUrl
from cutienator.QtMultimedia import QAudioDecoder, QAudioFormat
from cutienator.QtMultimedia import QMediaDevices

from tests.in_folder import InFolder

RATE = 8000
SAMPLES = [((at * 37) % 2000 - 1000) * 8 for at in range(RATE // 4)]


class TestSoundInFiles(InFolder):
  """QAudioDecoder and QMediaDevices."""

  @classmethod
  def setUpClass(cls) -> None:
    """Decoding goes on beside the program, which needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """A quarter of a second of one voice."""
    super().setUp()
    with wave.open('a.wav', 'wb') as file:
      file.setnchannels(1)
      file.setsampwidth(2)
      file.setframerate(RATE)
      file.writeframes(struct.pack('<%dh' % len(SAMPLES), *SAMPLES))

  def test_decoded(self) -> None:
    """Every sample comes out as it went in."""
    one = QAudioDecoder()
    if not one.isSupported():
      raise unittest.SkipTest('this Qt decodes no sound')
    wanted = QAudioFormat()
    wanted.setSampleRate(RATE)
    wanted.setChannelCount(1)
    wanted.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    one.setAudioFormat(wanted)
    self.assertEqual(one.audioFormat(), wanted)
    url = QUrl.fromLocalFile('%s/a.wav' % self.folder)
    one.setSource(url)
    self.assertEqual(one.source(), url)
    data, loop = bytearray(), QEventLoop()

    def take() -> None:
      """Takes what is ready."""
      buffer = one.read()
      self.assertEqual(buffer.format(), wanted)
      data.extend(bytes(buffer.data())[:buffer.byteCount()])

    one.bufferReady.connect(take)
    one.finished.connect(loop.quit)
    QTimer.singleShot(30000, loop.quit)
    self.assertFalse(one.isDecoding())
    one.start()
    loop.exec()
    self.assertEqual(one.error(), QAudioDecoder.Error.NoError)
    self.assertEqual(len(data), 2 * len(SAMPLES))
    self.assertEqual(
        [*struct.unpack('<%dh' % len(SAMPLES), data)], SAMPLES)
    self.assertFalse(one.bufferAvailable())

  def test_no_such_file(self) -> None:
    """The error is told by the signal and by the function."""
    one, told, loop = QAudioDecoder(), [], QEventLoop()
    if not one.isSupported():
      raise unittest.SkipTest('this Qt decodes no sound')
    one.setSource(QUrl.fromLocalFile('%s/none.wav' % self.folder))

    def note(error: QAudioDecoder.Error) -> None:
      """Notes the error."""
      told.append(error)
      loop.quit()

    one.error.connect(note)
    QTimer.singleShot(30000, loop.quit)
    one.start()
    if not told:
      loop.exec()
    self.assertEqual(len(told), 1)
    self.assertEqual(one.error(), told[0])
    self.assertNotEqual(told[0], QAudioDecoder.Error.NoError)
    self.assertNotEqual(one.errorString(), '')

  def test_devices(self) -> None:
    """Whatever there is, each has a name of its own."""
    for found in (QMediaDevices.audioInputs(), QMediaDevices.audioOutputs(),
                  QMediaDevices.videoInputs()):
      names = [bytes(each.id()) for each in found]
      self.assertEqual(len({*names}), len(names))
      self.assertFalse(any(each.isNull() for each in found))
