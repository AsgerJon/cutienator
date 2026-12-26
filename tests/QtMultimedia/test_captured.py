"""
TestCaptured has a program give the pictures a camera would give, and takes
stills and a film of them; and asks a camera, a window and a screen that are
none. By hand: Charon opens no device.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from copy import copy
from typing import Any, Callable, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QDebug, QSize, QUrl
from cutienator.QtGui import QColor, QGuiApplication, QImage, QWindow

from tests.cute.own_program import runProgram
from tests.heard_test import HeardTest
from tests.in_folder import InFolder

if 'QtMultimedia' not in Rituals.getInstalledParts():
  raise SkipTest('QtMultimedia is not installed here')

from cutienator.QtMultimedia import QAudioInput  # noqa: E402
from cutienator.QtMultimedia import QCamera, QCameraDevice  # noqa: E402
from cutienator.QtMultimedia import QCapturableWindow  # noqa: E402
from cutienator.QtMultimedia import QImageCapture  # noqa: E402
from cutienator.QtMultimedia import QMediaCaptureSession  # noqa: E402
from cutienator.QtMultimedia import QMediaDevices  # noqa: E402
from cutienator.QtMultimedia import QMediaMetaData  # noqa: E402
from cutienator.QtMultimedia import QMediaPlayer  # noqa: E402
from cutienator.QtMultimedia import QMediaRecorder  # noqa: E402
from cutienator.QtMultimedia import QScreenCapture  # noqa: E402
from cutienator.QtMultimedia import QtVideo  # noqa: E402
from cutienator.QtMultimedia import QVideoFrame  # noqa: E402
from cutienator.QtMultimedia import QVideoFrameInput  # noqa: E402
from cutienator.QtMultimedia import QVideoSink  # noqa: E402
from cutienator.QtMultimedia import QWindowCapture  # noqa: E402

RED, KEY = QColor(200, 40, 10), QMediaMetaData.Key
STATE = QMediaRecorder.RecorderState

#  A program with a window that X11 knows by a number and by its title.
ON_X11 = """
from cutienator.QtCore import QEventLoop
from cutienator.QtGui import QGuiApplication, QWindow
from cutienator.QtMultimedia import QCapturableWindow, QWindowCapture
app, shown = QGuiApplication(['one']), QWindow()
shown.setTitle('needle')
shown.resize(50, 40)
shown.show()
for _ in range(1000):
  if not shown.isExposed():
    app.processEvents(QEventLoop.ProcessEventsFlag.AllEvents, 10)
none, known, one = QCapturableWindow(), QCapturableWindow(shown), (
    QWindowCapture())
