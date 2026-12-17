//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVideoSource in
//  QtMultimedia/private/qplatformvideosource_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformvideosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtMultimedia/qvideoframe.h>
#include <QtMultimedia/qvideoframeformat.h>

//  void QPlatformVideoSource::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_source_set_active(
    QPlatformVideoSource *self,
    bool active) {
  self->setActive(active);
}

//  bool QPlatformVideoSource::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_video_source_is_active(
    const QPlatformVideoSource *self) {
  return self->isActive();
}

//  QVideoFrameFormat QPlatformVideoSource::frameFormat() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_cute_platform_video_source_frame_format(
    const QPlatformVideoSource *self) {
  return new QVideoFrameFormat(self->frameFormat());
}

//  std::optional<int> QPlatformVideoSource::ffmpegHWPixelFormat() const
//  The number is left in 'out'; gives whether there is one.
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_video_source_ffmpeg_hw_pixel_format(
    const QPlatformVideoSource *self,
    int *out) {
  const std::optional<int> found = self->ffmpegHWPixelFormat();
  if (found) *out = *found;
  return found.has_value();
}

//  QString QPlatformVideoSource::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_video_source_error_string(
    const QPlatformVideoSource *self) {
  return new QString(self->errorString());
}

//  bool QPlatformVideoSource::hasError() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_video_source_has_error(
    const QPlatformVideoSource *self) {
  return self->hasError();
}

//  void QPlatformVideoSource::newVideoFrame(const QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_source_new_video_frame(
    QPlatformVideoSource *self,
    const QVideoFrame *frame) {
  self->newVideoFrame(*frame);
}

//  void QPlatformVideoSource::activeChanged(bool active)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_source_active_changed(
    QPlatformVideoSource *self,
    bool active) {
  self->activeChanged(active);
}

//  void QPlatformVideoSource::errorChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_source_error_changed(
    QPlatformVideoSource *self) {
  self->errorChanged();
}
