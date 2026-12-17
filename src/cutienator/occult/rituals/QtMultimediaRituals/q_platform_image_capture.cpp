//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformImageCapture in
//  QtMultimedia/private/qplatformimagecapture_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformimagecapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtMultimedia/qimagecapture.h>
#include <QtMultimedia/qmediametadata.h>
#include <QtMultimedia/qvideoframe.h>

//  bool QPlatformImageCapture::isReadyForCapture() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_image_capture_is_ready_for_capture(
    const QPlatformImageCapture *self) {
  return self->isReadyForCapture();
}

//  int QPlatformImageCapture::capture(const QString &fileName)
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_image_capture_capture(
    QPlatformImageCapture *self,
    const QString *fileName) {
  return self->capture(*fileName);
}

//  int QPlatformImageCapture::captureToBuffer()
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_image_capture_capture_to_buffer(
    QPlatformImageCapture *self) {
  return self->captureToBuffer();
}

//  QImageEncoderSettings QPlatformImageCapture::imageSettings() const
extern "C" Q_DECL_EXPORT
QImageEncoderSettings *ritual_cute_platform_image_capture_image_settings(
    const QPlatformImageCapture *self) {
  return new QImageEncoderSettings(self->imageSettings());
}

//  void QPlatformImageCapture::setImageSettings(const QImageEncoderSettings
//      &settings)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_set_image_settings(
    QPlatformImageCapture *self,
    const QImageEncoderSettings *settings) {
  self->setImageSettings(*settings);
}

//  void QPlatformImageCapture::setMetaData(const QMediaMetaData &metaData)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_set_meta_data(
    QPlatformImageCapture *self,
    const QMediaMetaData *metaData) {
  self->setMetaData(*metaData);
}

//  QMediaMetaData QPlatformImageCapture::metaData() const
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_cute_platform_image_capture_meta_data(
    const QPlatformImageCapture *self) {
  return new QMediaMetaData(self->metaData());
}

//  QImageCapture *QPlatformImageCapture::imageCapture()
extern "C" Q_DECL_EXPORT
QImageCapture *ritual_cute_platform_image_capture_image_capture(
    QPlatformImageCapture *self) {
  return self->imageCapture();
}

//  static QString QPlatformImageCapture::msgCameraNotReady()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_image_capture_msg_camera_not_ready() {
  return new QString(QPlatformImageCapture::msgCameraNotReady());
}

//  static QString QPlatformImageCapture::msgImageCaptureNotSet()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_image_capture_msg_image_capture_not_set() {
  return new QString(QPlatformImageCapture::msgImageCaptureNotSet());
}

//  void QPlatformImageCapture::readyForCaptureChanged(bool ready)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_ready_for_capture_changed(
    QPlatformImageCapture *self,
    bool ready) {
  self->readyForCaptureChanged(ready);
}

//  void QPlatformImageCapture::imageExposed(int requestId)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_image_exposed(
    QPlatformImageCapture *self,
    int requestId) {
  self->imageExposed(requestId);
}

//  void QPlatformImageCapture::imageCaptured(int requestId, const QImage
//      &preview)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_image_captured(
    QPlatformImageCapture *self,
    int requestId,
    const QImage *preview) {
  self->imageCaptured(requestId, *preview);
}

//  void QPlatformImageCapture::imageMetadataAvailable(int id, const
//      QMediaMetaData &metaData)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_image_metadata_available(
    QPlatformImageCapture *self,
    int id,
    const QMediaMetaData *metaData) {
  self->imageMetadataAvailable(id, *metaData);
}

//  void QPlatformImageCapture::imageAvailable(int requestId, const
//      QVideoFrame &buffer)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_image_available(
    QPlatformImageCapture *self,
    int requestId,
    const QVideoFrame *buffer) {
  self->imageAvailable(requestId, *buffer);
}

//  void QPlatformImageCapture::imageSaved(int requestId, const QString
//      &fileName)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_image_saved(
    QPlatformImageCapture *self,
    int requestId,
    const QString *fileName) {
  self->imageSaved(requestId, *fileName);
}

//  void QPlatformImageCapture::error(int id, int error, const QString
//      &errorString)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_image_capture_error(
    QPlatformImageCapture *self,
    int id,
    int error,
    const QString *errorString) {
  self->error(id, error, *errorString);
}
