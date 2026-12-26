"""
TestPlayers plays a file without a loudspeaker, and sets what players,
recorders and cameras can be told. By hand: Charon leaves what works on
devices to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import sys
import wave

from cutienator.QtCore import QBuffer, QByteArray, QIODevice, QSize, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioFormat, QAudioOutput, QAudioSink
from cutienator.QtMultimedia import QCamera, QImageCapture
from cutienator.QtMultimedia import QMediaCaptureSession, QMediaDevices
from cutienator.QtMultimedia import QMediaFormat, QMediaPlayer
from cutienator.QtMultimedia import QMediaRecorder, QSoundEffect, QVideoSink

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

STATE = QMediaPlayer.PlaybackState
STATUS = QMediaPlayer.MediaStatus


class TestPlayers(KeptTest, InFolder):
  """QMediaPlayer, QMediaRecorder, QCamera, QMediaCaptureSession, QAudioSink
  and QSoundEffect."""

  @classmethod
  def setUpClass(cls) -> None:
    """Players need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """Half a second of a tone."""
    super().setUp()
    with wave.open('a.wav', 'wb') as file:
      file.setnchannels(1)
      file.setsampwidth(2)
      file.setframerate(8000)
      file.writeframes(b''.join(struct.pack(
          '<h', (at * 500) % 8000 - 4000) for at in range(4000)))
    self.url = QUrl.fromLocalFile('%s/a.wav' % self.folder)

  def test_player(self) -> None:
    """Loaded, moved in, stopped and let go."""
    one, statuses, states = QMediaPlayer(), [], []
    if not one.isAvailable():
      self.skipTest('this Qt plays nothing here')
    one.mediaStatusChanged.connect(statuses.append)
    one.playbackStateChanged.connect(states.append)
    self.assertEqual(one.mediaStatus(), STATUS.NoMedia)
    self.assertEqual(one.playbackState(), STATE.StoppedState)
    one.setSource(self.url)
    self.assertEqual(one.source(), self.url)
    self.until(lambda: one.mediaStatus() == STATUS.LoadedMedia)
    self.assertIn(STATUS.LoadedMedia, statuses)
    self.assertEqual(one.error(), QMediaPlayer.Error.NoError)
    self.assertEqual(one.errorString(), '')
    self.assertEqual(one.duration(), 500)
    self.assertTrue(one.hasAudio())
    self.assertFalse(one.hasVideo())
    self.assertTrue(one.isSeekable())
    self.assertEqual(len(one.audioTracks()), 1)
    self.assertEqual(len(one.videoTracks()), 0)
    self.assertEqual(len(one.subtitleTracks()), 0)
    self.assertEqual(one.activeAudioTrack(), 0)
    self.assertEqual(one.activeVideoTrack(), -1)
    self.assertKept(one, 'loops', 3, 1)
    self.assertKept(one, 'playbackRate', 2.0, 1.0)
    one.pause()
    self.assertEqual(one.playbackState(), STATE.PausedState)
    self.assertFalse(one.isPlaying())
    one.setPosition(200)
    self.until(lambda: one.position() == 200)
    one.play()
    self.assertEqual(one.playbackState(), STATE.PlayingState)
    self.assertTrue(one.isPlaying())
    one.stop()
    self.assertEqual(one.playbackState(), STATE.StoppedState)
    self.assertEqual(states, [
        STATE.PausedState, STATE.PlayingState, STATE.StoppedState])
    self.assertEqual(one.position(), 0)
    one.setSource(QUrl())
    self.assertEqual(one.mediaStatus(), STATUS.NoMedia)

  def test_player_of_a_device(self) -> None:
    """The bytes of a file, and where the picture and the sound go."""
    one, device = QMediaPlayer(), QBuffer()
    if not one.isAvailable():
      self.skipTest('this Qt plays nothing here')
    device.setData(QByteArray(self.read('a.wav')))
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    one.setSourceDevice(device, QUrl('a.wav'))
    self.assertIs(one.sourceDevice(), device)
    self.until(lambda: one.mediaStatus() == STATUS.LoadedMedia)
    self.assertEqual(one.duration(), 500)
    sink, sound = QVideoSink(), QAudioOutput()
    one.setVideoSink(sink)
    self.assertIs(one.videoSink(), sink)
    one.setAudioOutput(sound)
    self.assertIs(one.audioOutput(), sound)
    self.assertKept(sound, 'volume', .5, 1.0)
    self.assertKept(sound, 'muted', True, False, ask='isMuted')
    one.setAudioOutput(None)
    self.assertIsNone(one.audioOutput())
    one.setSourceDevice(None)

  def test_nothing_to_play(self) -> None:
    """The error is told."""
    one, told = QMediaPlayer(), []
    if not one.isAvailable():
      self.skipTest('this Qt plays nothing here')
    one.errorOccurred.connect(lambda error, text: told.append(error))
    one.setSource(QUrl.fromLocalFile('%s/none.wav' % self.folder))
    self.until(lambda: told)
    self.assertEqual(told[0], QMediaPlayer.Error.ResourceError)
    self.assertEqual(one.error(), told[0])
    self.assertNotEqual(one.errorString(), '')

  def test_recorder(self) -> None:
    """What it would record as."""
    one = QMediaRecorder()
    self.assertEqual(
        one.recorderState(), QMediaRecorder.RecorderState.StoppedState)
    self.assertEqual(one.duration(), 0)
    self.assertKept(one, 'quality', QMediaRecorder.Quality.HighQuality,
                    QMediaRecorder.Quality.LowQuality)
    mode = QMediaRecorder.EncodingMode.AverageBitRateEncoding
    self.assertKept(one, 'encodingMode', mode)
    self.assertKept(one, 'videoResolution', QSize(320, 240))
    self.assertKept(one, 'videoFrameRate', 25.0)
    for name, value in (
        ('videoBitRate', 100000), ('audioBitRate', 64000),
        ('audioChannelCount', 2), ('audioSampleRate', 48000)):
      self.assertKept(one, name, value)
    shape = QMediaFormat(QMediaFormat.FileFormat.Wave)
    self.assertKept(one, 'mediaFormat', shape)
    self.assertKept(one, 'outputLocation', QUrl.fromLocalFile(
        '%s/out.wav' % self.folder))
    self.assertEqual(one.error(), QMediaRecorder.Error.NoError)

  def test_camera_of_nothing(self) -> None:
    """Where there is no camera each says what it cannot do."""
    if len(QMediaDevices.videoInputs()):
      self.skipTest('the camera of this machine is left alone')
    one = QCamera()
    self.assertFalse(one.isAvailable())
    self.assertFalse(one.isActive())
    self.assertTrue(one.cameraDevice().isNull())
    self.assertTrue(one.cameraFormat().isNull())
    self.assertFalse(one.isFlashReady())
    self.assertTrue(
        one.isFocusModeSupported(QCamera.FocusMode.FocusModeAuto))
    self.assertTrue(one.isFlashModeSupported(QCamera.FlashMode.FlashOff))
    self.assertTrue(one.isTorchModeSupported(QCamera.TorchMode.TorchOff))
    self.assertTrue(
        one.isExposureModeSupported(QCamera.ExposureMode.ExposureAuto))
    self.assertTrue(one.isWhiteBalanceModeSupported(
        QCamera.WhiteBalanceMode.WhiteBalanceAuto))
    one.setExposureCompensation(0.0)
    self.assertEqual(one.exposureCompensation(), 0.0)

  def test_session(self) -> None:
    """It joins what gives with what takes."""
    one = QMediaCaptureSession()
    for name, part, signal in (
        ('camera', QCamera(), 'cameraChanged'),
        ('imageCapture', QImageCapture(), 'imageCaptureChanged'),
        ('recorder', QMediaRecorder(), 'recorderChanged'),
        ('videoSink', QVideoSink(), ''),
        ('audioOutput', QAudioOutput(), 'audioOutputChanged')):
      with self.subTest(name=name):
        told = []
        if signal:
          getattr(one, signal).connect(lambda *_: told.append(1))
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(part)
        self.assertIs(getattr(one, name)(), part)
        self.assertEqual(told, [1] if signal else [])
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(None)
        self.assertIsNone(getattr(one, name)())

  def test_sink_and_effect(self) -> None:
    """What each is told is read back, with a loudspeaker or without."""
    shape = QAudioFormat()
    shape.setSampleRate(8000)
    shape.setChannelCount(1)
    shape.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    one = QAudioSink(shape)
    self.assertAlmostEqual(one.volume(), 1.0)
    if len(QMediaDevices.audioOutputs()):
      self.assertEqual(one.format(), shape)
      one.setVolume(.5)
      self.assertAlmostEqual(one.volume(), .5)
    self.assertEqual(one.processedUSecs(), 0)
    self.assertEqual(one.elapsedUSecs(), 0)
    effect = QSoundEffect()
    self.assertEqual(effect.status(), QSoundEffect.Status.Null)
    self.assertKept(effect, 'loopCount', 3, 1)
    self.assertKept(effect, 'volume', .5, 1.0)
    self.assertKept(effect, 'muted', True, False, ask='isMuted')
    effect.setSource(self.url)
    self.assertEqual(effect.source(), self.url)
    self.assertFalse(effect.isPlaying())
    if len(QMediaDevices.audioOutputs()):
      self.assertGreater(len(QSoundEffect.supportedMimeTypes()), 0)
