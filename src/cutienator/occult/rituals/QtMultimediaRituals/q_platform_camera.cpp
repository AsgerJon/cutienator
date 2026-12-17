//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformCamera in
//  QtMultimedia/private/qplatformcamera_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformcamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qcamera.h>
#include <QtMultimedia/qcameradevice.h>

//  void QPlatformCamera::setCamera(const QCameraDevice &camera)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_camera(
    QPlatformCamera *self,
    const QCameraDevice *camera) {
  self->setCamera(*camera);
}

//  bool QPlatformCamera::setCameraFormat(const QCameraFormat &format)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_set_camera_format(
    QPlatformCamera *self,
    const QCameraFormat *format) {
  return self->setCameraFormat(*format);
}

//  QCameraFormat QPlatformCamera::cameraFormat() const
extern "C" Q_DECL_EXPORT
QCameraFormat *ritual_cute_platform_camera_camera_format(
    const QPlatformCamera *self) {
  return new QCameraFormat(self->cameraFormat());
}

//  bool QPlatformCamera::isFocusModeSupported(QCamera::FocusMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_is_focus_mode_supported(
    const QPlatformCamera *self,
    int mode) {
  return self->isFocusModeSupported(static_cast<QCamera::FocusMode>(mode));
}

//  void QPlatformCamera::setFocusMode(QCamera::FocusMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_focus_mode(
    QPlatformCamera *self,
    int mode) {
  self->setFocusMode(static_cast<QCamera::FocusMode>(mode));
}

//  void QPlatformCamera::setCustomFocusPoint(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_custom_focus_point(
    QPlatformCamera *self,
    const QPointF *point) {
  self->setCustomFocusPoint(*point);
}

//  void QPlatformCamera::setFocusDistance(float distance)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_focus_distance(
    QPlatformCamera *self,
    float distance) {
  self->setFocusDistance(distance);
}

//  void QPlatformCamera::zoomTo(float newZoomFactor, float rate)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_zoom_to(
    QPlatformCamera *self,
    float newZoomFactor,
    float rate) {
  self->zoomTo(newZoomFactor, rate);
}

//  void QPlatformCamera::setFlashMode(QCamera::FlashMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_flash_mode(
    QPlatformCamera *self,
    int mode) {
  self->setFlashMode(static_cast<QCamera::FlashMode>(mode));
}

//  bool QPlatformCamera::isFlashModeSupported(QCamera::FlashMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_is_flash_mode_supported(
    const QPlatformCamera *self,
    int mode) {
  return self->isFlashModeSupported(static_cast<QCamera::FlashMode>(mode));
}

//  bool QPlatformCamera::isFlashReady() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_is_flash_ready(
    const QPlatformCamera *self) {
  return self->isFlashReady();
}

//  void QPlatformCamera::setTorchMode(QCamera::TorchMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_torch_mode(
    QPlatformCamera *self,
    int mode) {
  self->setTorchMode(static_cast<QCamera::TorchMode>(mode));
}

//  bool QPlatformCamera::isTorchModeSupported(QCamera::TorchMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_is_torch_mode_supported(
    const QPlatformCamera *self,
    int mode) {
  return self->isTorchModeSupported(static_cast<QCamera::TorchMode>(mode));
}

//  void QPlatformCamera::setExposureMode(QCamera::ExposureMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_exposure_mode(
    QPlatformCamera *self,
    int mode) {
  self->setExposureMode(static_cast<QCamera::ExposureMode>(mode));
}

//  bool QPlatformCamera::isExposureModeSupported(QCamera::ExposureMode mode)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_is_exposure_mode_supported(
    const QPlatformCamera *self,
    int mode) {
  return self->isExposureModeSupported(
      static_cast<QCamera::ExposureMode>(mode));
}

//  void QPlatformCamera::setExposureCompensation(float compensation)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_exposure_compensation(
    QPlatformCamera *self,
    float compensation) {
  self->setExposureCompensation(compensation);
}

//  int QPlatformCamera::isoSensitivity() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_iso_sensitivity(
    const QPlatformCamera *self) {
  return self->isoSensitivity();
}

//  void QPlatformCamera::setManualIsoSensitivity(int iso)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_manual_iso_sensitivity(
    QPlatformCamera *self,
    int iso) {
  self->setManualIsoSensitivity(iso);
}

//  void QPlatformCamera::setManualExposureTime(float seconds)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_manual_exposure_time(
    QPlatformCamera *self,
    float seconds) {
  self->setManualExposureTime(seconds);
}

//  float QPlatformCamera::exposureTime() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_exposure_time(
    const QPlatformCamera *self) {
  return self->exposureTime();
}

