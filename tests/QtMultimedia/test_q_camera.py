"""
TestQCamera asks each function of QCamera what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QCamera, QCameraDevice, QCameraFormat

from tests.charon_test import CharonTest


class TestQCamera(CharonTest):
  """The functions of QCamera."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCamera()
    self.other = QCamera()

  def test_camera_device(self) -> None:
    """What 'cameraDevice' answers."""
    one, other = self.one, self.other
    #  QCameraDevice QCamera::cameraDevice() const
    given = one.cameraDevice()
    self.assertIs(type(given), QCameraDevice)
    given = other.cameraDevice()
    self.assertIs(type(given), QCameraDevice)

  def test_camera_format(self) -> None:
    """What 'cameraFormat' answers."""
    one, other = self.one, self.other
    #  QCameraFormat QCamera::cameraFormat() const
    given = one.cameraFormat()
    self.assertIs(type(given), QCameraFormat)
    given = other.cameraFormat()
    self.assertIs(type(given), QCameraFormat)

  def test_focus_mode(self) -> None:
    """What 'focusMode' answers."""
    one, other = self.one, self.other
    #  FocusMode QCamera::focusMode() const
    self.assertAnswer(one.focusMode(), QCamera.FocusMode.FocusModeAuto)
    self.assertAnswer(other.focusMode(), QCamera.FocusMode.FocusModeAuto)

  def test_custom_focus_point(self) -> None:
    """What 'customFocusPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QCamera::customFocusPoint() const
    self.assertAnswer(one.customFocusPoint(), QPointF(-1.0, -1.0))
    self.assertAnswer(other.customFocusPoint(), QPointF(-1.0, -1.0))

  def test_focus_distance(self) -> None:
    """What 'focusDistance' answers."""
    one, other = self.one, self.other
    #  float QCamera::focusDistance() const
    self.assertAnswer(one.focusDistance(), 1.0)
    self.assertAnswer(other.focusDistance(), 1.0)

  def test_zoom_factor(self) -> None:
    """What 'zoomFactor' answers."""
    one, other = self.one, self.other
    #  float QCamera::zoomFactor() const
    self.assertAnswer(one.zoomFactor(), 1.0)
    self.assertAnswer(other.zoomFactor(), 1.0)

  def test_flash_mode(self) -> None:
    """What 'flashMode' answers."""
    one, other = self.one, self.other
    #  FlashMode QCamera::flashMode() const
    self.assertAnswer(one.flashMode(), QCamera.FlashMode.FlashOff)
    self.assertAnswer(other.flashMode(), QCamera.FlashMode.FlashOff)

  def test_torch_mode(self) -> None:
    """What 'torchMode' answers."""
    one, other = self.one, self.other
    #  TorchMode QCamera::torchMode() const
    self.assertAnswer(one.torchMode(), QCamera.TorchMode.TorchOff)
    self.assertAnswer(other.torchMode(), QCamera.TorchMode.TorchOff)

  def test_exposure_mode(self) -> None:
    """What 'exposureMode' answers."""
    one, other = self.one, self.other
    #  ExposureMode QCamera::exposureMode() const
    self.assertAnswer(one.exposureMode(), QCamera.ExposureMode.ExposureAuto)
    self.assertAnswer(
        other.exposureMode(), QCamera.ExposureMode.ExposureAuto)

  def test_exposure_compensation(self) -> None:
    """What 'exposureCompensation' answers."""
    one, other = self.one, self.other
    #  float QCamera::exposureCompensation() const
    self.assertAnswer(one.exposureCompensation(), 0.0)
    self.assertAnswer(other.exposureCompensation(), 0.0)

  def test_manual_iso_sensitivity(self) -> None:
    """What 'manualIsoSensitivity' answers."""
    one, other = self.one, self.other
    #  int QCamera::manualIsoSensitivity() const
    self.assertAnswer(one.manualIsoSensitivity(), -1)
    self.assertAnswer(other.manualIsoSensitivity(), -1)

  def test_manual_exposure_time(self) -> None:
    """What 'manualExposureTime' answers."""
    one, other = self.one, self.other
    #  float QCamera::manualExposureTime() const
    self.assertAnswer(one.manualExposureTime(), -1.0)
    self.assertAnswer(other.manualExposureTime(), -1.0)

  def test_white_balance_mode(self) -> None:
    """What 'whiteBalanceMode' answers."""
    one, other = self.one, self.other
    #  WhiteBalanceMode QCamera::whiteBalanceMode() const
    self.assertAnswer(
        one.whiteBalanceMode(), QCamera.WhiteBalanceMode.WhiteBalanceAuto)
    self.assertAnswer(
        other.whiteBalanceMode(), QCamera.WhiteBalanceMode.WhiteBalanceAuto)

  def test_color_temperature(self) -> None:
    """What 'colorTemperature' answers."""
    one, other = self.one, self.other
    #  int QCamera::colorTemperature() const
    self.assertAnswer(one.colorTemperature(), 0)
    self.assertAnswer(other.colorTemperature(), 0)

  def test_set_camera_format(self) -> None:
    """What 'setCameraFormat' answers."""
    one, other = self.one, self.other
    #  void QCamera::setCameraFormat(const QCameraFormat &format)
    one.setCameraFormat(QCameraFormat())
    other.setCameraFormat(QCameraFormat())

  def test_set_focus_mode(self) -> None:
    """What 'setFocusMode' answers."""
    one, other = self.one, self.other
    #  void QCamera::setFocusMode(FocusMode mode)
    one.setFocusMode(QCamera.FocusMode.FocusModeAutoNear)
    other.setFocusMode(QCamera.FocusMode.FocusModeManual)

  def test_set_custom_focus_point(self) -> None:
    """What 'setCustomFocusPoint' answers."""
    one, other = self.one, self.other
    #  void QCamera::setCustomFocusPoint(const QPointF &point)
    one.setCustomFocusPoint(QPointF(1.5, -2.0))
    other.setCustomFocusPoint(QPointF(-0.75, 3.25))

  def test_set_zoom_factor(self) -> None:
    """What 'setZoomFactor' answers."""
    one, other = self.one, self.other
    #  void QCamera::setZoomFactor(float factor)
    one.setZoomFactor(1.5)
    other.setZoomFactor(0.25)

  def test_set_flash_mode(self) -> None:
    """What 'setFlashMode' answers."""
    one, other = self.one, self.other
    #  void QCamera::setFlashMode(FlashMode mode)
    one.setFlashMode(QCamera.FlashMode.FlashOn)
    other.setFlashMode(QCamera.FlashMode.FlashAuto)

  def test_set_torch_mode(self) -> None:
    """What 'setTorchMode' answers."""
    one, other = self.one, self.other
    #  void QCamera::setTorchMode(TorchMode mode)
    one.setTorchMode(QCamera.TorchMode.TorchOn)
    other.setTorchMode(QCamera.TorchMode.TorchAuto)

  def test_set_exposure_mode(self) -> None:
    """What 'setExposureMode' answers."""
    one, other = self.one, self.other
    #  void QCamera::setExposureMode(ExposureMode mode)
    one.setExposureMode(QCamera.ExposureMode.ExposureManual)
    other.setExposureMode(QCamera.ExposureMode.ExposureBarcode)

  def test_set_exposure_compensation(self) -> None:
    """What 'setExposureCompensation' answers."""
    one, other = self.one, self.other
    #  void QCamera::setExposureCompensation(float ev)
    one.setExposureCompensation(1.5)
    other.setExposureCompensation(0.25)

  def test_set_manual_iso_sensitivity(self) -> None:
    """What 'setManualIsoSensitivity' answers."""
    one, other = self.one, self.other
    #  void QCamera::setManualIsoSensitivity(int iso)
    one.setManualIsoSensitivity(2)
    other.setManualIsoSensitivity(3)

  def test_set_manual_exposure_time(self) -> None:
    """What 'setManualExposureTime' answers."""
    one, other = self.one, self.other
    #  void QCamera::setManualExposureTime(float seconds)
    one.setManualExposureTime(1.5)
    other.setManualExposureTime(0.25)

  def test_set_white_balance_mode(self) -> None:
    """What 'setWhiteBalanceMode' answers."""
    one, other = self.one, self.other
    #  void QCamera::setWhiteBalanceMode(WhiteBalanceMode mode)
    one.setWhiteBalanceMode(QCamera.WhiteBalanceMode.WhiteBalanceManual)
    other.setWhiteBalanceMode(QCamera.WhiteBalanceMode.WhiteBalanceSunset)

  def test_set_color_temperature(self) -> None:
    """What 'setColorTemperature' answers."""
    one, other = self.one, self.other
    #  void QCamera::setColorTemperature(int colorTemperature)
    one.setColorTemperature(2)
    other.setColorTemperature(3)

  def test_made(self) -> None:
    """What a new QCamera answers."""
    #  QCamera::QCamera(QObject *parent)
    parent = QObject()
    made = QCamera(parent)
    parent2 = QObject()
    made = QCamera(parent2)
    made = QCamera()
    #  QCamera::QCamera(QCameraDevice::Position position, QObject *parent)
    parent3 = QObject()
    made = QCamera(QCameraDevice.Position.BackFace, parent3)
    parent4 = QObject()
    made = QCamera(QCameraDevice.Position.FrontFace, parent4)
    made = QCamera(QCameraDevice.Position.BackFace)

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::activeChanged(bool a0)
    self.assertEmits(one.activeChanged, (True,), (True,))
    self.assertEmits(other.activeChanged, (False,), (False,))

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::errorChanged()
    self.assertEmits(one.errorChanged, (), ())
    self.assertEmits(other.errorChanged, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QCamera::errorOccurred(QCamera::Error error, const QString
    #      &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QCamera.Error.CameraError, 'Hello World'),
        (QCamera.Error.CameraError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QCamera.Error.CameraError, 'abcdefgh'),
        (QCamera.Error.CameraError, 'abcdefgh'))

  def test_camera_device_changed(self) -> None:
    """What 'cameraDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::cameraDeviceChanged()
    self.assertEmits(one.cameraDeviceChanged, (), ())
    self.assertEmits(other.cameraDeviceChanged, (), ())

  def test_camera_format_changed(self) -> None:
    """What 'cameraFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::cameraFormatChanged()
    self.assertEmits(one.cameraFormatChanged, (), ())
    self.assertEmits(other.cameraFormatChanged, (), ())

  def test_supported_features_changed(self) -> None:
    """What 'supportedFeaturesChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::supportedFeaturesChanged()
    self.assertEmits(one.supportedFeaturesChanged, (), ())
    self.assertEmits(other.supportedFeaturesChanged, (), ())

  def test_focus_mode_changed(self) -> None:
    """What 'focusModeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::focusModeChanged()
    self.assertEmits(one.focusModeChanged, (), ())
    self.assertEmits(other.focusModeChanged, (), ())

  def test_zoom_factor_changed(self) -> None:
    """What 'zoomFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::zoomFactorChanged(float a0)
    self.assertEmits(one.zoomFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomFactorChanged, (0.25,), (0.25,))

  def test_minimum_zoom_factor_changed(self) -> None:
    """What 'minimumZoomFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::minimumZoomFactorChanged(float a0)
    self.assertEmits(one.minimumZoomFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.minimumZoomFactorChanged, (0.25,), (0.25,))

  def test_maximum_zoom_factor_changed(self) -> None:
    """What 'maximumZoomFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::maximumZoomFactorChanged(float a0)
    self.assertEmits(one.maximumZoomFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.maximumZoomFactorChanged, (0.25,), (0.25,))

  def test_focus_distance_changed(self) -> None:
    """What 'focusDistanceChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::focusDistanceChanged(float a0)
    self.assertEmits(one.focusDistanceChanged, (1.5,), (1.5,))
    self.assertEmits(other.focusDistanceChanged, (0.25,), (0.25,))

  def test_focus_point_changed(self) -> None:
    """What 'focusPointChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::focusPointChanged()
    self.assertEmits(one.focusPointChanged, (), ())
    self.assertEmits(other.focusPointChanged, (), ())

  def test_custom_focus_point_changed(self) -> None:
    """What 'customFocusPointChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::customFocusPointChanged()
    self.assertEmits(one.customFocusPointChanged, (), ())
    self.assertEmits(other.customFocusPointChanged, (), ())

  def test_flash_ready(self) -> None:
    """What 'flashReady' answers."""
    one, other = self.one, self.other
    #  void QCamera::flashReady(bool a0)
    self.assertEmits(one.flashReady, (True,), (True,))
    self.assertEmits(other.flashReady, (False,), (False,))

  def test_flash_mode_changed(self) -> None:
    """What 'flashModeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::flashModeChanged()
    self.assertEmits(one.flashModeChanged, (), ())
    self.assertEmits(other.flashModeChanged, (), ())

  def test_torch_mode_changed(self) -> None:
    """What 'torchModeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::torchModeChanged()
    self.assertEmits(one.torchModeChanged, (), ())
    self.assertEmits(other.torchModeChanged, (), ())

  def test_exposure_time_changed(self) -> None:
    """What 'exposureTimeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::exposureTimeChanged(float speed)
    self.assertEmits(one.exposureTimeChanged, (1.5,), (1.5,))
    self.assertEmits(other.exposureTimeChanged, (0.25,), (0.25,))

  def test_manual_exposure_time_changed(self) -> None:
    """What 'manualExposureTimeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::manualExposureTimeChanged(float speed)
    self.assertEmits(one.manualExposureTimeChanged, (1.5,), (1.5,))
    self.assertEmits(other.manualExposureTimeChanged, (0.25,), (0.25,))

  def test_iso_sensitivity_changed(self) -> None:
    """What 'isoSensitivityChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::isoSensitivityChanged(int a0)
    self.assertEmits(one.isoSensitivityChanged, (2,), (2,))
    self.assertEmits(other.isoSensitivityChanged, (3,), (3,))

  def test_manual_iso_sensitivity_changed(self) -> None:
    """What 'manualIsoSensitivityChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::manualIsoSensitivityChanged(int a0)
    self.assertEmits(one.manualIsoSensitivityChanged, (2,), (2,))
    self.assertEmits(other.manualIsoSensitivityChanged, (3,), (3,))

  def test_exposure_compensation_changed(self) -> None:
    """What 'exposureCompensationChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::exposureCompensationChanged(float a0)
    self.assertEmits(one.exposureCompensationChanged, (1.5,), (1.5,))
    self.assertEmits(other.exposureCompensationChanged, (0.25,), (0.25,))

  def test_exposure_mode_changed(self) -> None:
    """What 'exposureModeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::exposureModeChanged()
    self.assertEmits(one.exposureModeChanged, (), ())
    self.assertEmits(other.exposureModeChanged, (), ())

  def test_white_balance_mode_changed(self) -> None:
    """What 'whiteBalanceModeChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::whiteBalanceModeChanged() const
    self.assertEmits(one.whiteBalanceModeChanged, (), ())
    self.assertEmits(other.whiteBalanceModeChanged, (), ())

  def test_color_temperature_changed(self) -> None:
    """What 'colorTemperatureChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::colorTemperatureChanged() const
    self.assertEmits(one.colorTemperatureChanged, (), ())
    self.assertEmits(other.colorTemperatureChanged, (), ())

  def test_brightness_changed(self) -> None:
    """What 'brightnessChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::brightnessChanged()
    self.assertEmits(one.brightnessChanged, (), ())
    self.assertEmits(other.brightnessChanged, (), ())

  def test_contrast_changed(self) -> None:
    """What 'contrastChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::contrastChanged()
    self.assertEmits(one.contrastChanged, (), ())
    self.assertEmits(other.contrastChanged, (), ())

  def test_saturation_changed(self) -> None:
    """What 'saturationChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::saturationChanged()
    self.assertEmits(one.saturationChanged, (), ())
    self.assertEmits(other.saturationChanged, (), ())

  def test_hue_changed(self) -> None:
    """What 'hueChanged' answers."""
    one, other = self.one, self.other
    #  void QCamera::hueChanged()
    self.assertEmits(one.hueChanged, (), ())
    self.assertEmits(other.hueChanged, (), ())
