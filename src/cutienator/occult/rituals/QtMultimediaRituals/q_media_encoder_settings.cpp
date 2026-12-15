//  Written by hand on 2026-12-15, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QMediaEncoderSettings in
//  QtMultimedia/private/qplatformmediarecorder_p.h: what the function record
//  of the eldritch class QPlatformMediaRecorder takes. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediarecorder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediaformat.h>
#include <QtMultimedia/qmediarecorder.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimetype.h>
#endif  // QT_CONFIG(mimetype)
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>

//  the default constructor the compiler writes
extern "C" Q_DECL_EXPORT
QMediaEncoderSettings *ritual_cute_media_encoder_settings_make() {
  return new QMediaEncoderSettings();
}

//  the copy constructor the compiler writes
extern "C" Q_DECL_EXPORT
QMediaEncoderSettings *ritual_cute_media_encoder_settings_copy(
    const QMediaEncoderSettings *other) {
  return new QMediaEncoderSettings(*other);
}

//  the destructor the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_drop(QMediaEncoderSettings *self) {
  delete self;
}

//  QMediaFormat QMediaEncoderSettings::mediaFormat() const
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_cute_media_encoder_settings_media_format(
    const QMediaEncoderSettings *self) {
  return new QMediaFormat(self->mediaFormat());
}

//  void QMediaEncoderSettings::setMediaFormat(const QMediaFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_media_format(
    QMediaEncoderSettings *self,
    const QMediaFormat *format) {
  self->setMediaFormat(*format);
}

//  void QMediaEncoderSettings::resolveFormat(QMediaFormat::ResolveFlags
//      flags = QMediaFormat::NoFlags)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_resolve_format(
    QMediaEncoderSettings *self,
    int flags) {
  self->resolveFormat(static_cast<QMediaFormat::ResolveFlags>(flags));
}

//  QMediaFormat::FileFormat QMediaEncoderSettings::fileFormat() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_file_format(
    const QMediaEncoderSettings *self) {
  return static_cast<int>(self->fileFormat());
}

//  QMediaFormat::VideoCodec QMediaEncoderSettings::videoCodec() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_video_codec(
    const QMediaEncoderSettings *self) {
  return static_cast<int>(self->videoCodec());
}

//  QMediaFormat::AudioCodec QMediaEncoderSettings::audioCodec() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_audio_codec(
    const QMediaEncoderSettings *self) {
  return static_cast<int>(self->audioCodec());
}

#if QT_CONFIG(mimetype)
//  QMimeType QMediaEncoderSettings::mimeType() const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_cute_media_encoder_settings_mime_type(
    const QMediaEncoderSettings *self) {
  return new QMimeType(self->mimeType());
}
#endif  // QT_CONFIG(mimetype)

//  QString QMediaEncoderSettings::preferredSuffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_media_encoder_settings_preferred_suffix(
    const QMediaEncoderSettings *self) {
  return new QString(self->preferredSuffix());
}

//  QMediaRecorder::EncodingMode QMediaEncoderSettings::encodingMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_encoding_mode(
    const QMediaEncoderSettings *self) {
  return static_cast<int>(self->encodingMode());
}

//  void QMediaEncoderSettings::setEncodingMode(QMediaRecorder::EncodingMode
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_encoding_mode(
    QMediaEncoderSettings *self,
    int mode) {
  self->setEncodingMode(static_cast<QMediaRecorder::EncodingMode>(mode));
}

//  QMediaRecorder::Quality QMediaEncoderSettings::quality() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_quality(
    const QMediaEncoderSettings *self) {
  return static_cast<int>(self->quality());
}

//  void QMediaEncoderSettings::setQuality(QMediaRecorder::Quality quality)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_quality(
    QMediaEncoderSettings *self,
    int quality) {
  self->setQuality(static_cast<QMediaRecorder::Quality>(quality));
}

//  QSize QMediaEncoderSettings::videoResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_media_encoder_settings_video_resolution(
    const QMediaEncoderSettings *self) {
  return new QSize(self->videoResolution());
}

//  void QMediaEncoderSettings::setVideoResolution(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_video_resolution(
    QMediaEncoderSettings *self,
    const QSize *size) {
  self->setVideoResolution(*size);
}

//  qreal QMediaEncoderSettings::videoFrameRate() const
extern "C" Q_DECL_EXPORT
double ritual_cute_media_encoder_settings_video_frame_rate(
    const QMediaEncoderSettings *self) {
  return self->videoFrameRate();
}

//  void QMediaEncoderSettings::setVideoFrameRate(qreal rate)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_video_frame_rate(
    QMediaEncoderSettings *self,
    double rate) {
  self->setVideoFrameRate(rate);
}

//  int QMediaEncoderSettings::videoBitRate() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_video_bit_rate(
    const QMediaEncoderSettings *self) {
  return self->videoBitRate();
}

//  void QMediaEncoderSettings::setVideoBitRate(int bitrate)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_video_bit_rate(
    QMediaEncoderSettings *self,
    int bitrate) {
  self->setVideoBitRate(bitrate);
}

//  int QMediaEncoderSettings::audioBitRate() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_audio_bit_rate(
    const QMediaEncoderSettings *self) {
  return self->audioBitRate();
}

//  void QMediaEncoderSettings::setAudioBitRate(int bitrate)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_audio_bit_rate(
    QMediaEncoderSettings *self,
    int bitrate) {
  self->setAudioBitRate(bitrate);
}

//  int QMediaEncoderSettings::audioChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_audio_channel_count(
    const QMediaEncoderSettings *self) {
  return self->audioChannelCount();
}

//  void QMediaEncoderSettings::setAudioChannelCount(int channels)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_audio_channel_count(
    QMediaEncoderSettings *self,
    int channels) {
  self->setAudioChannelCount(channels);
}

//  int QMediaEncoderSettings::audioSampleRate() const
extern "C" Q_DECL_EXPORT
int ritual_cute_media_encoder_settings_audio_sample_rate(
    const QMediaEncoderSettings *self) {
  return self->audioSampleRate();
}

//  void QMediaEncoderSettings::setAudioSampleRate(int rate)
extern "C" Q_DECL_EXPORT
void ritual_cute_media_encoder_settings_set_audio_sample_rate(
    QMediaEncoderSettings *self,
    int rate) {
  self->setAudioSampleRate(rate);
}

//  bool QMediaEncoderSettings::operator==(const QMediaEncoderSettings
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_media_encoder_settings_equal(
    const QMediaEncoderSettings *self,
    const QMediaEncoderSettings *other) {
  return *self == *other;
}
