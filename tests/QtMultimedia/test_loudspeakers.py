"""
TestLoudspeakers plays silence and listens, on whatever loudspeaker and
microphone the machine has. By hand: Charon opens no device. What needs one
is skipped where there is none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import wave
from copy import copy
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QUrl

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

if 'QtMultimedia' not in Rituals.getInstalledParts():
  raise SkipTest('QtMultimedia is not installed here')

from cutienator.QtMultimedia import QAudio, QAudioDevice  # noqa: E402
from cutienator.QtMultimedia import QAudioFormat, QAudioInput  # noqa: E402
from cutienator.QtMultimedia import QAudioOutput, QAudioSink  # noqa: E402
from cutienator.QtMultimedia import QAudioSource  # noqa: E402
from cutienator.QtMultimedia import QCameraDevice  # noqa: E402
from cutienator.QtMultimedia import QMediaDevices  # noqa: E402
from cutienator.QtMultimedia import QSoundEffect  # noqa: E402

STATE, ERROR = QAudio.State, QAudio.Error
MODE, KIND = QAudioDevice.Mode, QAudioFormat.SampleFormat


def format(rate: int, channels: int, kind: Any) -> QAudioFormat:
  """Gives a format."""
  one = QAudioFormat()
  one.setSampleRate(rate)
  one.setChannelCount(channels)
  one.setSampleFormat(kind)
  return one


#  Four bytes for a moment of both sides, and 44100 moments a second.
PLAIN = format(44100, 2, KIND.Int16)


class TestLoudspeakers(KeptTest, InFolder):
  """QAudioDevice, QAudioSink, QAudioSource and QSoundEffect."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sound goes on beside the program, which needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def speaker(self) -> QAudioDevice:
    """Gives the loudspeaker, if there is one that takes the format."""
    one = QMediaDevices.defaultAudioOutput()
    if one.isNull():
      raise SkipTest('no loudspeaker on this machine')
    return self.able(one)

  def microphone(self) -> QAudioDevice:
    """Gives the microphone, if there is one that gives the format."""
    if sys.platform == 'darwin':
      raise SkipTest('macOS asks the user before a program may listen')
    one = QMediaDevices.defaultAudioInput()
    if one.isNull():
      raise SkipTest('no microphone on this machine')
    return self.able(one)

  def able(self, one: QAudioDevice) -> QAudioDevice:
    """Gives a device back that takes the format of these tests. Its own
    one each takes."""
    self.assertTrue(one.isFormatSupported(one.preferredFormat()))
    if not one.isFormatSupported(PLAIN):
      raise SkipTest('the device does not take the format of the test')
    return one

  def test_no_device(self) -> None:
    """A device that is none can nothing."""
    one = QAudioDevice()
    self.assertTrue(one.isNull())
    self.assertEqual(
        (one.description(), one.mode(), one.isDefault()),
        ('', MODE.Null, False))
    self.assertEqual(
        (one.minimumSampleRate(), one.maximumSampleRate(),
         one.minimumChannelCount(), one.maximumChannelCount()),
        (0, 0, 0, 0))
    self.assertEqual([*one.supportedSampleFormats()], [])
    self.assertFalse(one.preferredFormat().isValid())
    self.assertEqual(one.channelConfiguration(),
                     QAudioFormat.ChannelConfig.ChannelConfigUnknown)
    self.assertFalse(one.isFormatSupported(PLAIN))
    self.assertTrue(one == QAudioDevice())
    self.assertFalse(one != QAudioDevice(one))

  def test_devices(self) -> None:
    """What a loudspeaker says of itself fits together."""
    one = self.speaker()
    self.assertEqual((one.mode(), one.isDefault()), (MODE.Output, True))
    same, = [each for each in QMediaDevices.audioOutputs()
             if each.isDefault()]
    self.assertTrue(one == same)
    self.assertFalse(one != same)
    self.assertNotEqual(one.description(), '')
    self.assertEqual(one.description(), same.description())
    best = one.preferredFormat()
    self.assertTrue(one.isFormatSupported(best))
    self.assertLessEqual(one.minimumSampleRate(), best.sampleRate())
    self.assertLessEqual(best.sampleRate(), one.maximumSampleRate())
    self.assertLessEqual(one.minimumChannelCount(), best.channelCount())
    self.assertLessEqual(best.channelCount(), one.maximumChannelCount())
    self.assertIn(best.sampleFormat(), [*one.supportedSampleFormats()])
    self.assertNotEqual(one.channelConfiguration(),
                        QAudioFormat.ChannelConfig.ChannelConfigUnknown)
    #  The least of each is something, and is taken; one less is not.
    slow, few = one.minimumSampleRate(), one.minimumChannelCount()
    self.assertGreater(slow, 0)
    self.assertGreater(few, 0)
    self.assertTrue(one.isFormatSupported(
        format(slow, few, best.sampleFormat())))
    self.assertFalse(one.isFormatSupported(
        format(slow - 1, few, best.sampleFormat())))
    self.assertFalse(one.isFormatSupported(
        format(slow, few - 1, best.sampleFormat())))
    for wrong in (
        format(one.maximumSampleRate() + 1, best.channelCount(), KIND.Int16),
        format(best.sampleRate(), one.maximumChannelCount() + 1,
               KIND.Int16),
        format(best.sampleRate(), best.channelCount(), KIND.Unknown)):
      self.assertFalse(one.isFormatSupported(wrong))
    #  Two change places, and a copy stays what it was.
    other, kept = QAudioDevice(), copy(one)
    one.swap(other)
    self.assertTrue(one.isNull())
    self.assertTrue(other == kept)
    self.assertTrue(one != kept)
    self.assertFalse(one == kept)
    found = QMediaDevices.defaultAudioInput()
    if not found.isNull():
      self.assertEqual((found.mode(), found.isDefault()), (MODE.Input, True))
      self.assertIn(bytes(found.id()), [
          bytes(each.id()) for each in QMediaDevices.audioInputs()])

  def test_default_camera(self) -> None:
    """The camera is one of those there are, or none."""
    one = QMediaDevices.defaultVideoInput()
    found = [*QMediaDevices.videoInputs()]
    self.assertIsInstance(one, QCameraDevice)
    self.assertEqual(one.isNull(), not found)
    self.assertEqual(one in found, bool(found))

  def test_heard_of(self) -> None:
    """Qt asks the object as somebody begins to listen to it."""

    class Own(QMediaDevices):
      """Notes to what, and hands it on."""

      def connectNotify(self, signal: Any) -> None:
        """Notes the name."""
        names.append(bytes(signal.name()).decode())
        super().connectNotify(signal)

    names = []  # type: List[str]
    one = Own()
    one.audioOutputsChanged.connect(lambda: None)
    one.videoInputsChanged.connect(lambda: None)
    self.assertEqual(names, ['audioOutputsChanged', 'videoInputsChanged'])

  def test_no_loudspeaker(self) -> None:
    """Without a device nothing is played, and nothing heard."""
    for one in (QAudioSink(QAudioDevice(), PLAIN),
                QAudioSource(QAudioDevice(), PLAIN)):
      with self.subTest(kind=type(one).__name__):
        if not one.isNull():
          #  Qt takes the default device in the place of none.
          continue
        self.assertEqual((one.state(), one.error()),
                         (STATE.StoppedState, ERROR.OpenError))
        self.assertIsNone(one.start())
        self.assertEqual((one.bufferSize(), one.bufferFrameCount()), (0, 0))

  def test_written(self) -> None:
    """The program writes the sound as it goes."""
    one, states = QAudioSink(self.speaker(), PLAIN), []
    one.stateChanged.connect(states.append)
    self.assertEqual(one.format(), PLAIN)
    self.assertGreater(one.bufferSize(), 0)
    self.assertEqual(one.bufferSize(), 4 * one.bufferFrameCount())
    one.setBufferSize(17640)
    self.assertEqual((one.bufferSize(), one.bufferFrameCount()),
                     (17640, 4410))
    self.assertEqual(one.state(), STATE.StoppedState)
    line = one.start()
    self.assertIsInstance(line, QIODevice)
    self.assertEqual((one.state(), one.error()),
                     (STATE.IdleState, ERROR.NoError))
    self.assertEqual((one.bytesFree(), one.framesFree()),
                     (one.bufferSize(), one.bufferFrameCount()))
    self.assertEqual(line.write(QByteArray(bytes(8000))), 8000)
    self.assertEqual(one.state(), STATE.ActiveState)
    self.until(lambda: one.processedUSecs() > 0)
    self.assertGreater(one.elapsedUSecs(), 0)
    one.suspend()
    self.assertEqual(one.state(), STATE.SuspendedState)
    one.resume()
    self.assertNotEqual(one.state(), STATE.SuspendedState)
    one.reset()
    self.assertEqual((one.state(), one.error()),
                     (STATE.StoppedState, ERROR.NoError))
    self.assertEqual(states[:2], [STATE.IdleState, STATE.ActiveState])
    self.assertIn(STATE.SuspendedState, states)
    self.assertEqual(states[-1], STATE.StoppedState)

  def test_played(self) -> None:
    """Qt reads the sound from a file until there is no more."""
    one, states = QAudioSink(self.speaker(), PLAIN), []
    one.stateChanged.connect(states.append)
    held = QBuffer()
    held.setData(QByteArray(bytes(4 * 8820)))
    held.open(QIODevice.OpenModeFlag.ReadOnly)
    one.start(held)
    self.assertEqual(one.state(), STATE.ActiveState)
    self.until(lambda: one.state() == STATE.IdleState)
    self.assertEqual(held.pos(), 4 * 8820)
    #  8820 moments of 44100 a second.
    self.assertEqual(one.processedUSecs(), 200000)
    one.stop()
    self.assertEqual(states, [
        STATE.ActiveState, STATE.IdleState, STATE.StoppedState])

  def test_listened(self) -> None:
    """What the microphone hears goes into a file, but not while it is
    held."""
    one, states = QAudioSource(self.microphone(), PLAIN), []
    one.stateChanged.connect(states.append)
    self.assertEqual(one.format(), PLAIN)
    self.assertEqual(one.bufferSize(), 4 * one.bufferFrameCount())
    held = QBuffer()
    held.open(QIODevice.OpenModeFlag.ReadWrite)
    one.start(held)
    self.assertEqual(one.error(), ERROR.NoError)
    self.until(lambda: held.size() > 4000)
    self.assertEqual(one.state(), STATE.ActiveState)
    #  Whole moments.
    self.assertEqual(held.size() % 4, 0)
    self.assertGreater(one.processedUSecs(), 0)
    self.assertGreater(one.elapsedUSecs(), 0)
    one.suspend()
    self.assertEqual(one.state(), STATE.SuspendedState)
    #  Another that listens meanwhile says how long that is. What was heard
    #  before may still come at first.
    other = QAudioSource(self.microphone(), PLAIN)
    self.assertIsInstance(other.start(), QIODevice)
    self.until(lambda: other.bytesAvailable() > 4000)
    before = held.size()
    self.until(lambda: other.bytesAvailable() > 12000)
    other.stop()
    self.assertEqual(held.size(), before)
    #  Four bytes a moment, 44100 moments a second: no more than it says.
    said = one.processedUSecs()
    self.assertLess(before * 250000 // 44100, said + 1000)
    self.assertLess(said, before * 250000 // 44100 + 1000000)
    one.resume()
    self.until(lambda: held.size() > before)
    self.assertEqual(one.state(), STATE.ActiveState)
    one.reset()
    self.assertEqual(one.state(), STATE.StoppedState)
    self.assertEqual(states, [
        STATE.ActiveState, STATE.SuspendedState, STATE.ActiveState,
        STATE.StoppedState])

  def test_read(self) -> None:
    """The program takes what was heard when it likes."""
    one = QAudioSource(self.microphone(), PLAIN)
    self.assertEqual((one.bytesAvailable(), one.framesAvailable()), (0, 0))
    line = one.start()
    self.assertIsInstance(line, QIODevice)
    self.until(lambda: one.bytesAvailable() > 400)
    self.assertGreater(one.framesAvailable(), 100)
    #  Four bytes a moment, read while more is heard.
    self.assertLessEqual(4 * one.framesAvailable(), one.bufferSize())
    self.assertEqual(len(bytes(line.read(400))), 400)
    one.stop()
    self.assertEqual(one.state(), STATE.StoppedState)

  def test_device_of_a_player(self) -> None:
    """The ear and the mouth of a player are told which device to be."""
    devices = QMediaDevices
    for kind, one, every in (
        (QAudioOutput, devices.defaultAudioOutput(), devices.audioOutputs()),
        (QAudioInput, devices.defaultAudioInput(), devices.audioInputs())):
      with self.subTest(kind=kind.__name__):
        if one.isNull():
          raise SkipTest('no sound on this machine')
        made, told = kind(one), []
        self.assertTrue(made.device() == one)
        made.deviceChanged.connect(lambda: told.append(made.device()))
        #  Any other there is, and then this one again.
        for other in [each for each in every if each != one][:1]:
          made.setDevice(other)
          self.assertTrue(made.device() == other)
          made.setDevice(one)
          self.assertEqual([each == one for each in told], [False, True])
        del told[:]
        #  None is the default one, which it is already.
        made.setDevice(QAudioDevice())
        self.assertTrue(made.device() == one)
        self.assertEqual(told, [])

  def silence(self, seconds: float) -> QUrl:
    """Writes a file of silence."""
    with wave.open('a.wav', 'wb') as file:
      file.setnchannels(2)
      file.setsampwidth(2)
      file.setframerate(44100)
      file.writeframes(bytes(4 * int(44100 * seconds)))
    return QUrl.fromLocalFile('%s/a.wav' % self.folder)

  def test_effect(self) -> None:
    """A short sound that is played some times over."""
    device = self.speaker()
    one, playing = QSoundEffect(device), []
    self.assertTrue(one.audioDevice() == device)
    one.playingChanged.connect(lambda: playing.append(one.isPlaying()))
    self.assertFalse(one.isLoaded())
    one.setSource(self.silence(2.))
    self.until(one.isLoaded)
    self.assertEqual(one.status(), QSoundEffect.Status.Ready)
    one.setLoopCount(3)
    self.assertEqual(one.loopsRemaining(), 0)
    one.play()
    self.assertTrue(one.isPlaying())
    self.assertEqual(one.loopsRemaining(), 3)
    one.stop()
    self.assertFalse(one.isPlaying())
    self.assertEqual(one.loopsRemaining(), 0)
    self.assertEqual(playing, [True, False])
    other, told = QSoundEffect(), []
    other.audioDeviceChanged.connect(lambda: told.append(1))
    self.assertTrue(other.audioDevice().isNull())
    other.setAudioDevice(device)
    other.setAudioDevice(device)
    self.assertTrue(other.audioDevice() == device)
    self.assertEqual(told, [1])
