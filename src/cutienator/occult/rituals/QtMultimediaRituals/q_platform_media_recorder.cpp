//  Written by hand on 2026-12-15, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMediaRecorder in
//  QtMultimedia/private/qplatformmediarecorder_p.h and hands its objects to
//  a program by the public function QMediaRecorder::platformRecoder(): an
//  eldritch class. Each ritual is on a public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediarecorder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediametadata.h>
#include <QtMultimedia/qmediarecorder.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>

//  bool QPlatformMediaRecorder::isLocationWritable(const QUrl &location)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_media_recorder_is_location_writable(
    const QPlatformMediaRecorder *self,
    const QUrl *location) {
  return self->isLocationWritable(*location);
}

//  QMediaRecorder::RecorderState QPlatformMediaRecorder::state() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_media_recorder_state(
    const QPlatformMediaRecorder *self) {
  return static_cast<int>(self->state());
}

//  void QPlatformMediaRecorder::record(QMediaEncoderSettings &settings)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_record(
    QPlatformMediaRecorder *self,
    QMediaEncoderSettings *settings) {
  self->record(*settings);
}

//  void QPlatformMediaRecorder::pause()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_pause(
    QPlatformMediaRecorder *self) {
  self->pause();
}

//  void QPlatformMediaRecorder::resume()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_resume(
    QPlatformMediaRecorder *self) {
  self->resume();
}

//  void QPlatformMediaRecorder::stop()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_stop(QPlatformMediaRecorder *self) {
  self->stop();
}

//  qint64 QPlatformMediaRecorder::duration() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_platform_media_recorder_duration(
    const QPlatformMediaRecorder *self) {
  return self->duration();
}

//  void QPlatformMediaRecorder::setMetaData(const QMediaMetaData &)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_set_meta_data(
    QPlatformMediaRecorder *self,
    const QMediaMetaData *data) {
  self->setMetaData(*data);
}

//  QMediaMetaData QPlatformMediaRecorder::metaData() const
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_cute_platform_media_recorder_meta_data(
    const QPlatformMediaRecorder *self) {
  return new QMediaMetaData(self->metaData());
}

//  QMediaRecorder::Error QPlatformMediaRecorder::error() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_media_recorder_error(
    const QPlatformMediaRecorder *self) {
  return static_cast<int>(self->error());
}

//  QString QPlatformMediaRecorder::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_media_recorder_error_string(
    const QPlatformMediaRecorder *self) {
  return new QString(self->errorString());
}

//  QUrl QPlatformMediaRecorder::outputLocation() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_platform_media_recorder_output_location(
    const QPlatformMediaRecorder *self) {
  return new QUrl(self->outputLocation());
}

//  void QPlatformMediaRecorder::setOutputLocation(const QUrl &location)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_set_output_location(
    QPlatformMediaRecorder *self,
    const QUrl *location) {
  self->setOutputLocation(*location);
}

//  QUrl QPlatformMediaRecorder::actualLocation() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_platform_media_recorder_actual_location(
    const QPlatformMediaRecorder *self) {
  return new QUrl(self->actualLocation());
}

//  void QPlatformMediaRecorder::clearActualLocation()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_clear_actual_location(
    QPlatformMediaRecorder *self) {
  self->clearActualLocation();
}

//  void QPlatformMediaRecorder::clearError()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_clear_error(
    QPlatformMediaRecorder *self) {
  self->clearError();
}

//  QIODevice *QPlatformMediaRecorder::outputDevice() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_cute_platform_media_recorder_output_device(
    const QPlatformMediaRecorder *self) {
  return self->outputDevice();
}

//  void QPlatformMediaRecorder::setOutputDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_set_output_device(
    QPlatformMediaRecorder *self,
    QIODevice *device) {
  self->setOutputDevice(device);
}

//  void QPlatformMediaRecorder::updateAutoStop()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_media_recorder_update_auto_stop(
    QPlatformMediaRecorder *self) {
  self->updateAutoStop();
}
