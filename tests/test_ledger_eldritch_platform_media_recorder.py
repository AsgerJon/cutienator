"""
TestLedgerEldritchPlatformMediaRecorder tests what was written by hand on
2026-12-15 so that a program reaches what Qt has behind a QMediaRecorder: the
eldritch class QPlatformMediaRecorder of QtMultimedia, 'platformRecoder' of
QMediaRecorder, and QMediaEncoderSettings, which 'record' takes. And a fault
found with it: a QIODevice handed to a QMediaRecorder was never removed.
Sound the test makes is recorded for real: no microphone, no camera and no
display.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import json
import os
import re
import subprocess
import sys
import tempfile
import textwrap
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QElapsedTimer, QEvent, QIODevice, QObject
from cutienator.QtCore import QIODeviceBase, QSize, QUrl
from cutienator.QtMultimedia import QAudioBuffer, QAudioBufferInput
from cutienator.QtMultimedia import QAudioFormat, QMediaCaptureSession
from cutienator.QtMultimedia import QMediaEncoderSettings, QMediaFormat
from cutienator.QtMultimedia import QMediaMetaData, QMediaRecorder
from cutienator.QtMultimedia import QPlatformMediaRecorder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

_State = QMediaRecorder.RecorderState
_Format = QMediaFormat.FileFormat
_Codec = QMediaFormat.AudioCodec


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchPlatformMediaRecorder(BaseTest):
  """A program reaches what Qt has behind a QMediaRecorder."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  def setUp(self) -> None:
    """A QMediaRecorder, and what Qt has behind it."""
    self.recorder = QMediaRecorder()
    self.platform = self.recorder.platformRecoder()
    if self.platform is None:  # pragma: no cover
      self.skipTest('Qt found no plugin that records')
    self.session = None
    self.input = None
    self.gone = []

  def tearDown(self) -> None:
    """All of it goes, the recording over."""
    if not self.recorder.uglySide.isGone():
      self.recorder.stop()
      self._waitStopped()
    for each in (self.session, self.input, self.recorder):
      if each is not None and not each.uglySide.isGone():
        each.deleteLater()
    self.recorder = self.platform = self.session = self.input = None
    self._settle()

  @staticmethod
  def _settle() -> None:
    """Has Python and Qt remove what nothing needs any more."""
    for _ in range(3):
      gc.collect()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete)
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

  def _waitStopped(self) -> bool:
    """Waits until the recorder says that it has stopped."""
    recorder = self.recorder
    return self._wait(lambda: recorder.recorderState() is
                      _State.StoppedState)

  def _connect(self) -> None:
    """A session that records the sound the test makes."""
    known = QMediaFormat().supportedFileFormats(
        QMediaFormat.ConversionMode.Encode)
    if not any(each is _Format.Wave for each in known):  # pragma: no cover
      self.skipTest('the plugin of this system writes no Wave file')
    self.session, self.input = QMediaCaptureSession(), QAudioBufferInput()
    self.session.setAudioBufferInput(self.input)
    self.session.setRecorder(self.recorder)

  def _play(self, count: int = 5) -> None:
    """Sends silence, a tenth of a second each, and waits until the recorder
    has taken it."""
    sound = QAudioFormat()
    sound.setSampleRate(48000)
    sound.setChannelCount(1)
    sound.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    before, sent = self.platform.duration(), self.input.sendAudioBuffer
    for index in range(count):
      one = QAudioBuffer(QByteArray(bytes(9600)), sound, index * 100000)
      self.assertTrue(self._wait(lambda: sent(one)))
    self.assertTrue(self._wait(lambda: self.platform.duration() > before))

  @staticmethod
  def _createSettings(
      file: _Format = _Format.Wave,
      codec: _Codec = _Codec.Wave,
  ) -> QMediaEncoderSettings:
    """Settings naming a file format and a codec for sound."""
    media = QMediaFormat(file)
    media.setAudioCodec(codec)
    settings = QMediaEncoderSettings()
    settings.setMediaFormat(media)
    return settings

  def _createBuffer(self, name: str) -> QBuffer:
    """An open QBuffer that notes its name as it is removed."""
    out, gone = QBuffer(), self.gone
    out.open(QIODeviceBase.OpenModeFlag.ReadWrite)
    out.destroyed.connect(lambda *_: gone.append(name))
    return out

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """Qt hands one out, and a program cannot make one; the settings it
    can."""
    self.assertTrue(QPlatformMediaRecorder.isEldritch())
    self.assertFalse(QMediaEncoderSettings.isEldritch())
    for args in ((), (self.recorder,)):
      with self.assertRaises(EldritchError):
        QPlatformMediaRecorder(*args)

  def test_each_ritual_is_called(self) -> None:
    """Each ritual of the two new ritual files is in its sigil file, and
    the class file names it."""
    import cutienator
    root = os.path.dirname(cutienator.__file__)
    for name, count in (('q_platform_media_recorder', 19),
                        ('q_media_encoder_settings', 28)):
      stem = os.path.join(
          root, 'occult', 'rituals', 'QtMultimediaRituals', name)
      with open('%s.cpp' % stem) as file:
        rituals = re.findall(r'\b(ritual_cute_\w+)\(', file.read())
      with open('%s.json' % stem) as file:
        self.assertEqual(sorted(json.load(file)['sigils']), sorted(rituals))
      self.assertEqual(len(rituals), count)
      path = os.path.join(root, 'QtMultimedia', '_%s.py' % name)
      with open(path) as file:
        text = file.read()
      for ritual in rituals:
        with self.subTest(ritual=ritual):
          self.assertIn("'%s'" % ritual, text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Which object it is # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_recorder_gives_the_same_object(self) -> None:
    """One recorder has one, and another recorder another."""
    self.assertIsInstance(self.platform, QPlatformMediaRecorder)
    self.assertIs(self.recorder.platformRecoder(), self.platform)
    other = QMediaRecorder()
    self.assertIsNot(other.platformRecoder(), self.platform)
    self.platform.setOutputLocation(QUrl('file:///here.wav'))
    self.assertTrue(other.platformRecoder().outputLocation().isEmpty())

  def test_in_one_line(self) -> None:
    """It holds its recorder where the program holds nothing else."""
    self.assertIs(
        QMediaRecorder().platformRecoder().state(), _State.StoppedState)
    platform = QMediaRecorder().platformRecoder()
    self._settle()
    platform.setOutputLocation(QUrl('file:///here.wav'))
    self.assertEqual(
        platform.outputLocation().toString(), 'file:///here.wav')

  def test_it_goes_with_the_recorder(self) -> None:
    """Every use raises once Qt removed the recorder, also inside
    'destroyed'."""
    inside = []
    platform = self.platform

    def ask(*_: object) -> None:
      """Asks while the recorder goes."""
      try:
        platform.state()
      except RuntimeError:
        inside.append('raised')

    self.recorder.destroyed.connect(ask)
    self.recorder.deleteLater()
    self._settle()
    self.assertEqual(inside, ['raised'])
    settings = self._createSettings()
    for name, args in (
        ('state', ()), ('stop', ()), ('outputLocation', ()),
        ('record', (settings,)), ('setOutputDevice', (None,))):
      with self.subTest(name=name):
        with self.assertRaises(RuntimeError):
          getattr(platform, name)(*args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What it says and takes # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_there_is_nothing_at_first(self) -> None:
    """What a new recorder has."""
    platform = self.platform
    self.assertIs(platform.state(), _State.StoppedState)
    self.assertEqual(platform.duration(), 0)
    self.assertIs(platform.error(), QMediaRecorder.Error.NoError)
    self.assertEqual(platform.errorString(), '')
    self.assertTrue(platform.outputLocation().isEmpty())
    self.assertTrue(platform.actualLocation().isEmpty())
    self.assertIsNone(platform.outputDevice())
    self.assertTrue(platform.metaData().isEmpty())
    self.assertIsInstance(
        platform.isLocationWritable(QUrl('file:///here.wav')), bool)

  def test_a_location_is_that_of_the_recorder(self) -> None:
    """Each sees what the other was given."""
    self.platform.setOutputLocation(QUrl('file:///one.wav'))
    self.assertEqual(
        self.recorder.outputLocation().toString(), 'file:///one.wav')
    self.recorder.setOutputLocation(QUrl('file:///two.wav'))
    self.assertEqual(
        self.platform.outputLocation().toString(), 'file:///two.wav')

  def test_metadata_is_that_of_the_recorder(self) -> None:
    """Once there is a session; the program's own may go."""
    self._connect()
    title = QMediaMetaData.Key.Title
    data = QMediaMetaData()
    data.insert(title, 'Hello')
    self.platform.setMetaData(data)
    del data
    self._settle()
    for each in (self.platform, self.recorder):
      self.assertEqual(each.metaData().stringValue(title), 'Hello')

  def test_a_wrong_argument_is_refused(self) -> None:
    """None and others are refused before C++ is reached."""
    for name in ('isLocationWritable', 'setMetaData', 'setOutputLocation',
                 'record'):
      for value in (None, 3, object()):
        with self.subTest(name=name, value=value):
          with self.assertRaises(DispatchException):
            getattr(self.platform, name)(value)
    with self.assertRaises(DispatchException):
      self.platform.setOutputDevice('a device')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Recording  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_without_a_source(self) -> None:
    """Nothing is recorded, and Qt says why where it can."""
    heard = []
    self.recorder.errorOccurred.connect(lambda *args: heard.append(args))
    for name in ('pause', 'resume', 'stop', 'updateAutoStop',
                 'clearActualLocation', 'clearError'):
      getattr(self.platform, name)()
    self.assertIs(self.platform.state(), _State.StoppedState)
    self._connect()
    self.session.setAudioBufferInput(None)
    self.platform.record(self._createSettings())
    self.assertIs(self.platform.state(), _State.StoppedState)
    self.assertIs(
        self.platform.error(), QMediaRecorder.Error.ResourceError)
    self.assertEqual(
        heard, [(self.platform.error(), self.platform.errorString())])
    changed = []
    self.recorder.errorChanged.connect(lambda: changed.append(1))
    self.platform.clearError()
    self.platform.clearError()
    self.assertIs(self.platform.error(), QMediaRecorder.Error.NoError)
    self.assertEqual(changed, [1])

  def test_settings_with_no_file_format_are_refused(self) -> None:
    """Qt's plugin for FFmpeg ended the program, 3 of 3 times."""
    self._connect()
    odd = QMediaEncoderSettings()
    odd.setMediaFormat(QMediaFormat(_Format(99)))
    with tempfile.TemporaryDirectory() as folder:
      self.recorder.setOutputLocation(
          QUrl.fromLocalFile(os.path.join(folder, 'no')))
      for settings in (QMediaEncoderSettings(), odd):
        with self.assertRaises(ValueError) as caught:
          self.platform.record(settings)
        self.assertIn('resolveFormat', str(caught.exception))
        self.assertIs(self.platform.state(), _State.StoppedState)
      self.assertEqual(os.listdir(folder), [])

  def test_sound_is_recorded(self) -> None:
    """From 'record' to a whole file, with a pause between, by settings of
    the program alone."""
    self._connect()
    said = []
    self.recorder.recorderStateChanged.connect(said.append)
    with tempfile.TemporaryDirectory() as folder:
      self.recorder.setOutputLocation(
          QUrl.fromLocalFile(os.path.join(folder, 'own')))
      settings = self._createSettings()
      self.platform.record(settings)
      self.assertIs(self.platform.state(), _State.RecordingState)
      self.assertEqual(
          self.platform.actualLocation().fileName(), 'own.wav')
      self._play()
      self.platform.pause()
      self.assertIs(self.recorder.recorderState(), _State.PausedState)
      self.platform.resume()
      self.assertIs(self.recorder.recorderState(), _State.RecordingState)
      self.platform.stop()
      self.assertTrue(self._waitStopped())
      self.assertEqual(said, [
          _State.RecordingState, _State.PausedState, _State.RecordingState,
          _State.StoppedState])
      with open(os.path.join(folder, 'own.wav'), 'rb') as file:
        held = file.read()
    self.assertEqual((held[:4], held[8:12]), (b'RIFF', b'WAVE'))
    self.assertGreater(len(held), 9600)
    self.assertIs(
        self.recorder.mediaFormat().fileFormat(), _Format.UnspecifiedFormat)
    self.assertIs(settings.fileFormat(), _Format.Wave)
    self.platform.clearActualLocation()
    self.assertTrue(self.recorder.actualLocation().isEmpty())

  def test_a_format_the_recorder_puts_another_for(self) -> None:
    """A WMA file is written by settings of the program, where the
    QMediaRecorder takes a format of Qt's choice. In a program of its own:
    Qt does not look whether its FFmpeg can write one."""
    self._connect()
    known = QMediaFormat().supportedFileFormats(
        QMediaFormat.ConversionMode.Encode)
    if any(each is _Format.WMA for each in known):  # pragma: no cover
      self.skipTest('Qt knows this system to write WMA files')
    block = '''
        import sys
        sys.path.insert(0, %r)
        import unittest
        from %s import %s as Case
        class Own(Case):
          """The recording alone."""
          def runTest(self) -> None:
            """Records a WMA file, then by the recorder itself."""
            self._recordTwice()
        done = unittest.TextTestRunner().run(unittest.TestSuite([Own()]))
        sys.exit(0 if done.wasSuccessful() else 1)
        ''' % (os.path.dirname(os.path.abspath(__file__)),
               os.path.splitext(os.path.basename(__file__))[0],
               type(self).__name__)
    import cutienator
    source = os.path.dirname(os.path.dirname(cutienator.__file__))
    env = {key: value for key, value in os.environ.items()
           if key not in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY')}
    env['QT_QPA_PLATFORM'] = 'offscreen'
    env['PYTHONPATH'] = os.pathsep.join(
        (source, env.get('PYTHONPATH', '')))
    done = subprocess.run(
        [sys.executable, '-B', '-c', textwrap.dedent(block)], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=240)
    self.assertEqual(done.returncode, 0, done.stderr.decode())

  def _recordTwice(self) -> None:
    """Records by the settings of the program, and then by the recorder
    with the same format, in the program the test above starts."""
    self._connect()
    with tempfile.TemporaryDirectory() as folder:
      self.recorder.setOutputLocation(
          QUrl.fromLocalFile(os.path.join(folder, 'own')))
      settings = self._createSettings(_Format.WMA, _Codec.AAC)
      self.platform.record(settings)
      self._play(10)
      self.platform.stop()
      self.assertTrue(self._waitStopped())
      self.assertEqual(os.listdir(folder), ['own.wma'])
      self.assertGreater(
          os.path.getsize(os.path.join(folder, 'own.wma')), 1000)
      self.recorder.setMediaFormat(settings.mediaFormat())
      self.recorder.record()
      self.assertIsNot(
          self.recorder.mediaFormat().fileFormat(), _Format.WMA)
      self.recorder.stop()
      self.assertTrue(self._waitStopped())

  def test_a_recording_stops_by_itself(self) -> None:
    """'updateAutoStop' has the recording take what was set since."""
    self._connect()
    buffer = self._createBuffer('a')
    self.platform.setOutputDevice(buffer)
    self.platform.record(self._createSettings())
    #  Set before the first sound is there, Qt stops at once.
    self._play()
    self.recorder.setAutoStop(True)
    self.platform.updateAutoStop()
    self.assertTrue(
        self._wait(lambda: self.input.sendAudioBuffer(QAudioBuffer())))
    self.assertTrue(self._waitStopped())
    self.assertGreater(buffer.size(), 9600)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The device a recording is written into # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_recording_goes_into_a_device(self) -> None:
    """In the place of a file, and the program gets its device back."""
    self._connect()
    buffer = self._createBuffer('a')
    self.platform.setOutputDevice(buffer)
    self.assertIs(self.platform.outputDevice(), buffer)
    self.assertIs(self.recorder.outputDevice(), buffer)
    self.platform.record(self._createSettings())
    self.assertTrue(self.platform.actualLocation().isEmpty())
    self._play()
    self.platform.stop()
    self.assertTrue(self._waitStopped())
    held = bytes(buffer.data().data())
    self.assertEqual((held[:4], held[8:12]), (b'RIFF', b'WAVE'))
    self.platform.setOutputDevice(None)
    self.assertIsNone(self.recorder.outputDevice())

  def test_a_recording_goes_into_a_device_of_python(self) -> None:
    """A class of the program is handed the bytes, nobody holding its
    object but the recorder."""

    class Own(QIODevice):
      """Keeps what is written."""

      def readData(self, data: memoryview, maxlen: int) -> int:
        """Nothing is read."""
        return 0  # pragma: no cover

      def writeData(self, data: bytes) -> int:
        """Keeps the bytes."""
        taken.append(data)
        return len(data)

    self._connect()
    taken = []
    self.recorder.setOutputDevice(Own())
    self._settle()
    device = self.platform.outputDevice()
    self.assertIsInstance(device, Own)
    device.open(QIODeviceBase.OpenModeFlag.WriteOnly)
    del device
    self.platform.record(self._createSettings())
    self._play()
    self.platform.stop()
    self.assertTrue(self._waitStopped())
    self.assertEqual(taken[0][:4], b'RIFF')
    self.assertGreater(sum(len(each) for each in taken), 9600)

  def test_a_device_goes_when_nothing_needs_it(self) -> None:
    """It stays while the recorder has it, and is removed once another one
    or None is set, or the recorder is gone. It never was before."""
    for platform in (False, True):
      with self.subTest(platform=platform):
        to = QMediaRecorder()
        if platform:
          to = to.platformRecoder()
        self._settle()
        del self.gone[:]
        to.setOutputDevice(self._createBuffer('a'))
        self._settle()
        self.assertEqual(self.gone, [])
        self.assertTrue(to.outputDevice().isOpen())
        to.setOutputDevice(self._createBuffer('b'))
        self._settle()
        self.assertEqual(self.gone, ['a'])
        to.setOutputDevice(None)
        self._settle()
        self.assertEqual(self.gone, ['a', 'b'])
        to.setOutputDevice(self._createBuffer('c'))
        del to
        self._settle()
        self.assertEqual(self.gone, ['a', 'b', 'c'])

  def test_a_device_of_a_recorder_its_parent_holds(self) -> None:
    """A recorder the program let go of, and its parent holds, goes on
    having its device."""
    parent = QObject()
    recorder = QMediaRecorder(parent)
    recorder.setOutputDevice(self._createBuffer('a'))
    del recorder
    self._settle()
    self.assertEqual(self.gone, [])
    self.assertTrue(parent.children()[0].outputDevice().isOpen())

  def test_a_device_stays_until_the_recording_stopped(self) -> None:
    """Qt writes the end on another thread, after 'stop' has returned."""
    for to in (self.recorder, self.platform):
      with self.subTest(to=type(to).__name__):
        del self.gone[:]
        if self.session is None:
          self._connect()
        to.setOutputDevice(self._createBuffer('a'))
        self.platform.record(self._createSettings())
        self._play()
        to.setOutputDevice(self._createBuffer('b'))
        gc.collect()
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete)
        self.assertEqual(self.gone, [])
        to.stop()
        to.setOutputDevice(None)
        gc.collect()
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete)
        self.assertNotIn('a', self.gone)
        self.assertEqual(len(QMediaRecorder.__recorded_into__), 1)
        self.assertTrue(self._waitStopped())
        self._settle()
        self.assertEqual(sorted(self.gone), ['a', 'b'])
        self.assertEqual(len(QMediaRecorder.__recorded_into__), 0)

  def test_a_device_stays_where_the_recorder_goes(self) -> None:
    """Qt writes the end also where the recorder is removed while it
    records: the device has to be there."""
    self._connect()
    self.recorder.setOutputDevice(self._createBuffer('a'))
    self.platform.record(self._createSettings())
    self._play()
    self.recorder.deleteLater()
    self._settle()
    self.assertTrue(self.recorder.uglySide.isGone())
    self.assertEqual(self.gone, [])
    found, = QMediaRecorder.__recorded_into__.values()
    self.assertTrue(self._wait(
        lambda: bytes(found.data().data())[4:8] not in (
            b'', bytes(4), b'\xff' * 4)))
    QMediaRecorder.__recorded_into__.clear()

  def test_nothing_is_held_where_nothing_began(self) -> None:
    """Without a session 'record' does nothing, and holds nothing."""
    self.recorder.setOutputDevice(self._createBuffer('a'))
    self.recorder.record()
    self.platform.record(self._createSettings())
    self.assertEqual(len(QMediaRecorder.__recorded_into__), 0)
    self.recorder.setOutputDevice(None)
    self._settle()
    self.assertEqual(self.gone, ['a'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The settings # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_settings_at_first(self) -> None:
    """Nothing is named."""
    settings = QMediaEncoderSettings()
    self.assertIs(settings.fileFormat(), _Format.UnspecifiedFormat)
    self.assertIs(
        settings.videoCodec(), QMediaFormat.VideoCodec.Unspecified)
    self.assertIs(settings.audioCodec(), _Codec.Unspecified)
    self.assertEqual(settings.preferredSuffix(), '')
    self.assertFalse(settings.mimeType().isValid())
    self.assertIs(settings.encodingMode(),
                  QMediaRecorder.EncodingMode.ConstantQualityEncoding)
    self.assertIs(settings.quality(), QMediaRecorder.Quality.NormalQuality)
    size = settings.videoResolution()
    self.assertEqual((size.width(), size.height()), (-1, -1))
    for name in ('videoFrameRate', 'videoBitRate', 'audioBitRate',
                 'audioChannelCount', 'audioSampleRate'):
      with self.subTest(name=name):
        self.assertEqual(getattr(settings, name)(), -1)

  def test_settings_take_what_they_are_given(self) -> None:
    """Each setter, its getter, and '==' that sees the change."""
    for name, value in (
        ('EncodingMode', QMediaRecorder.EncodingMode.TwoPassEncoding),
        ('Quality', QMediaRecorder.Quality.HighQuality),
        ('VideoFrameRate', 25.0), ('VideoBitRate', 1000),
        ('AudioBitRate', 2000), ('AudioChannelCount', 2),
        ('AudioSampleRate', 48000)):
      with self.subTest(name=name):
        settings = QMediaEncoderSettings()
        getattr(settings, 'set%s' % name)(value)
        getter = getattr(settings, '%s%s' % (name[0].lower(), name[1:]))
        self.assertEqual(getter(), value)
        self.assertTrue(settings != QMediaEncoderSettings())
        self.assertFalse(settings == QMediaEncoderSettings())
        with self.assertRaises(DispatchException):
          getattr(settings, 'set%s' % name)(None)
    settings = QMediaEncoderSettings()
    settings.setVideoResolution(QSize(64, 48))
    self.assertEqual(settings.videoResolution().height(), 48)
    #  Qt keeps a whole number.
    settings.setVideoFrameRate(29.97)
    self.assertEqual(settings.videoFrameRate(), 29.0)

  def test_settings_have_a_format_of_their_own(self) -> None:
    """What 'mediaFormat' gives is a copy."""
    settings = self._createSettings()
    self.assertIs(settings.fileFormat(), _Format.Wave)
    self.assertIs(settings.audioCodec(), _Codec.Wave)
    self.assertEqual(settings.preferredSuffix(), 'wav')
    self.assertTrue(settings.mimeType().name().startswith('audio/'))
    media = settings.mediaFormat()
    media.setFileFormat(_Format.Ogg)
    self.assertIs(settings.fileFormat(), _Format.Wave)
    settings.setMediaFormat(media)
    self.assertIs(settings.fileFormat(), _Format.Ogg)

  def test_settings_are_copied(self) -> None:
    """As C++ copies them: what is changed after is of one alone."""
    first = QMediaEncoderSettings()
    first.setAudioBitRate(1000)
    for each in (QMediaEncoderSettings(first), copy.copy(first),
                 copy.deepcopy(first)):
      self.assertIsNot(each, first)
      self.assertTrue(each == first)
      self.assertFalse(each != first)
      each.setAudioBitRate(2000)
      self.assertEqual(first.audioBitRate(), 1000)
    for other in (None, 3, QMediaFormat()):
      self.assertFalse(first == other)
      self.assertTrue(first != other)
    with self.assertRaises(TypeError):
      hash(first)
    with self.assertRaises(DispatchException):
      QMediaEncoderSettings(None)

  def test_a_format_is_picked(self) -> None:
    """'resolveFormat' picks what this machine can write, and a codec for a
    picture where one is asked for."""
    video = QMediaFormat.ResolveFlags.RequiresVideo
    for args, pictures in (
        ((), False), ((QMediaFormat.ResolveFlags.NoFlags,), False),
        ((video,), True)):
      with self.subTest(args=args):
        settings = QMediaEncoderSettings()
        settings.resolveFormat(*args)
        self.assertIsNot(
            settings.fileFormat(), _Format.UnspecifiedFormat)
        self.assertIsNot(settings.audioCodec(), _Codec.Unspecified)
        self.assertNotEqual(settings.preferredSuffix(), '')
        found = settings.videoCodec() is not (
            QMediaFormat.VideoCodec.Unspecified)
        self.assertEqual(found, pictures)