//  bool QPlatformCamera::isWhiteBalanceModeSupported(
//      QCamera::WhiteBalanceMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_camera_is_white_balance_mode_supported(
    const QPlatformCamera *self,
    int mode) {
  return self->isWhiteBalanceModeSupported(
      static_cast<QCamera::WhiteBalanceMode>(mode));
}

//  void QPlatformCamera::setWhiteBalanceMode(QCamera::WhiteBalanceMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_white_balance_mode(
    QPlatformCamera *self,
    int mode) {
  self->setWhiteBalanceMode(static_cast<QCamera::WhiteBalanceMode>(mode));
}

//  void QPlatformCamera::setColorTemperature(int temperature)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_set_color_temperature(
    QPlatformCamera *self,
    int temperature) {
  self->setColorTemperature(temperature);
}

//  QCamera::Features QPlatformCamera::supportedFeatures() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_supported_features(
    const QPlatformCamera *self) {
  return static_cast<int>(self->supportedFeatures());
}

//  QCamera::FocusMode QPlatformCamera::focusMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_focus_mode(const QPlatformCamera *self) {
  return static_cast<int>(self->focusMode());
}

//  QPointF QPlatformCamera::focusPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_platform_camera_focus_point(
    const QPlatformCamera *self) {
  return new QPointF(self->focusPoint());
}

//  float QPlatformCamera::minZoomFactor() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_min_zoom_factor(
    const QPlatformCamera *self) {
  return self->minZoomFactor();
}

//  float QPlatformCamera::maxZoomFactor() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_max_zoom_factor(
    const QPlatformCamera *self) {
  return self->maxZoomFactor();
}

//  float QPlatformCamera::zoomFactor() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_zoom_factor(const QPlatformCamera *self) {
  return self->zoomFactor();
}

//  QPointF QPlatformCamera::customFocusPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_platform_camera_custom_focus_point(
    const QPlatformCamera *self) {
  return new QPointF(self->customFocusPoint());
}

//  float QPlatformCamera::focusDistance() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_focus_distance(
    const QPlatformCamera *self) {
  return self->focusDistance();
}

//  QCamera::FlashMode QPlatformCamera::flashMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_flash_mode(const QPlatformCamera *self) {
  return static_cast<int>(self->flashMode());
}

//  QCamera::TorchMode QPlatformCamera::torchMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_torch_mode(const QPlatformCamera *self) {
  return static_cast<int>(self->torchMode());
}

//  QCamera::ExposureMode QPlatformCamera::exposureMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_exposure_mode(const QPlatformCamera *self) {
  return static_cast<int>(self->exposureMode());
}

//  float QPlatformCamera::exposureCompensation() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_exposure_compensation(
    const QPlatformCamera *self) {
  return self->exposureCompensation();
}

//  int QPlatformCamera::manualIsoSensitivity() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_manual_iso_sensitivity(
    const QPlatformCamera *self) {
  return self->manualIsoSensitivity();
}

//  int QPlatformCamera::minIso() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_min_iso(const QPlatformCamera *self) {
  return self->minIso();
}

//  int QPlatformCamera::maxIso() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_max_iso(const QPlatformCamera *self) {
  return self->maxIso();
}

//  float QPlatformCamera::manualExposureTime() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_manual_exposure_time(
    const QPlatformCamera *self) {
  return self->manualExposureTime();
}

//  float QPlatformCamera::minExposureTime() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_min_exposure_time(
    const QPlatformCamera *self) {
  return self->minExposureTime();
}

//  float QPlatformCamera::maxExposureTime() const
extern "C" Q_DECL_EXPORT
float ritual_cute_platform_camera_max_exposure_time(
    const QPlatformCamera *self) {
  return self->maxExposureTime();
}

//  QCamera::WhiteBalanceMode QPlatformCamera::whiteBalanceMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_white_balance_mode(
    const QPlatformCamera *self) {
  return static_cast<int>(self->whiteBalanceMode());
}

//  int QPlatformCamera::colorTemperature() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_color_temperature(
    const QPlatformCamera *self) {
  return self->colorTemperature();
}

//  QCamera::Error QPlatformCamera::error() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_error(const QPlatformCamera *self) {
  return static_cast<int>(self->error());
}

//  static int QPlatformCamera::colorTemperatureForWhiteBalance(
//      QCamera::WhiteBalanceMode mode)
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_camera_color_temperature_for_white_balance(
    int mode) {
  return QPlatformCamera::colorTemperatureForWhiteBalance(
      static_cast<QCamera::WhiteBalanceMode>(mode));
}

//  void QPlatformCamera::errorOccurred(QCamera::Error error, const QString
//      &errorString)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_camera_error_occurred(
    QPlatformCamera *self,
    int error,
    const QString *errorString) {
  self->errorOccurred(static_cast<QCamera::Error>(error), *errorString);
}