kept, told = QCapturableWindow(known), []
print(known.isValid(), known.description())
print(known == none, known != none, known == kept, known != kept)
one.windowChanged.connect(lambda each: told.append(each == kept))
one.setWindow(known)
one.setWindow(kept)
print(one.window() == kept, one.window() == none, told)
known.swap(none)
print(known.isValid(), none.isValid(), known == kept, none == kept)
"""


class TestCaptured(HeardTest, InFolder):
  """QImageCapture, QMediaRecorder, QCamera, QScreenCapture and
  QWindowCapture."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A session that sees what the program gives it."""
    super().setUp()
    self.session, self.sink = QMediaCaptureSession(), QVideoSink()
    self.given = QVideoFrameInput()
    self.session.setVideoFrameInput(self.given)
    self.session.setVideoSink(self.sink)
    picture = QImage(64, 48, QImage.Format.Format_RGB32)
    picture.fill(RED)
    self.frame = QVideoFrame(picture)

  def feed(self, isDone: Callable[[], Any]) -> None:
    """Gives one picture after the other until something is so."""

    def look() -> Any:
      """Gives one more."""
      self.given.sendVideoFrame(self.frame)
      return isDone()

    self.until(look)

  def assertRed(self, picture: QImage) -> None:
    """Asserts that a picture is the one given; packing it as a film or a
    photograph may move each color by a little."""
    self.assertEqual((picture.width(), picture.height()), (64, 48))
    found = picture.pixelColor(30, 20).getRgb()
    for one, other in zip(found[:3], RED.getRgb()):
      self.assertLess(abs(one - other), 12)

  def test_still(self) -> None:
    """A still is taken of what is seen."""
    one, told = QImageCapture(), []
    self.assertIsNone(one.captureSession())
    self.assertFalse(one.isAvailable())
    #  Nobody it belongs to: it says so, and gives no number.
    self.assertEqual(one.capture(), -1)
    self.assertNotEqual(one.error(), QImageCapture.Error.NoError)
    self.assertNotEqual(one.errorString(), '')
    self.session.setImageCapture(one)
    self.assertIs(one.captureSession(), self.session)
    one.imageCaptured.connect(
        lambda number, image: told.append((number, QImage(image))))
    #  Qt asks the camera of the session for these two, and there is none:
    #  a still is taken all the same.
    self.assertFalse(one.isAvailable())
    self.assertFalse(one.isReadyForCapture())
    number = one.capture()
    self.assertGreater(number, 0)
    self.feed(lambda: told)
    self.assertEqual(told[0][0], number)
    self.assertRed(told[0][1])
    self.assertEqual((one.error(), one.errorString()),
                     (QImageCapture.Error.NoError, ''))
    #  A file is only written where there is a camera.
    path, wrong = '%s/needle.png' % self.folder, []
    one.errorOccurred.connect(lambda *args: wrong.append(args[:2]))
    self.assertEqual(one.captureToFile(path), -1)
    self.assertEqual(one.error(), QImageCapture.Error.NotReadyError)
    self.assertNotEqual(one.errorString(), '')
    self.assertEqual(wrong, [(-1, QImageCapture.Error.NotReadyError)])
    self.assertFalse(os.path.exists(path))

  def test_told_of_a_still(self) -> None:
    """What comes with a still, told by the program."""
    one, told = QImageCapture(), []
    known = QMediaMetaData()
    known.insert(KEY.Title, 'needle')
    one.imageMetadataAvailable.connect(
        lambda number, found: told.append((number, found.stringValue(
            KEY.Title))))
    one.imageAvailable.connect(
        lambda number, frame: told.append((number, frame.width())))
    one.imageMetadataAvailable.emit(3, known)
    one.imageAvailable.emit(4, self.frame)
    self.assertEqual(told, [(3, 'needle'), (4, 64)])

  def test_forms_of_a_still(self) -> None:
    """The forms a still may be written in, each with its name."""
    kind = QImageCapture.FileFormat
    found = [*QImageCapture.supportedFormats()]
    self.assertEqual(len({*found}), len(found))
    self.assertNotIn(kind.UnspecifiedFormat, found)
    self.assertEqual(
        [QImageCapture.fileFormatName(each)
         for each in (kind.JPEG, kind.PNG)], ['JPEG', 'PNG'])
    #  Word for word as in Qt's qimagecapture.cpp.
    for each, said in (
        (kind.UnspecifiedFormat, 'Unspecified image format'),
        (kind.JPEG, 'JPEG'), (kind.PNG, 'PNG'), (kind.WebP, 'WebP'),
        (kind.Tiff, 'Tiff')):
      self.assertEqual(QImageCapture.fileFormatDescription(each), said)

  def test_said_of_it(self) -> None:
    """What is said of a still or a film is added to what was said."""
    still, film = QImageCapture(), QMediaRecorder()
    self.session.setImageCapture(still)
    #  Without a session a film forgets it at once: so Qt has it.
    self.session.setRecorder(film)
    for one in (still, film):
      with self.subTest(kind=type(one).__name__):
        first, more = QMediaMetaData(), QMediaMetaData()
        first.insert(KEY.Title, 'hay')
        first.insert(KEY.Author, 'Karen')
        more.insert(KEY.Title, 'needle')
        one.setMetaData(first)
        one.addMetaData(more)
        self.assertEqual(
            [one.metaData().stringValue(key)
             for key in (KEY.Title, KEY.Author)], ['needle', 'Karen'])

  def test_film(self) -> None:
    """A film is made of the pictures, held for a while, and ended."""
    one, states = QMediaRecorder(), []
    self.assertIsNone(one.captureSession())
    self.assertFalse(one.isAvailable())
    self.session.setRecorder(one)
    self.assertIs(one.captureSession(), self.session)
    self.assertTrue(one.isAvailable())
    self.assertEqual(one.errorString(), '')
    one.recorderStateChanged.connect(states.append)
    one.setOutputLocation(QUrl.fromLocalFile('%s/a' % self.folder))
    one.record()
    if one.error() == QMediaRecorder.Error.FormatError:
      raise SkipTest('this Qt makes no film')
    self.assertEqual(one.error(), QMediaRecorder.Error.NoError)
    self.feed(lambda: one.duration() > 0)
    one.pause()
    self.assertEqual(one.recorderState(), STATE.PausedState)
    one.record()
    self.assertEqual(one.recorderState(), STATE.RecordingState)
    self.feed(lambda: True)
    one.stop()
    self.until(lambda: one.recorderState() == STATE.StoppedState)
    self.assertEqual(states, [
        STATE.RecordingState, STATE.PausedState, STATE.RecordingState,
        STATE.StoppedState])
    path = one.actualLocation().toLocalFile()
    self.assertGreater(os.path.getsize(path), 0)
    self.assertLookedAt(path)

  def test_film_nowhere(self) -> None:
    """A film that is to lie in a folder that is not there is not begun,
    and it says why."""
    one = QMediaRecorder()
    told = self.listen(one.errorOccurred)
    self.session.setRecorder(one)
    self.assertEqual((one.error(), one.errorString()),
                     (QMediaRecorder.Error.NoError, ''))
    one.setOutputLocation(QUrl.fromLocalFile('%s/no/a' % self.folder))
    one.record()
    self.until(lambda: told)
    if one.error() == QMediaRecorder.Error.FormatError:
      raise SkipTest('this Qt makes no film')
    self.assertNotEqual(one.error(), QMediaRecorder.Error.NoError)
    self.assertNotEqual(one.errorString(), '')
    self.assertEqual(told[0], (one.error(), one.errorString()))
    self.until(lambda: one.recorderState() == STATE.StoppedState)
    self.assertFalse(os.path.exists('no'))

  def assertLookedAt(self, path: str) -> None:
    """Asserts that a player knows a film again."""
    one = QMediaPlayer()
    kind, error = QMediaPlayer.MediaStatus, QMediaPlayer.Error
    one.setSource(QUrl.fromLocalFile(path))
    self.until(lambda: one.mediaStatus() in (
        kind.LoadedMedia, kind.InvalidMedia))
    self.assertEqual(one.error(), error.NoError)
    self.assertTrue(one.hasVideo())
    self.assertFalse(one.hasAudio())
    self.assertEqual(
        one.metaData().value(KEY.Resolution).toSize(), QSize(64, 48))
    #  Loaded is not begun: nothing waits to be shown.
    self.assertEqual(one.bufferProgress(), 0.0)
    told = []  # type: List[Any]
    one.bufferProgressChanged.connect(
        lambda part: told.append((part, one.bufferProgress())))
    one.play()
    #  Then some of it is there; how much is told as it is asked.
    self.until(lambda: told)
    self.assertTrue(all(part == found for part, found in told))
    self.assertTrue(0.0 < told[0][0] <= 1.0)
    whole = one.bufferedTimeRange()
    self.assertTrue(whole.isEmpty()
                    or whole.latestTime() <= one.duration())
    #  Whether a program may choose shows as it chooses.
    chosen, can = [], QMediaPlayer.PitchCompensationAvailability
    for isOn in (False, True):
      one.setPitchCompensation(isOn)
      chosen.append(one.pitchCompensation())
    self.assertEqual(
        chosen, {can.Available: [False, True], can.AlwaysOn: [True, True],
                 can.Unavailable: [False, False]}[
                     one.pitchCompensationAvailability()])
    one.setSource(QUrl())

  def test_no_camera(self) -> None:
    """A camera that is none shows nothing, whatever it is told."""
    device = QCameraDevice()
    self.assertTrue(device.isNull())
    self.assertEqual(
        (bytes(device.id()), device.description(), device.isDefault()),
        (b'', '', False))
    self.assertEqual(
        device.position(), QCameraDevice.Position.UnspecifiedPosition)
    self.assertEqual(
        ([*device.photoResolutions()], [*device.videoFormats()]), ([], []))
    self.assertEqual(device.correctionAngle().value, 0)
    self.assertIsInstance(device.correctionAngle(), QtVideo.Rotation)
    for same in (QCameraDevice(), QCameraDevice(device), copy(device)):
      self.assertTrue(device == same)
      self.assertFalse(device != same)
    if [*QMediaDevices.videoInputs()]:
      raise SkipTest('this machine has a camera, and Qt takes that one')
    one, active = QCamera(device), []
    one.activeChanged.connect(active.append)
    self.assertFalse(one.isAvailable())
    self.assertEqual(one.error(), QCamera.Error.CameraError)
    self.assertNotEqual(one.errorString(), '')
    self.assertIsNone(one.captureSession())
    self.session.setCamera(one)
    self.assertIs(one.captureSession(), self.session)
    self.assertIs(self.session.camera(), one)
    one.start()
    self.assertFalse(one.isActive())
    one.setActive(True)
    self.assertFalse(one.isActive())
    one.stop()
    one.setCameraDevice(device)
    self.assertTrue(one.cameraDevice().isNull())
    self.assertEqual(active, [])
    #  What a camera cannot do it is not told to do.
    before = one.focusDistance()
    one.setFocusDistance(.25)
    self.assertEqual(one.focusDistance(), before)
    one.zoomTo(3., 1.)
    self.assertEqual(one.zoomFactor(), one.minimumZoomFactor())
    one.setAutoExposureTime()
    one.setAutoIsoSensitivity()
    self.assertEqual(
        (one.manualExposureTime(), one.manualIsoSensitivity()), (-1., -1))
    self.assertEqual(one.exposureTime(), -1.)

  def test_parts_of_a_session(self) -> None:
    """A session has one of each, and each knows its session."""
    one, sound = QMediaCaptureSession(), QAudioInput()
    told = []  # type: List[Any]
    one.audioInputChanged.connect(lambda: told.append(one.audioInput()))
    one.setAudioInput(sound)
    self.assertIs(one.audioInput(), sound)
    one.setAudioInput(None)
    self.assertIsNone(one.audioInput())
    self.assertEqual(told, [sound, None])
    for name, kind in (('screenCapture', QScreenCapture),
                       ('windowCapture', QWindowCapture)):
      with self.subTest(name=name):
        part = kind()
        set_ = getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))
        self.assertIsNone(getattr(one, name)())
        self.assertIsNone(part.captureSession())
        set_(part)
        self.assertIs(getattr(one, name)(), part)
        self.assertIs(part.captureSession(), one)
        set_(None)
        self.assertIsNone(part.captureSession())

  def test_window(self) -> None:
    """A window that is none can be asked for, and compared."""
    one, told, windows = QWindowCapture(), [], []
    self.session.setWindowCapture(one)
    none, window = QCapturableWindow(), QWindow()
    self.assertEqual((none.isValid(), none.description()), (False, ''))
    same = QCapturableWindow(none)
    self.assertTrue(none == same)
    self.assertFalse(none != same)
    other = QCapturableWindow(window)
    kept = QCapturableWindow(other)
    other.swap(none)
    self.assertTrue(none == kept)
    self.assertTrue(other == same)
    one.errorOccurred.connect(lambda why, text: told.append((why, text)))
    one.windowChanged.connect(windows.append)
    one.setWindow(same)
    self.assertTrue(one.window() == same)
    self.assertFalse(one.isActive())
    #  X11 looks at a window that is none until it is told to stop; any
    #  other says at once that there is none.
    for begin in (one.start, lambda: one.setActive(True)):
      del told[:]
      begin()
      self.assertEqual(one.isActive(), not told)
      self.assertEqual(
          [(one.error(), one.errorString())] if told else [], told)
      self.assertLessEqual(
          {why for why, _ in told}, {QWindowCapture.Error.NotFound})
      one.stop()
      self.assertFalse(one.isActive())
    one.windowChanged.emit(kept)
    self.assertTrue(windows[-1] == kept)
    #  Each window there is can be told from the others.
    found = [*QWindowCapture.capturableWindows()]
    self.assertTrue(all(each.isValid() for each in found))
    self.assertFalse(any(one == other for at, one in enumerate(found)
                         for other in found[:at]))
    data = QByteArray()
    debug = QDebug(data)
    same.__rlshift__(debug)
    del debug
    self.assertIn(b'apturable', bytes(data))

  def test_window_of_x11(self) -> None:
    """A window that is there has its title, is not none, and changes place
    with none."""
    if self.app.platformName() != 'xcb':
      raise SkipTest('only X11 knows the windows of a program so')
    self.putBackLater('XDG_SESSION_TYPE')
    #  Qt looks here whether it may ask X11.
    os.environ['XDG_SESSION_TYPE'] = 'x11'
    self.assertEqual(runProgram(ON_X11).split('\n')[:4], [
        'True needle', 'False True True False', 'True False [True]',
        'False True False True'])

  def test_screen(self) -> None:
    """A screen in memory is looked at: what is seen is as large as it."""
    if self.app.platformName() not in ('offscreen', 'xcb'):
      raise SkipTest('only a user may let a program look at this screen')
    one, screens, screen = QScreenCapture(), [], self.app.primaryScreen()
    session, sink = QMediaCaptureSession(), QVideoSink()
    session.setScreenCapture(one)
    session.setVideoSink(sink)
    one.screenChanged.connect(screens.append)
    one.setScreen(screen)
    self.assertIs(one.screen(), screen)
    one.setActive(True)
    self.assertTrue(one.isActive())
    self.assertEqual((one.error(), one.errorString()),
                     (QScreenCapture.Error.NoError, ''))
    self.until(lambda: sink.videoFrame().isValid())
    self.assertEqual(sink.videoFrame().size(),
                     screen.size() * screen.devicePixelRatio())
    one.setActive(False)
    self.assertFalse(one.isActive())
    del screens[:]
    one.screenChanged.emit(screen)
    self.assertEqual(screens, [screen])
