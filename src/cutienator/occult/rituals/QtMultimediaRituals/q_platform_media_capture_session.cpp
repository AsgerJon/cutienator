//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMediaCaptureSession in
//  QtMultimedia/private/qplatformmediacapture_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediacapture_p.h>
#include <QtMultimedia/private/qplatformcamera_p.h>
#include <QtMultimedia/private/qplatformimagecapture_p.h>
#include <QtMultimedia/private/qplatformmediarecorder_p.h>
#include <QtMultimedia/private/qplatformsurfacecapture_p.h>
#include <QtMultimedia/private/qplatformvideoframeinput_p.h>
#include <QtMultimedia/private/qplatformvideosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediacapturesession.h>

//  QMediaCaptureSession *QPlatformMediaCaptureSession::captureSession()
//      const
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_cute_platform_session_capture_session(
    const QPlatformMediaCaptureSession *self) {
  return self->captureSession();
}

//  QPlatformCamera *QPlatformMediaCaptureSession::camera()
extern "C" Q_DECL_EXPORT
QPlatformCamera *ritual_cute_platform_session_camera(
    QPlatformMediaCaptureSession *self) {
  return self->camera();
}

//  QPlatformSurfaceCapture *QPlatformMediaCaptureSession::screenCapture()
extern "C" Q_DECL_EXPORT
QPlatformSurfaceCapture *ritual_cute_platform_session_screen_capture(
    QPlatformMediaCaptureSession *self) {
  return self->screenCapture();
}

//  QPlatformSurfaceCapture *QPlatformMediaCaptureSession::windowCapture()
extern "C" Q_DECL_EXPORT
QPlatformSurfaceCapture *ritual_cute_platform_session_window_capture(
    QPlatformMediaCaptureSession *self) {
  return self->windowCapture();
}

//  QPlatformVideoFrameInput *QPlatformMediaCaptureSession::videoFrameInput()
extern "C" Q_DECL_EXPORT
QPlatformVideoFrameInput *ritual_cute_platform_session_video_frame_input(
    QPlatformMediaCaptureSession *self) {
  return self->videoFrameInput();
}

//  QPlatformImageCapture *QPlatformMediaCaptureSession::imageCapture()
extern "C" Q_DECL_EXPORT
QPlatformImageCapture *ritual_cute_platform_session_image_capture(
    QPlatformMediaCaptureSession *self) {
  return self->imageCapture();
}

//  QPlatformMediaRecorder *QPlatformMediaCaptureSession::mediaRecorder()
extern "C" Q_DECL_EXPORT
QPlatformMediaRecorder *ritual_cute_platform_session_media_recorder(
    QPlatformMediaCaptureSession *self) {
  return self->mediaRecorder();
}

//  void QPlatformMediaCaptureSession::cameraChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_session_camera_changed(
    QPlatformMediaCaptureSession *self) {
  self->cameraChanged();
}

//  void QPlatformMediaCaptureSession::screenCaptureChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_session_screen_capture_changed(
    QPlatformMediaCaptureSession *self) {
  self->screenCaptureChanged();
}

//  void QPlatformMediaCaptureSession::windowCaptureChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_session_window_capture_changed(
    QPlatformMediaCaptureSession *self) {
  self->windowCaptureChanged();
}

//  void QPlatformMediaCaptureSession::videoFrameInputChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_session_video_frame_input_changed(
    QPlatformMediaCaptureSession *self) {
  self->videoFrameInputChanged();
}

//  void QPlatformMediaCaptureSession::imageCaptureChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_session_image_capture_changed(
    QPlatformMediaCaptureSession *self) {
  self->imageCaptureChanged();
}

//  void QPlatformMediaCaptureSession::encoderChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_session_encoder_changed(
    QPlatformMediaCaptureSession *self) {
  self->encoderChanged();
}

//  std::vector<QPlatformVideoSource *>
//      QPlatformMediaCaptureSession::activeVideoSources()
//  The addresses are left in 'out', which Python made with 'room' places;
//  gives how many there are.
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_session_active_video_sources(
    QPlatformMediaCaptureSession *self,
    void **out,
    int room) {
  const auto sources = self->activeVideoSources();
  const int count = static_cast<int>(sources.size());
  for (int at = 0; at < count && at < room; ++at) out[at] = sources[at];
  return count;
}
