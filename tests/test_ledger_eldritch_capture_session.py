"""
TestLedgerEldritchCaptureSession tests what Qt has behind a
QMediaCaptureSession: the QPlatformMediaCaptureSession
'QMediaCaptureSession.platformSession' gives, and the QPlatformCamera,
QPlatformSurfaceCapture, QPlatformVideoFrameInput and QPlatformImageCapture
it hands out, with their QPlatformVideoSource and QImageEncoderSettings.
They were written by hand on 2026-12-17 (the ledger's P95). It tests too that
a QCamera with no camera on the machine answers (P174), and that a program
may end with a capture running (P175). What each test expects was first seen
with Qt 6.12.0.

Nothing of the user is recorded: the screen is that of Qt's platform
'offscreen', captured the way Qt names 'grabwindow', and a machine with a
camera skips the tests of one.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import subprocess
import sys
import tempfile
import threading
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QEventLoop, QObject
from cutienator.QtCore import QPointF, QSize, Qt, QTimer
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtMultimedia import QCamera, QCameraDevice, QCameraFormat
from cutienator.QtMultimedia import QCapturableWindow, QImageCapture
from cutienator.QtMultimedia import QImageEncoderSettings, QMediaDevices
from cutienator.QtMultimedia import QMediaCaptureSession, QMediaMetaData
from cutienator.QtMultimedia import QMediaRecorder, QPlatformCamera
from cutienator.QtMultimedia import QPlatformImageCapture
from cutienator.QtMultimedia import QPlatformMediaCaptureSession
from cutienator.QtMultimedia import QPlatformSurfaceCapture
from cutienator.QtMultimedia import QPlatformVideoFrameInput
from cutienator.QtMultimedia import QPlatformVideoSource, QScreenCapture
from cutienator.QtMultimedia import QVideoFrame, QVideoFrameInput
from cutienator.QtMultimedia import QVideoSink, QWindowCapture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Tuple

#  Qt asks once, at the first capture: pictures of Qt's own screen.
os.environ['QT_SCREEN_CAPTURE_BACKEND'] = 'grabwindow'
os.environ['QT_WINDOW_CAPTURE_BACKEND'] = 'grabwindow'


class TestLedgerEldritchCaptureSession(BaseTest):
  """Tests of the platform side of a capture session."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, and a look for the plugin."""
    if 'QtMultimedia' not in Rituals.getInstalledParts():
      raise SkipTest('QtMultimedia is not installed here')
    cls.app = QCoreApplication.instance() or QGuiApplication(sys.argv[:1])
    if QGuiApplication.platformName() != 'offscreen':
      raise SkipTest("the screen here is not that of 'offscreen'")
    if QMediaCaptureSession().platformSession() is None:
      raise SkipTest('Qt has no plugin that records here')

  def _screen(self) -> Tuple[
      QMediaCaptureSession, QScreenCapture, QPlatformSurfaceCapture]:
    """A session with a capture of the screen, which stops with the test."""
    session, capture = QMediaCaptureSession(), QScreenCapture()
    session.setScreenCapture(capture)
    source = session.platformSession().screenCapture()
    if source is None:
      self.skipTest('the plugin of Qt here captures no screen')
    self.addCleanup(capture.stop)
    return session, capture, source

  def _camera(self) -> Tuple[
      QMediaCaptureSession, QCamera, QPlatformCamera]:
    """A session with a QCamera that has no camera behind it."""
    if len(QMediaDevices.videoInputs()):
      self.skipTest('this machine has a camera, which is left alone')
    session, camera = QMediaCaptureSession(), QCamera()
    session.setCamera(camera)
    source = session.platformSession().camera()
    if source is None:
      self.skipTest('the plugin of Qt here has no camera')
    return session, camera, source

  def _frames(self) -> Tuple[
      QMediaCaptureSession, QVideoFrameInput, QPlatformVideoFrameInput]:
    """A session that takes frames of the test, shown in a QVideoSink."""
    session, given, sink = (
        QMediaCaptureSession(), QVideoFrameInput(), QVideoSink())
    session.setVideoFrameInput(given)
    source = session.platformSession().videoFrameInput()
    if source is None:
      self.skipTest('the plugin of Qt here takes no frames')
    session.setVideoSink(sink)
    self.addCleanup(lambda kept=sink: None)
    return session, given, source

  @staticmethod
  def _red(width: int, height: int) -> QVideoFrame:
    """A red frame."""
    image = QImage(width, height, QImage.Format.Format_RGB32)
    image.fill(Qt.GlobalColor.red)
    return QVideoFrame(image)

  @staticmethod
  def _waitFor(done: Callable[[], bool], limit: int = 5000) -> None:
    """Runs Qt's loop until something is so, for a while at most."""
    loop, look, end = QEventLoop(), QTimer(), QTimer()
    look.timeout.connect(lambda: loop.quit() if done() else None)
    end.timeout.connect(loop.quit)
    look.start(5)
    end.start(limit)
    loop.exec()
    look.stop()
    end.stop()

  @staticmethod
  def _remove(one: QObject) -> None:
    """Has Qt remove a QObject now."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SESSION  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_session(self) -> None:
    """The same object each time, which knows its session, and is empty."""
    session = QMediaCaptureSession()
    platform = session.platformSession()
    self.assertIs(type(platform), QPlatformMediaCaptureSession)
    self.assertIs(session.platformSession(), platform)
    self.assertIs(platform.captureSession(), session)
    for name in ('camera', 'screenCapture', 'windowCapture',
                 'videoFrameInput', 'imageCapture', 'mediaRecorder'):
      self.assertIsNone(getattr(platform, name)(), name)
    self.assertEqual(platform.activeVideoSources(), [])

  def test_what_is_behind_each(self) -> None:
    """Each thing of the session has its own class behind it, and the
    session tells as it comes."""
    session = QMediaCaptureSession()
    platform, heard = session.platformSession(), []
    for signal in ('cameraChanged', 'imageCaptureChanged', 'encoderChanged'):
      getattr(platform, signal).connect(
          lambda name=signal: heard.append(name))
    picture, recorder = QImageCapture(), QMediaRecorder()
    session.setImageCapture(picture)
    session.setRecorder(recorder)
    self.assertEqual(heard, ['imageCaptureChanged', 'encoderChanged'])
    self.assertIs(type(platform.imageCapture()), QPlatformImageCapture)
    self.assertIs(platform.imageCapture().imageCapture(), picture)
    self.assertIs(platform.mediaRecorder(), recorder.platformRecoder())
    session.setRecorder(None)
    session.setImageCapture(None)
    self.assertEqual(heard[2:], ['encoderChanged', 'imageCaptureChanged'])
    self.assertIsNone(platform.mediaRecorder())
    self.assertIsNone(platform.imageCapture())

  def test_screen_window_and_frames_tell(self) -> None:
    """The three sources that are no camera, with their signals."""
    session, capture, source = self._screen()
    platform, heard = session.platformSession(), []
    for signal in ('screenCaptureChanged', 'windowCaptureChanged',
                   'videoFrameInputChanged'):
      getattr(platform, signal).connect(
          lambda name=signal: heard.append(name))
    window, frames = QWindowCapture(), QVideoFrameInput()
    session.setWindowCapture(window)
    session.setVideoFrameInput(frames)
    session.setScreenCapture(None)
    self.assertEqual(heard, [
        'windowCaptureChanged', 'videoFrameInputChanged',
        'screenCaptureChanged'])
    self.assertIs(type(source), QPlatformSurfaceCapture)
    self.assertIs(
        type(platform.windowCapture()), QPlatformSurfaceCapture)
    self.assertIs(
        type(platform.videoFrameInput()), QPlatformVideoFrameInput)
    self.assertIsNotNone(capture)

  def test_active_sources(self) -> None:
    """Those that give pictures now, in Qt's order, each of its class."""
    session, capture, source = self._screen()
    platform, frames = session.platformSession(), QVideoFrameInput()
    self.assertEqual(platform.activeVideoSources(), [])
    capture.start()
    self.assertEqual(len(platform.activeVideoSources()), 1)
    self.assertIs(platform.activeVideoSources()[0], source)
    session.setVideoFrameInput(frames)
    first, second = platform.activeVideoSources()
    self.assertIs(first, platform.videoFrameInput())
    self.assertIs(second, source)

  def test_eldritch(self) -> None:
    """A program makes none of them, and removes none."""
    for cls in (QPlatformMediaCaptureSession, QPlatformVideoSource,
                QPlatformCamera, QPlatformSurfaceCapture,
                QPlatformVideoFrameInput, QPlatformImageCapture):
      with self.assertRaises(EldritchError):
        cls()
    session = QMediaCaptureSession()
    platform = session.platformSession()
    with self.assertRaises(RuntimeError) as caught:
      platform.deleteLater()
    self.assertIn('its QMediaCaptureSession', str(caught.exception))
    with self.assertRaises(RuntimeError):
      platform.setParent(QObject())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SCREEN # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_pictures_of_the_screen(self) -> None:
    """Each picture comes to a function, on the thread of the program."""
    _, capture, source = self._screen()
    main, seen, active = threading.main_thread(), [], []
    source.newVideoFrame.connect(lambda frame: seen.append((
        threading.current_thread() is main, frame.width(), frame.height())))
    source.activeChanged.connect(active.append)
    self.assertIs(source.frameFormat().isValid(), False)
    capture.start()
    self.assertIs(source.isActive(), True)
    size = source.frameFormat().frameSize()
    self._waitFor(lambda: len(seen) > 2)
    capture.stop()
    self.assertGreater(len(seen), 2)
    self.assertEqual(set(seen), {(True, size.width(), size.height())})
    self.assertEqual(active, [True, False])
    self.assertIs(source.isActive(), False)
    self.assertIsNone(source.ffmpegHWPixelFormat())

  def test_pictures_with_nothing_held(self) -> None:
    """The connection stays where the cute object is let go of at once."""
    session, capture, source = self._screen()
    del source
    seen = []
    session.platformSession().screenCapture().newVideoFrame.connect(
        lambda frame: seen.append(frame.width()))
    gc.collect()
    session.platformSession().screenCapture().setActive(True)
    self.assertIs(capture.isActive(), True)
    self._waitFor(lambda: len(seen) > 1)
    self.assertGreater(len(seen), 1)

  def test_pictures_on_the_thread_of_qt(self) -> None:
    """A direct connection runs there, and stopping waits for it."""
    _, capture, source = self._screen()
    main, seen = threading.main_thread(), []
    source.newVideoFrame.connect(
        lambda _: seen.append(threading.current_thread() is main),
        Qt.ConnectionType.DirectConnection)
    for count in range(1, 6):
      capture.start()
      self._waitFor(lambda least=count: len(seen) >= least)
      capture.stop()
    self.assertGreaterEqual(len(seen), 5)
    self.assertEqual(set(seen), {False})

  def test_second_place(self) -> None:
    """The pictures shown in the sink of the session and in another."""
    session, capture, source = self._screen()
    first, second = QVideoSink(), QVideoSink()
    session.setVideoSink(first)
    source.newVideoFrame.connect(second.setVideoFrame)
    capture.start()
    self._waitFor(lambda: first.videoFrame().isValid() and
                  second.videoFrame().isValid())
    capture.stop()
    self.assertGreater(second.videoFrame().width(), 0)
    self.assertEqual(first.videoFrame().width(), second.videoFrame().width())

  def test_settings_of_a_capture(self) -> None:
    """The frame rate is that of the QScreenCapture; the pointer and the
    shadow are known here alone."""
    _, capture, source = self._screen()
    self.assertIsNone(source.frameRate())
    heard = []
    capture.maximumFrameRateChanged.connect(lambda: heard.append(True))
    source.setFrameRate(20)
    self.assertEqual((source.frameRate(), capture.maximumFrameRate()),
                     (20.0, 20.0))
    source.setFrameRate(None)
    self.assertIsNone(source.frameRate())
    self.assertEqual(heard, [True, True])
    self.assertEqual((source.ignoreCursor(), source.ignoreDropShadow()),
                     (False, False))
    source.setIgnoreCursor(True)
    source.setIgnoreDropShadow(True)
    self.assertEqual((source.ignoreCursor(), source.ignoreDropShadow()),
                     (True, True))
    with self.assertRaises(DispatchException):
      source.setFrameRate('fast')

  def test_screen_as_a_source(self) -> None:
    """A screen or None is taken; a window, which ended the program as
    'QScreenCapture.screen' was asked after it, is refused."""
    _, capture, source = self._screen()
    self.assertIsNone(source.source())
    primary = QGuiApplication.primaryScreen()
    source.setSource(primary)
    self.assertIs(source.source(), primary)
    self.assertIs(capture.screen(), primary)
    with self.assertRaises(TypeException):
      source.setSource(QCapturableWindow())
    self.assertIs(capture.screen(), primary)
    source.setSource(None)
    self.assertIsNone(source.source())
    self.assertIsNone(capture.screen())

  def test_window_as_a_source(self) -> None:
    """Behind a QWindowCapture a window is taken, and nothing else. The
    window is not valid, so the capture tells an error."""
    session, capture = QMediaCaptureSession(), QWindowCapture()
    session.setWindowCapture(capture)
    source = session.platformSession().windowCapture()
    if source is None:
      self.skipTest('the plugin of Qt here captures no window')
    self.assertIsInstance(source.source(), QCapturableWindow)
    self.assertIs(source.source().isValid(), False)
    source.setSource(QCapturableWindow())
    for wrong in (None, QGuiApplication.primaryScreen()):
      with self.assertRaises(TypeException):
        source.setSource(wrong)
    with self.assertRaises(DispatchException):
      source.setSource('derp')
    heard = []
    source.errorOccurred.connect(lambda *told: heard.append(told))
    source.setActive(True)
    Error = QPlatformSurfaceCapture.Error
    self.assertIs(source.isActive(), False)
    self.assertIs(source.error(), Error.NotFound)
    self.assertIs(capture.error(), QWindowCapture.Error.NotFound)
    self.assertIs(source.hasError(), True)
    self.assertEqual(heard, [(Error.NotFound, source.errorString())])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FRAMES OF A PROGRAM  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_frames(self) -> None:
    """Each frame sent is told of, once something is to have it."""
    _, given, source = self._frames()
    seen = []
    source.newVideoFrame.connect(
        lambda frame: seen.append((frame.width(), frame.height())))
    source.encoderUpdated.connect(lambda: seen.append('encoder'))
    self.assertIs(given.sendVideoFrame(self._red(16, 8)), True)
    self.assertEqual(seen, [(16, 8)])
    source.encoderUpdated.emit()
    self.assertEqual(seen[1:], ['encoder'])
    source.setActive(False)
    self.assertIs(source.isActive(), True)
    self.assertEqual((source.hasError(), source.errorString()), (False, ''))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STILL PICTURES # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_picture_into_a_file(self) -> None:
    """A picture of a frame, made smaller, told of step by step."""
    session, given, _ = self._frames()
    capture = QImageCapture()
    session.setImageCapture(capture)
    source, seen = session.platformSession().imageCapture(), []
    self.assertIs(source.isReadyForCapture(), True)
    source.readyForCaptureChanged.connect(
        lambda ready: seen.append(('ready', ready)))
    source.imageExposed.connect(lambda one: seen.append(('exposed', one)))
    source.imageMetadataAvailable.connect(
        lambda one, data: seen.append(('data', one, type(data))))
    source.imageAvailable.connect(
        lambda one, frame: seen.append(('frame', one, frame.width())))
    source.imageCaptured.connect(
        lambda one, image: seen.append(('image', one, image.width())))
    source.imageSaved.connect(
        lambda one, name: seen.append(('saved', one, name)))
    settings = source.imageSettings()
    settings.setFormat(QImageCapture.FileFormat.PNG)
    settings.setResolution(10, 5)
    source.setImageSettings(settings)
    self.assertEqual(source.imageSettings(), settings)
    self.assertIs(capture.fileFormat(), QImageCapture.FileFormat.PNG)
    self.assertEqual(capture.resolution().width(), 10)
    with tempfile.TemporaryDirectory() as folder:
      name = os.path.join(folder, 'made.png')
      number = source.capture(name)
      given.sendVideoFrame(self._red(40, 20))
      self._waitFor(lambda: ('ready', True) in seen)
      made = QImage(name)
      self.assertEqual((made.width(), made.height()), (10, 5))
      self.assertEqual(made.pixelColor(1, 1).name(), '#ff0000')
    self.assertEqual([one[0] for one in seen], [
        'ready', 'exposed', 'data', 'frame', 'image', 'saved', 'ready'])
    self.assertEqual(seen[2:5], [
        ('data', number, QMediaMetaData), ('frame', number, 40),
        ('image', number, 10)])
    self.assertEqual(os.path.basename(seen[5][2]), 'made.png')

  def test_picture_of_nothing(self) -> None:
    """With no source there is no picture: -1, and the signal says why."""
    session, capture = QMediaCaptureSession(), QImageCapture()
    session.setImageCapture(capture)
    source, told = session.platformSession().imageCapture(), []
    source.error.connect(lambda *one: told.append(one))
    self.assertIs(source.isReadyForCapture(), False)
    self.assertEqual(source.captureToBuffer(), -1)
    self._waitFor(lambda: bool(told))
    self.assertEqual(told[0][:2], (
        -1, QImageCapture.Error.ResourceError.value))
    data = QMediaMetaData()
    data.insert(QMediaMetaData.Key.Title, 'derp')
    source.setMetaData(data)
    self.assertEqual(source.metaData(), data)
    self.assertIn('ready', QPlatformImageCapture.msgCameraNotReady())
    self.assertIn(
        'QImageCapture', QPlatformImageCapture.msgImageCaptureNotSet())

  def test_image_settings(self) -> None:
    """Made, copied and compared, as any value."""
    Format, Quality = QImageCapture.FileFormat, QImageCapture.Quality
    one = QImageEncoderSettings()
    self.assertIs(one.format(), Format.UnspecifiedFormat)
    self.assertIs(one.quality(), Quality.NormalQuality)
    self.assertIs(one.resolution().isValid(), False)
    two = QImageEncoderSettings(one)
    self.assertTrue(one == two)
    self.assertFalse(one != two)
    two.setResolution(QSize(4, 3))
    self.assertTrue(one != two)
    self.assertEqual(two.resolution().height(), 3)
    three = copy.deepcopy(two)
    self.assertEqual((copy.copy(two), three), (two, two))
    two.setQuality(Quality.LowQuality)
    self.assertNotEqual(two, three)
    self.assertNotEqual(two, 5)
    for wrong in (lambda: two.setFormat(None),
                  lambda: two.setResolution(None),
                  lambda: two.setQuality(QSize())):
      with self.assertRaises(DispatchException):
        wrong()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A CAMERA # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_no_camera(self) -> None:
    """A QCamera on a machine with none: every question has an answer.
    'exposureTime' and 'setFocusDistance' ended the program on Linux."""
    _, camera, source = self._camera()
    self.assertIs(camera.error(), QCamera.Error.CameraError)
    self.assertEqual(camera.exposureTime(), -1.0)
    camera.setFocusDistance(0.5)
    self.assertEqual(camera.focusDistance(), 1.0)
    self.assertEqual(source.exposureTime(), -1.0)
    source.setFocusDistance(0.5)
    self.assertEqual(source.focusDistance(), 1.0)

  def test_camera(self) -> None:
    """What is behind a QCamera says what that says."""
    session, camera, source = self._camera()
    self.assertIs(type(source), QPlatformCamera)
    self.assertIs(source.parent(), camera)
    self.assertEqual(session.platformSession().activeVideoSources(), [])
    for here, there in (
        ('error', 'error'), ('errorString', 'errorString'),
        ('supportedFeatures', 'supportedFeatures'),
        ('focusMode', 'focusMode'), ('minZoomFactor', 'minimumZoomFactor'),
        ('maxZoomFactor', 'maximumZoomFactor'),
        ('zoomFactor', 'zoomFactor'), ('flashMode', 'flashMode'),
        ('isFlashReady', 'isFlashReady'), ('torchMode', 'torchMode'),
        ('exposureMode', 'exposureMode'),
        ('exposureCompensation', 'exposureCompensation'),
        ('isoSensitivity', 'isoSensitivity'),
        ('manualIsoSensitivity', 'manualIsoSensitivity'),
        ('minIso', 'minimumIsoSensitivity'),
        ('maxIso', 'maximumIsoSensitivity'),
        ('manualExposureTime', 'manualExposureTime'),
        ('minExposureTime', 'minimumExposureTime'),
        ('maxExposureTime', 'maximumExposureTime'),
        ('whiteBalanceMode', 'whiteBalanceMode'),
        ('colorTemperature', 'colorTemperature'),
        ('isActive', 'isActive')):
      self.assertEqual(getattr(source, here)(), getattr(camera, there)(),
                       here)
    self.assertEqual(source.focusPoint(), camera.focusPoint())
    self.assertEqual(source.customFocusPoint(), camera.customFocusPoint())
    self.assertIs(source.cameraFormat().isNull(), True)
    self.assertIs(source.frameFormat().isValid(), False)

  def test_camera_set(self) -> None:
    """Every setter is taken with no camera there, and changes nothing."""
    _, camera, source = self._camera()
    source.setActive(True)
    source.setCamera(QCameraDevice())
    source.setCameraFormat(QCameraFormat())
    source.setFocusMode(QCamera.FocusMode.FocusModeManual)
    source.setCustomFocusPoint(QPointF(0.5, 0.5))
    source.zoomTo(2.0)
    source.zoomTo(2.0, 1.0)
    source.setFlashMode(QCamera.FlashMode.FlashAuto)
    source.setTorchMode(QCamera.TorchMode.TorchOff)
    source.setExposureMode(QCamera.ExposureMode.ExposureManual)
    source.setExposureCompensation(1.0)
    source.setManualIsoSensitivity(100)
    source.setManualExposureTime(0.1)
    source.setColorTemperature(0)
    source.setWhiteBalanceMode(QCamera.WhiteBalanceMode.WhiteBalanceAuto)
    self.assertIs(camera.isActive(), False)
    self.assertEqual(camera.zoomFactor(), 1.0)
    self.assertIs(source.isFocusModeSupported(
        QCamera.FocusMode.FocusModeAuto), True)
    self.assertIs(source.isExposureModeSupported(
        QCamera.ExposureMode.ExposureAuto), True)
    self.assertIs(source.isWhiteBalanceModeSupported(
        QCamera.WhiteBalanceMode.WhiteBalanceAuto), True)
    self.assertIs(source.isTorchModeSupported(
        QCamera.TorchMode.TorchOn), False)
    self.assertIs(source.isFlashModeSupported(
        QCamera.FlashMode.FlashOn), False)
    with self.assertRaises(DispatchException):
      source.setCamera(None)

  def test_camera_signals(self) -> None:
    """The QCamera tells of an error the platform side tells of."""
    _, camera, source = self._camera()
    heard = []
    source.errorOccurred.connect(lambda *told: heard.append(told))
    camera.errorOccurred.connect(lambda *told: heard.append(told))
    source.errorChanged.connect(lambda: heard.append('changed'))
    source.errorOccurred.emit(QCamera.Error.CameraError, 'derp')
    self.assertEqual(heard, 2 * [(QCamera.Error.CameraError, 'derp')])
    source.errorChanged.emit()
    self.assertEqual(heard[2:], ['changed'])

  def test_color_of_light(self) -> None:
    """Asked of the class, in Kelvin."""
    Mode = QCamera.WhiteBalanceMode
    ask = QPlatformCamera.colorTemperatureForWhiteBalance
    self.assertEqual(
        [ask(Mode.WhiteBalanceAuto), ask(Mode.WhiteBalanceSunlight),
         ask(Mode.WhiteBalanceTungsten)], [0, 5600, 3200])
    with self.assertRaises(DispatchException):
      ask(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE END  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_gone_with_its_object(self) -> None:
    """What is behind a thing goes with it: RuntimeError, never C++."""
    session, picture = QMediaCaptureSession(), QImageCapture()
    platform = session.platformSession()
    session.setImageCapture(picture)
    behind = platform.imageCapture()
    with self.assertRaises(RuntimeError):
      behind.deleteLater()
    self._remove(picture)
    with self.assertRaises(RuntimeError):
      behind.isReadyForCapture()
    self.assertIsNone(platform.imageCapture())
    self._remove(session)
    with self.assertRaises(RuntimeError):
      platform.camera()
    with self.assertRaises(RuntimeError):
      platform.activeVideoSources()

  def test_capture_gone_while_it_runs(self) -> None:
    """The QScreenCapture removed in the middle of its pictures."""
    session, capture, source = self._screen()
    self.doCleanups()
    seen = []
    source.newVideoFrame.connect(lambda frame: seen.append(frame.width()))
    capture.start()
    self._waitFor(lambda: len(seen) > 1)
    self._remove(capture)
    with self.assertRaises(RuntimeError):
      source.isActive()
    self.assertIsNone(session.platformSession().screenCapture())
    self.assertEqual(session.platformSession().activeVideoSources(), [])

  def test_program_ends_while_a_capture_runs(self) -> None:
    """It is stopped as Python ends. It went on drawing while the program was
    taken down, and the program ended with a crash."""
    self._screen()
    platform = 'session.platformSession().screenCapture()'
    for start in ('capture.start()', platform + '.setActive(True)'):
      code = '\n'.join((
          'from cutienator.QtCore import QEventLoop, QTimer',
          'from cutienator.QtGui import QGuiApplication',
          'from cutienator.QtMultimedia import QMediaCaptureSession',
          'from cutienator.QtMultimedia import QScreenCapture',
          'app = QGuiApplication([])',
          'session, capture = QMediaCaptureSession(), QScreenCapture()',
          'session.setScreenCapture(capture)',
          start,
          'loop = QEventLoop()',
          'QTimer.singleShot(60, loop.quit)',
          'loop.exec()',
          'print(capture.isActive())',
      ))
      ended = subprocess.run(
          [sys.executable, '-B', '-c', code], stdout=subprocess.PIPE,
          stderr=subprocess.PIPE, timeout=60,
          env=dict(os.environ, PYTHONPATH=os.pathsep.join(sys.path)))
      self.assertEqual((ended.returncode, ended.stdout.split()),
                       (0, [b'True']), ended.stderr.decode())

  def test_one_line(self) -> None:
    """A session nothing holds is gone with the line it was made in."""
    platform = QMediaCaptureSession().platformSession()
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    with self.assertRaises(RuntimeError):
      platform.camera()
