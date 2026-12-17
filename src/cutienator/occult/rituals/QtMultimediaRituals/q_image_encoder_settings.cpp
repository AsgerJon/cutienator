//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QImageEncoderSettings in
//  QtMultimedia/private/qplatformimagecapture_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformimagecapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtMultimedia/qimagecapture.h>

//  QImageEncoderSettings::QImageEncoderSettings()
extern "C" Q_DECL_EXPORT
QImageEncoderSettings *ritual_cute_image_encoder_settings_new() {
  return new QImageEncoderSettings();
}

//  QImageEncoderSettings::QImageEncoderSettings(const QImageEncoderSettings
//      &other)
extern "C" Q_DECL_EXPORT
QImageEncoderSettings *ritual_cute_image_encoder_settings_copy(
    const QImageEncoderSettings *other) {
  return new QImageEncoderSettings(*other);
}

//  QImageEncoderSettings::~QImageEncoderSettings()
extern "C" Q_DECL_EXPORT
void ritual_cute_image_encoder_settings_drop(QImageEncoderSettings *self) {
  delete self;
}

//  bool QImageEncoderSettings::operator==(
//      const QImageEncoderSettings &other)
//  Qt leaves the word const out, so a copy is asked.
extern "C" Q_DECL_EXPORT
bool ritual_cute_image_encoder_settings_equal(
    const QImageEncoderSettings *lhs,
    const QImageEncoderSettings *rhs) {
  return QImageEncoderSettings(*lhs) == *rhs;
}

//  QImageCapture::FileFormat QImageEncoderSettings::format() const
extern "C" Q_DECL_EXPORT
int ritual_cute_image_encoder_settings_format(
    const QImageEncoderSettings *self) {
  return static_cast<int>(self->format());
}

//  void QImageEncoderSettings::setFormat(QImageCapture::FileFormat format)
extern "C" Q_DECL_EXPORT
void ritual_cute_image_encoder_settings_set_format(
    QImageEncoderSettings *self,
    int format) {
  self->setFormat(static_cast<QImageCapture::FileFormat>(format));
}

//  QSize QImageEncoderSettings::resolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_image_encoder_settings_resolution(
    const QImageEncoderSettings *self) {
  return new QSize(self->resolution());
}

//  void QImageEncoderSettings::setResolution(const QSize &resolution)
extern "C" Q_DECL_EXPORT
void ritual_cute_image_encoder_settings_set_resolution(
    QImageEncoderSettings *self,
    const QSize *resolution) {
  self->setResolution(*resolution);
}

//  QImageCapture::Quality QImageEncoderSettings::quality() const
extern "C" Q_DECL_EXPORT
int ritual_cute_image_encoder_settings_quality(
    const QImageEncoderSettings *self) {
  return static_cast<int>(self->quality());
}

//  void QImageEncoderSettings::setQuality(QImageCapture::Quality quality)
extern "C" Q_DECL_EXPORT
void ritual_cute_image_encoder_settings_set_quality(
    QImageEncoderSettings *self,
    int quality) {
  self->setQuality(static_cast<QImageCapture::Quality>(quality));
}

//  void QImageEncoderSettings::setResolution(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_cute_image_encoder_settings_set_resolution_of(
    QImageEncoderSettings *self,
    int width,
    int height) {
  self->setResolution(width, height);
}
