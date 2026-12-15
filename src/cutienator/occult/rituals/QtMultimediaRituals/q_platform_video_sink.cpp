//  Written by hand on 2026-12-15, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVideoSink in
//  QtMultimedia/private/qplatformvideosink_p.h and hands its objects to a
//  program by the public function QVideoSink::platformVideoSink(): an
//  eldritch class. Each ritual is on a public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformvideosink_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qvideoframe.h>
#include <QtMultimedia/qvideosink.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>

//  QVideoSink *QPlatformVideoSink::videoSink()
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_cute_platform_video_sink_video_sink(
    QPlatformVideoSink *self) {
  return self->videoSink();
}

//  QSize QPlatformVideoSink::nativeSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_video_sink_native_size(
    const QPlatformVideoSink *self) {
  return new QSize(self->nativeSize());
}

//  void QPlatformVideoSink::setNativeSize(QSize s)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_native_size(
    QPlatformVideoSink *self,
    const QSize *size) {
  self->setNativeSize(*size);
}

//  QVideoFrame QPlatformVideoSink::currentVideoFrame() const
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_cute_platform_video_sink_current_video_frame(
    const QPlatformVideoSink *self) {
  return new QVideoFrame(self->currentVideoFrame());
}

//  void QPlatformVideoSink::setVideoFrame(const QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_video_frame(
    QPlatformVideoSink *self,
    const QVideoFrame *frame) {
  self->setVideoFrame(*frame);
}

//  QString QPlatformVideoSink::subtitleText() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_video_sink_subtitle_text(
    const QPlatformVideoSink *self) {
  return new QString(self->subtitleText());
}

//  void QPlatformVideoSink::setSubtitleText(const QString &subtitleText)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_subtitle_text(
    QPlatformVideoSink *self,
    const QString *subtitleText) {
  self->setSubtitleText(*subtitleText);
}

//  void QPlatformVideoSink::setRhi(QRhi *rhi)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_rhi(
    QPlatformVideoSink *self,
    QRhi *rhi) {
  self->setRhi(rhi);
}

//  void QPlatformVideoSink::setWinId(WId)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_win_id(
    QPlatformVideoSink *self,
    unsigned long long id) {
  self->setWinId(static_cast<WId>(id));
}

//  void QPlatformVideoSink::setDisplayRect(const QRect &)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_display_rect(
    QPlatformVideoSink *self,
    const QRect *rect) {
  self->setDisplayRect(*rect);
}

//  void QPlatformVideoSink::setFullScreen(bool)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_full_screen(
    QPlatformVideoSink *self,
    bool fullScreen) {
  self->setFullScreen(fullScreen);
}

//  void QPlatformVideoSink::setAspectRatioMode(Qt::AspectRatioMode)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_aspect_ratio_mode(
    QPlatformVideoSink *self,
    int mode) {
  self->setAspectRatioMode(static_cast<Qt::AspectRatioMode>(mode));
}

//  void QPlatformVideoSink::setBrightness(float brightness)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_brightness(
    QPlatformVideoSink *self,
    float brightness) {
  self->setBrightness(brightness);
}

//  void QPlatformVideoSink::setContrast(float contrast)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_contrast(
    QPlatformVideoSink *self,
    float contrast) {
  self->setContrast(contrast);
}

//  void QPlatformVideoSink::setHue(float hue)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_hue(
    QPlatformVideoSink *self,
    float hue) {
  self->setHue(hue);
}

//  void QPlatformVideoSink::setSaturation(float saturation)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_set_saturation(
    QPlatformVideoSink *self,
    float saturation) {
  self->setSaturation(saturation);
}

//  void QPlatformVideoSink::rhiChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_sink_rhi_changed(QPlatformVideoSink *self) {
  self->rhiChanged();
}
