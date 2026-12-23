"""
QPlatformCamera binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformCamera in
#  'QtMultimedia/private/qplatformcamera_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QCamera, QPlatformVideoSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF
  from . import QCameraDevice, QCameraFormat
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QCameraDevice = WAIT['QCameraDevice']
  QCameraFormat = WAIT['QCameraFormat']
  QPointF = WAIT['QPointF']


class QPlatformCamera(QPlatformVideoSource):
  """
  The cute side of Qt's QPlatformCamera: what Qt has behind a QCamera, made
  by the plugin of Qt that records on the system.
  'QPlatformMediaCaptureSession.camera()' gives it, once the QCamera is in a
  QMediaCaptureSession. A QCamera has a function for nearly all of it, which
  a program uses in the first place. What only this has is every picture as
  it comes, 'newVideoFrame', and how the pictures are made, 'frameFormat':

    session.setCamera(camera)
    source = session.platformSession().camera()
    source.newVideoFrame.connect(self.look)
    camera.start()

  It is built on the cute 'QPlatformVideoSource', as Qt's QPlatformCamera is
  built on Qt's QPlatformVideoSource, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QPlatformMediaCaptureSession.camera()'.

  What exists
  -----------

  The functions by which QCamera asks and sets the camera, beside those of
  QPlatformVideoSource, the static function 'colorTemperatureForWhiteBalance'
  and the signal 'errorOccurred'.

  What is left out, and why
  -------------------------

  - 'supportedFeaturesChanged', 'minimumZoomFactorChanged',
    'maximumZoomFactorChanged', 'focusModeChanged',
    'customFocusPointChanged', 'focusDistanceChanged', 'zoomFactorChanged',
    'flashReadyChanged', 'flashModeChanged', 'torchModeChanged',
    'exposureModeChanged', 'exposureCompensationChanged',
    'exposureCompensationRangeChanged', 'isoSensitivityChanged',
    'minIsoChanged', 'maxIsoChanged', 'exposureTimeChanged',
    'minExposureTimeChanged', 'maxExposureTimeChanged',
    'whiteBalanceModeChanged', 'colorTemperatureChanged' and 'updateError':
    no signals. The plugin calls them to say what the camera did, and the
    signals of the QCamera tell a program. Called by a program, the QCamera
    would say what the camera never did.
  - 'rawGstElement': gives an object of GStreamer, another library, and only
    with the plugin for it.

  What to expect
  --------------

  - With Qt's plugin for GStreamer no 'newVideoFrame' is sent: the pictures
    go from GStreamer to the QVideoSink.
  - Qt removes it together with its QCamera. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++. A program does not remove it: 'deleteLater' raises
    'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCamera.WhiteBalanceMode)
  def colorTemperatureForWhiteBalance(
      mode: QCamera.WhiteBalanceMode,
  ) -> int:
    """
    Calls Qt's 'static int
    QPlatformCamera::colorTemperatureForWhiteBalance(
    QCamera::WhiteBalanceMode mode)': the color of the light a mode stands
    for, in Kelvin, as 5600 for sunlight. 0 for 'WhiteBalanceAuto'.

    Parameters
    ----------

    mode : QCamera.WhiteBalanceMode
      Passed on as its number.
    """
    #  static int QPlatformCamera::colorTemperatureForWhiteBalance(
    #      QCamera::WhiteBalanceMode mode)
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_cute_platform_camera_color_temperature_for_white_balance',
        mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformCamera'
  #  The signals Qt declares in QPlatformCamera, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('errorOccurred',)

  #  A program may use a QPlatformCamera and may not make one: a QCamera
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QCamera'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def cameraFormat(self) -> QCameraFormat:
    """
    Calls Qt's 'QCameraFormat QPlatformCamera::cameraFormat() const': the
    size, the format and the rate the camera is asked for.

    Returns
    -------

    QCameraFormat
      A new cute object around the copy Qt gave back. Python owns it. Null
      where there is no camera.
    """
    #  QCameraFormat QPlatformCamera::cameraFormat() const
    address = self.uglySide.call('ritual_cute_platform_camera_camera_format')
    from . import QCameraFormat
    return QCameraFormat._cuteOwning(address)

  def supportedFeatures(self) -> QCamera.Features:
    """
    Calls Qt's 'QCamera::Features QPlatformCamera::supportedFeatures()
    const', as 'QCamera.supportedFeatures' gives it.
    """
    #  QCamera::Features QPlatformCamera::supportedFeatures() const
    return QCamera.Features(self.uglySide.call(
        'ritual_cute_platform_camera_supported_features'))

  def error(self) -> QCamera.Error:
    """
    Calls Qt's 'QCamera::Error QPlatformCamera::error() const', as
    'QCamera.error' gives it.
    """
    #  QCamera::Error QPlatformCamera::error() const
    return QCamera.Error(self.uglySide.call(
        'ritual_cute_platform_camera_error'))

  def focusMode(self) -> QCamera.FocusMode:
    """
    Calls Qt's 'QCamera::FocusMode QPlatformCamera::focusMode() const', as
    'QCamera.focusMode' gives it.
    """
    #  QCamera::FocusMode QPlatformCamera::focusMode() const
    return QCamera.FocusMode(self.uglySide.call(
        'ritual_cute_platform_camera_focus_mode'))

  @overload(QCamera.FocusMode)
  def isFocusModeSupported(self, mode: QCamera.FocusMode) -> bool:
    """
    Calls Qt's 'bool QPlatformCamera::isFocusModeSupported(QCamera::FocusMode
    mode) const': whether the camera can do it.

    Parameters
    ----------

    mode : QCamera.FocusMode
      Passed on as its number.
    """
    #  bool QPlatformCamera::isFocusModeSupported(QCamera::FocusMode mode)
    #      const
    return self.uglySide.call(
        'ritual_cute_platform_camera_is_focus_mode_supported',
        mode.value,
    )

  def focusPoint(self) -> QPointF:
    """
    Calls Qt's 'QPointF QPlatformCamera::focusPoint() const', as
    'QCamera.focusPoint' gives it.
    """
    #  QPointF QPlatformCamera::focusPoint() const
    address = self.uglySide.call('ritual_cute_platform_camera_focus_point')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def customFocusPoint(self) -> QPointF:
    """
    Calls Qt's 'QPointF QPlatformCamera::customFocusPoint() const', as
    'QCamera.customFocusPoint' gives it.
    """
    #  QPointF QPlatformCamera::customFocusPoint() const
    address = self.uglySide.call(
        'ritual_cute_platform_camera_custom_focus_point')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def focusDistance(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::focusDistance() const', as
    'QCamera.focusDistance' gives it.
    """
    #  float QPlatformCamera::focusDistance() const
    return self.uglySide.call('ritual_cute_platform_camera_focus_distance')

  def minZoomFactor(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::minZoomFactor() const', as
    'QCamera.minimumZoomFactor' gives it.
    """
    #  float QPlatformCamera::minZoomFactor() const
    return self.uglySide.call('ritual_cute_platform_camera_min_zoom_factor')

  def maxZoomFactor(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::maxZoomFactor() const', as
    'QCamera.maximumZoomFactor' gives it.
    """
    #  float QPlatformCamera::maxZoomFactor() const
    return self.uglySide.call('ritual_cute_platform_camera_max_zoom_factor')

  def zoomFactor(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::zoomFactor() const', as
    'QCamera.zoomFactor' gives it.
    """
    #  float QPlatformCamera::zoomFactor() const
    return self.uglySide.call('ritual_cute_platform_camera_zoom_factor')

  def flashMode(self) -> QCamera.FlashMode:
    """
    Calls Qt's 'QCamera::FlashMode QPlatformCamera::flashMode() const', as
    'QCamera.flashMode' gives it.
    """
    #  QCamera::FlashMode QPlatformCamera::flashMode() const
    return QCamera.FlashMode(self.uglySide.call(
        'ritual_cute_platform_camera_flash_mode'))

  @overload(QCamera.FlashMode)
  def isFlashModeSupported(self, mode: QCamera.FlashMode) -> bool:
    """
    Calls Qt's 'bool QPlatformCamera::isFlashModeSupported(QCamera::FlashMode
    mode) const': whether the camera can do it.

    Parameters
    ----------

    mode : QCamera.FlashMode
      Passed on as its number.
    """
    #  bool QPlatformCamera::isFlashModeSupported(QCamera::FlashMode mode)
    #      const
    return self.uglySide.call(
        'ritual_cute_platform_camera_is_flash_mode_supported',
        mode.value,
    )

  def isFlashReady(self) -> bool:
    """
    Calls Qt's 'bool QPlatformCamera::isFlashReady() const', as
    'QCamera.isFlashReady' gives it.
    """
    #  bool QPlatformCamera::isFlashReady() const
    return self.uglySide.call('ritual_cute_platform_camera_is_flash_ready')

  def torchMode(self) -> QCamera.TorchMode:
    """
    Calls Qt's 'QCamera::TorchMode QPlatformCamera::torchMode() const', as
    'QCamera.torchMode' gives it.
    """
    #  QCamera::TorchMode QPlatformCamera::torchMode() const
    return QCamera.TorchMode(self.uglySide.call(
        'ritual_cute_platform_camera_torch_mode'))

  @overload(QCamera.TorchMode)
  def isTorchModeSupported(self, mode: QCamera.TorchMode) -> bool:
    """
    Calls Qt's 'bool QPlatformCamera::isTorchModeSupported(QCamera::TorchMode
    mode) const': whether the camera can do it.

    Parameters
    ----------

    mode : QCamera.TorchMode
      Passed on as its number.
    """
    #  bool QPlatformCamera::isTorchModeSupported(QCamera::TorchMode mode)
    #      const
    return self.uglySide.call(
        'ritual_cute_platform_camera_is_torch_mode_supported',
        mode.value,
    )

  def exposureMode(self) -> QCamera.ExposureMode:
    """
    Calls Qt's 'QCamera::ExposureMode QPlatformCamera::exposureMode() const',
    as 'QCamera.exposureMode' gives it.
    """
    #  QCamera::ExposureMode QPlatformCamera::exposureMode() const
    return QCamera.ExposureMode(self.uglySide.call(
        'ritual_cute_platform_camera_exposure_mode'))

  @overload(QCamera.ExposureMode)
  def isExposureModeSupported(self, mode: QCamera.ExposureMode) -> bool:
    """
    Calls Qt's 'bool
    QPlatformCamera::isExposureModeSupported(QCamera::ExposureMode mode)
    const': whether the camera can do it.

    Parameters
    ----------

    mode : QCamera.ExposureMode
      Passed on as its number.
    """
    #  bool QPlatformCamera::isExposureModeSupported(QCamera::ExposureMode
    #      mode) const
    return self.uglySide.call(
        'ritual_cute_platform_camera_is_exposure_mode_supported',
        mode.value,
    )

  def exposureCompensation(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::exposureCompensation() const', as
    'QCamera.exposureCompensation' gives it.
    """
    #  float QPlatformCamera::exposureCompensation() const
    return self.uglySide.call(
        'ritual_cute_platform_camera_exposure_compensation')

  def isoSensitivity(self) -> int:
    """
    Calls Qt's 'int QPlatformCamera::isoSensitivity() const', as
    'QCamera.isoSensitivity' gives it.
    """
    #  int QPlatformCamera::isoSensitivity() const
    return self.uglySide.call('ritual_cute_platform_camera_iso_sensitivity')

  def manualIsoSensitivity(self) -> int:
    """
    Calls Qt's 'int QPlatformCamera::manualIsoSensitivity() const', as
    'QCamera.manualIsoSensitivity' gives it.
    """
    #  int QPlatformCamera::manualIsoSensitivity() const
    return self.uglySide.call(
        'ritual_cute_platform_camera_manual_iso_sensitivity')

  def minIso(self) -> int:
    """
    Calls Qt's 'int QPlatformCamera::minIso() const', as
    'QCamera.minimumIsoSensitivity' gives it.
    """
    #  int QPlatformCamera::minIso() const
    return self.uglySide.call('ritual_cute_platform_camera_min_iso')

  def maxIso(self) -> int:
    """
    Calls Qt's 'int QPlatformCamera::maxIso() const', as
    'QCamera.maximumIsoSensitivity' gives it.
    """
    #  int QPlatformCamera::maxIso() const
    return self.uglySide.call('ritual_cute_platform_camera_max_iso')

  def exposureTime(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::exposureTime() const': how long one
    picture is exposed, in seconds, as 'QCamera.exposureTime' gives it.

    Returns
    -------

    float
      -1 where that is not known. So it is where 'error' tells of one, as
      with no camera on the machine: on Linux Qt reads the device without a
      look whether it is open, and that ended the program.
    """
    #  float QPlatformCamera::exposureTime() const
    if QPlatformCamera.error(self) is not QCamera.Error.NoError:
      return -1.0
    return self.uglySide.call('ritual_cute_platform_camera_exposure_time')

  def manualExposureTime(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::manualExposureTime() const', as
    'QCamera.manualExposureTime' gives it.
    """
    #  float QPlatformCamera::manualExposureTime() const
    return self.uglySide.call(
        'ritual_cute_platform_camera_manual_exposure_time')

  def minExposureTime(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::minExposureTime() const', as
    'QCamera.minimumExposureTime' gives it.
    """
    #  float QPlatformCamera::minExposureTime() const
    return self.uglySide.call(
        'ritual_cute_platform_camera_min_exposure_time')

  def maxExposureTime(self) -> float:
    """
    Calls Qt's 'float QPlatformCamera::maxExposureTime() const', as
    'QCamera.maximumExposureTime' gives it.
    """
    #  float QPlatformCamera::maxExposureTime() const
    return self.uglySide.call(
        'ritual_cute_platform_camera_max_exposure_time')

  def whiteBalanceMode(self) -> QCamera.WhiteBalanceMode:
    """
    Calls Qt's 'QCamera::WhiteBalanceMode QPlatformCamera::whiteBalanceMode()
    const', as 'QCamera.whiteBalanceMode' gives it.
    """
    #  QCamera::WhiteBalanceMode QPlatformCamera::whiteBalanceMode() const
    return QCamera.WhiteBalanceMode(self.uglySide.call(
        'ritual_cute_platform_camera_white_balance_mode'))

  @overload(QCamera.WhiteBalanceMode)
  def isWhiteBalanceModeSupported(
      self,
      mode: QCamera.WhiteBalanceMode,
  ) -> bool:
    """
    Calls Qt's 'bool
    QPlatformCamera::isWhiteBalanceModeSupported(QCamera::WhiteBalanceMode
    mode) const': whether the camera can do it.

    Parameters
    ----------

    mode : QCamera.WhiteBalanceMode
      Passed on as its number.
    """
    #  bool QPlatformCamera::isWhiteBalanceModeSupported(
    #      QCamera::WhiteBalanceMode mode) const
    return self.uglySide.call(
        'ritual_cute_platform_camera_is_white_balance_mode_supported',
        mode.value,
    )

  def colorTemperature(self) -> int:
    """
    Calls Qt's 'int QPlatformCamera::colorTemperature() const', as
    'QCamera.colorTemperature' gives it.
    """
    #  int QPlatformCamera::colorTemperature() const
    return self.uglySide.call(
        'ritual_cute_platform_camera_color_temperature')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCameraDevice)
  def setCamera(self, camera: QCameraDevice) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setCamera(const QCameraDevice
    &camera)': has it use another camera of the machine.
    'QCamera.setCameraDevice' is what a program calls: it calls this as well.
    Set here alone, 'QCamera.cameraDevice' goes on giving the one it had.

    Parameters
    ----------

    camera : QCameraDevice
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformCamera::setCamera(const QCameraDevice &camera)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_camera',
        self._valueOf(camera),
    )

  @overload(QCamera.FocusMode)
  def setFocusMode(self, mode: QCamera.FocusMode) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setFocusMode(QCamera::FocusMode mode)',
    as 'QCamera.setFocusMode' does. A mode the camera cannot do is ignored.

    Parameters
    ----------

    mode : QCamera.FocusMode
      Passed on as its number.
    """
    #  void QPlatformCamera::setFocusMode(QCamera::FocusMode mode)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_focus_mode',
        mode.value,
    )

  @overload(QPointF)
  def setCustomFocusPoint(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setCustomFocusPoint(const QPointF
    &point)', as 'QCamera.setCustomFocusPoint' does.

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own. From 0 to 1 each way.
    """
    #  void QPlatformCamera::setCustomFocusPoint(const QPointF &point)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_custom_focus_point',
        self._valueOf(point),
    )

  @overload(float)
  def setFocusDistance(self, distance: float) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setFocusDistance(float distance)', as
    'QCamera.setFocusDistance' does. Ignored where 'error' tells of one, as
    with no camera on the machine: on Linux Qt writes to the device without a
    look whether it is open, and that ended the program.

    Parameters
    ----------

    distance : float
      Passed on as it is: 0 for near, 1 for far.
    """
    #  void QPlatformCamera::setFocusDistance(float distance)
    if QPlatformCamera.error(self) is not QCamera.Error.NoError:
      return
    self.uglySide.call(
        'ritual_cute_platform_camera_set_focus_distance',
        distance,
    )

  @overload(QCamera.FlashMode)
  def setFlashMode(self, mode: QCamera.FlashMode) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setFlashMode(QCamera::FlashMode mode)',
    as 'QCamera.setFlashMode' does.

    Parameters
    ----------

    mode : QCamera.FlashMode
      Passed on as its number.
    """
    #  void QPlatformCamera::setFlashMode(QCamera::FlashMode mode)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_flash_mode',
        mode.value,
    )

  @overload(QCamera.TorchMode)
  def setTorchMode(self, mode: QCamera.TorchMode) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setTorchMode(QCamera::TorchMode mode)',
    as 'QCamera.setTorchMode' does.

    Parameters
    ----------

    mode : QCamera.TorchMode
      Passed on as its number.
    """
    #  void QPlatformCamera::setTorchMode(QCamera::TorchMode mode)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_torch_mode',
        mode.value,
    )

  @overload(QCamera.ExposureMode)
  def setExposureMode(self, mode: QCamera.ExposureMode) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setExposureMode(QCamera::ExposureMode
    mode)', as 'QCamera.setExposureMode' does.

    Parameters
    ----------

    mode : QCamera.ExposureMode
      Passed on as its number.
    """
    #  void QPlatformCamera::setExposureMode(QCamera::ExposureMode mode)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_exposure_mode',
        mode.value,
    )

  @overload(float)
  def setExposureCompensation(self, compensation: float) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setExposureCompensation(float
    compensation)', as 'QCamera.setExposureCompensation' does.

    Parameters
    ----------

    compensation : float
      Passed on as it is.
    """
    #  void QPlatformCamera::setExposureCompensation(float compensation)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_exposure_compensation',
        compensation,
    )

  @overload(int)
  def setManualIsoSensitivity(self, iso: int) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setManualIsoSensitivity(int iso)', as
    'QCamera.setManualIsoSensitivity' does.

    Parameters
    ----------

    iso : int
      Passed on as it is. 0 or less leaves it to the camera.
    """
    #  void QPlatformCamera::setManualIsoSensitivity(int iso)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_manual_iso_sensitivity',
        iso,
    )

  @overload(float)
  def setManualExposureTime(self, seconds: float) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setManualExposureTime(float seconds)',
    as 'QCamera.setManualExposureTime' does.

    Parameters
    ----------

    seconds : float
      Passed on as it is.
    """
    #  void QPlatformCamera::setManualExposureTime(float seconds)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_manual_exposure_time',
        seconds,
    )

  @overload(QCamera.WhiteBalanceMode)
  def setWhiteBalanceMode(self, mode: QCamera.WhiteBalanceMode) -> None:
    """
    Calls Qt's 'void
    QPlatformCamera::setWhiteBalanceMode(QCamera::WhiteBalanceMode mode)', as
    'QCamera.setWhiteBalanceMode' does.

    Parameters
    ----------

    mode : QCamera.WhiteBalanceMode
      Passed on as its number.
    """
    #  void QPlatformCamera::setWhiteBalanceMode(QCamera::WhiteBalanceMode
    #      mode)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_white_balance_mode',
        mode.value,
    )

  @overload(int)
  def setColorTemperature(self, temperature: int) -> None:
    """
    Calls Qt's 'void QPlatformCamera::setColorTemperature(int temperature)',
    as 'QCamera.setColorTemperature' does.

    Parameters
    ----------

    temperature : int
      Passed on as it is, in Kelvin. 0 leaves it to the camera.
    """
    #  void QPlatformCamera::setColorTemperature(int temperature)
    self.uglySide.call(
        'ritual_cute_platform_camera_set_color_temperature',
        temperature,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCameraFormat)
  def setCameraFormat(self, format: QCameraFormat) -> bool:
    """
    Calls Qt's 'bool QPlatformCamera::setCameraFormat(const QCameraFormat
    &format)': the size, the format and the rate to ask the camera for, as
    'QCamera.setCameraFormat' does.

    Parameters
    ----------

    format : QCameraFormat
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    Returns
    -------

    bool
      False where the camera has no such format.
    """
    #  bool QPlatformCamera::setCameraFormat(const QCameraFormat &format)
    return self.uglySide.call(
        'ritual_cute_platform_camera_set_camera_format',
        self._valueOf(format),
    )

  @overload(float)
  @overload(float, float)
  def zoomTo(self, newZoomFactor: float, rate: float = -1.0) -> None:
    """
    Calls Qt's 'void QPlatformCamera::zoomTo(float newZoomFactor, float
    rate)', as 'QCamera.zoomTo' does.

    Parameters
    ----------

    newZoomFactor : float
      Passed on as it is.

    rate : float
      How fast, in powers of two each second. May be left out, as in Qt: it
      is then -1, at once.
    """
    #  void QPlatformCamera::zoomTo(float newZoomFactor, float rate)
    self.uglySide.call(
        'ritual_cute_platform_camera_zoom_to',
        newZoomFactor, rate,
    )

  @overload(QCamera.Error, str)
  def errorOccurred(self, error: QCamera.Error, errorString: str) -> None:
    """
    Calls Qt's 'void QPlatformCamera::errorOccurred(QCamera::Error error,
    const QString &errorString)': the signal sent as an error is told.

    Parameters
    ----------

    error : QCamera.Error
      Passed on as its number.

    errorString : str
      Passed on as it is.
    """
    #  void QPlatformCamera::errorOccurred(QCamera::Error error, const
    #      QString &errorString)
    self.uglySide.call(
        'ritual_cute_platform_camera_error_occurred',
        error.value, errorString,
    )
