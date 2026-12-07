//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformmediarecorder_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediarecorder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediaformat.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimetype.h>
#endif
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>

//  QMediaFormat QMediaEncoderSettings::mediaFormat() const
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZNK21QMediaEncoderSettings11mediaFormatEv(
    const QMediaEncoderSettings *self) {
  return new QMediaFormat(self->mediaFormat());
}

//  void QMediaEncoderSettings::setMediaFormat(const QMediaFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings14setMediaFormatERK12QMediaFormat(
    QMediaEncoderSettings *self,
    const QMediaFormat *format) {
  self->setMediaFormat(*format);
}

//  void QMediaEncoderSettings::resolveFormat(QMediaFormat::ResolveFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings13resolveFormatEN12QMediaFormat12ResolveFlagsE(
    QMediaEncoderSettings *self,
    QMediaFormat::ResolveFlags flags) {
  self->resolveFormat(flags);
}

//  QMediaFormat::FileFormat QMediaEncoderSettings::fileFormat() const
extern "C" Q_DECL_EXPORT
QMediaFormat::FileFormat ritual_ZNK21QMediaEncoderSettings10fileFormatEv(
    const QMediaEncoderSettings *self) {
  return self->fileFormat();
}

//  QMediaFormat::VideoCodec QMediaEncoderSettings::videoCodec() const
extern "C" Q_DECL_EXPORT
QMediaFormat::VideoCodec ritual_ZNK21QMediaEncoderSettings10videoCodecEv(
    const QMediaEncoderSettings *self) {
  return self->videoCodec();
}

//  QMediaFormat::AudioCodec QMediaEncoderSettings::audioCodec() const
extern "C" Q_DECL_EXPORT
QMediaFormat::AudioCodec ritual_ZNK21QMediaEncoderSettings10audioCodecEv(
    const QMediaEncoderSettings *self) {
  return self->audioCodec();
}

#if QT_CONFIG(mimetype)
//  QMimeType QMediaEncoderSettings::mimeType() const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK21QMediaEncoderSettings8mimeTypeEv(
    const QMediaEncoderSettings *self) {
  return new QMimeType(self->mimeType());
}
#endif  // QT_CONFIG(mimetype)

//  QString QMediaEncoderSettings::preferredSuffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QMediaEncoderSettings15preferredSuffixEv(
    const QMediaEncoderSettings *self) {
  return new QString(self->preferredSuffix());
}

//  QMediaRecorder::EncodingMode QMediaEncoderSettings::encodingMode() const
extern "C" Q_DECL_EXPORT
QMediaRecorder::EncodingMode ritual_ZNK21QMediaEncoderSettings12encodingModeEv(
    const QMediaEncoderSettings *self) {
  return self->encodingMode();
}

//  void QMediaEncoderSettings::setEncodingMode(QMediaRecorder::EncodingMode
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings15setEncodingModeEN14QMediaRecorder12EncodingModeE(
    QMediaEncoderSettings *self,
    QMediaRecorder::EncodingMode mode) {
  self->setEncodingMode(mode);
}

//  QMediaRecorder::Quality QMediaEncoderSettings::quality() const
extern "C" Q_DECL_EXPORT
QMediaRecorder::Quality ritual_ZNK21QMediaEncoderSettings7qualityEv(
    const QMediaEncoderSettings *self) {
  return self->quality();
}

//  void QMediaEncoderSettings::setQuality(QMediaRecorder::Quality quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings10setQualityEN14QMediaRecorder7QualityE(
    QMediaEncoderSettings *self,
    QMediaRecorder::Quality quality) {
  self->setQuality(quality);
}

//  QSize QMediaEncoderSettings::videoResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK21QMediaEncoderSettings15videoResolutionEv(
    const QMediaEncoderSettings *self) {
  return new QSize(self->videoResolution());
}

//  void QMediaEncoderSettings::setVideoResolution(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings18setVideoResolutionERK5QSize(
    QMediaEncoderSettings *self,
    const QSize *size) {
  self->setVideoResolution(*size);
}

//  qreal QMediaEncoderSettings::videoFrameRate() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QMediaEncoderSettings14videoFrameRateEv(
    const QMediaEncoderSettings *self) {
  return self->videoFrameRate();
}

//  void QMediaEncoderSettings::setVideoFrameRate(qreal rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings17setVideoFrameRateEd(
    QMediaEncoderSettings *self,
    qreal rate) {
  self->setVideoFrameRate(rate);
}

//  int QMediaEncoderSettings::videoBitRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QMediaEncoderSettings12videoBitRateEv(
    const QMediaEncoderSettings *self) {
  return self->videoBitRate();
}

//  void QMediaEncoderSettings::setVideoBitRate(int bitrate)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings15setVideoBitRateEi(
    QMediaEncoderSettings *self,
    int bitrate) {
  self->setVideoBitRate(bitrate);
}

//  int QMediaEncoderSettings::audioBitRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QMediaEncoderSettings12audioBitRateEv(
    const QMediaEncoderSettings *self) {
  return self->audioBitRate();
}

//  void QMediaEncoderSettings::setAudioBitRate(int bitrate)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings15setAudioBitRateEi(
    QMediaEncoderSettings *self,
    int bitrate) {
  self->setAudioBitRate(bitrate);
}

//  int QMediaEncoderSettings::audioChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QMediaEncoderSettings17audioChannelCountEv(
    const QMediaEncoderSettings *self) {
  return self->audioChannelCount();
}

//  void QMediaEncoderSettings::setAudioChannelCount(int channels)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings20setAudioChannelCountEi(
    QMediaEncoderSettings *self,
    int channels) {
  self->setAudioChannelCount(channels);
}

//  int QMediaEncoderSettings::audioSampleRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QMediaEncoderSettings15audioSampleRateEv(
    const QMediaEncoderSettings *self) {
  return self->audioSampleRate();
}

//  void QMediaEncoderSettings::setAudioSampleRate(int rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettings18setAudioSampleRateEi(
    QMediaEncoderSettings *self,
    int rate) {
  self->setAudioSampleRate(rate);
}

//  bool QMediaEncoderSettings::operator==(const QMediaEncoderSettings
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QMediaEncoderSettingseqERKS_(
    const QMediaEncoderSettings *self,
    const QMediaEncoderSettings *other) {
  return self->operator==(*other);
}

//  bool QMediaEncoderSettings::operator!=(const QMediaEncoderSettings
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QMediaEncoderSettingsneERKS_(
    const QMediaEncoderSettings *self,
    const QMediaEncoderSettings *other) {
  return self->operator!=(*other);
}

//  QMediaEncoderSettings::~QMediaEncoderSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaEncoderSettingsD1Ev(QMediaEncoderSettings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMediaEncoderSettings::QMediaEncoderSettings()
extern "C" Q_DECL_EXPORT
QMediaEncoderSettings *ritual_ZN21QMediaEncoderSettingsC1Ev() {
  return new QMediaEncoderSettings();
}

//  QMediaEncoderSettings::QMediaEncoderSettings(const QMediaEncoderSettings
//      &other)
extern "C" Q_DECL_EXPORT
QMediaEncoderSettings *ritual_ZN21QMediaEncoderSettingsC1ERKS_(
    const QMediaEncoderSettings *other) {
  return new QMediaEncoderSettings(*other);
}

//  reads the data member QMediaRecorder::EncodingMode
//      QMediaEncoderSettings::m_encodingMode
extern "C" Q_DECL_EXPORT
QMediaRecorder::EncodingMode ritual_get_21QMediaEncoderSettings14m_encodingMode(
    QMediaEncoderSettings *self) {
  return self->m_encodingMode;
}

//  writes the data member QMediaRecorder::EncodingMode
//      QMediaEncoderSettings::m_encodingMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings14m_encodingMode(
    QMediaEncoderSettings *self,
    QMediaRecorder::EncodingMode value) {
  self->m_encodingMode = value;
}

//  reads the data member QMediaRecorder::Quality
//      QMediaEncoderSettings::m_quality
extern "C" Q_DECL_EXPORT
QMediaRecorder::Quality ritual_get_21QMediaEncoderSettings9m_quality(
    QMediaEncoderSettings *self) {
  return self->m_quality;
}

//  writes the data member QMediaRecorder::Quality
//      QMediaEncoderSettings::m_quality
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings9m_quality(
    QMediaEncoderSettings *self,
    QMediaRecorder::Quality value) {
  self->m_quality = value;
}

//  reads the data member QMediaFormat QMediaEncoderSettings::m_format
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_get_21QMediaEncoderSettings8m_format(
    QMediaEncoderSettings *self) {
  return &self->m_format;
}

//  writes the data member QMediaFormat QMediaEncoderSettings::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings8m_format(
    QMediaEncoderSettings *self,
    const QMediaFormat *value) {
  self->m_format = *value;
}

//  reads the data member int QMediaEncoderSettings::m_audioBitrate
extern "C" Q_DECL_EXPORT
int ritual_get_21QMediaEncoderSettings14m_audioBitrate(
    QMediaEncoderSettings *self) {
  return self->m_audioBitrate;
}

//  writes the data member int QMediaEncoderSettings::m_audioBitrate
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings14m_audioBitrate(
    QMediaEncoderSettings *self,
    int value) {
  self->m_audioBitrate = value;
}

//  reads the data member int QMediaEncoderSettings::m_audioSampleRate
extern "C" Q_DECL_EXPORT
int ritual_get_21QMediaEncoderSettings17m_audioSampleRate(
    QMediaEncoderSettings *self) {
  return self->m_audioSampleRate;
}

//  writes the data member int QMediaEncoderSettings::m_audioSampleRate
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings17m_audioSampleRate(
    QMediaEncoderSettings *self,
    int value) {
  self->m_audioSampleRate = value;
}

//  reads the data member int QMediaEncoderSettings::m_audioChannels
extern "C" Q_DECL_EXPORT
int ritual_get_21QMediaEncoderSettings15m_audioChannels(
    QMediaEncoderSettings *self) {
  return self->m_audioChannels;
}

//  writes the data member int QMediaEncoderSettings::m_audioChannels
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings15m_audioChannels(
    QMediaEncoderSettings *self,
    int value) {
  self->m_audioChannels = value;
}

//  reads the data member QSize QMediaEncoderSettings::m_videoResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_21QMediaEncoderSettings17m_videoResolution(
    QMediaEncoderSettings *self) {
  return &self->m_videoResolution;
}

//  writes the data member QSize QMediaEncoderSettings::m_videoResolution
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings17m_videoResolution(
    QMediaEncoderSettings *self,
    const QSize *value) {
  self->m_videoResolution = *value;
}

//  reads the data member int QMediaEncoderSettings::m_videoFrameRate
extern "C" Q_DECL_EXPORT
int ritual_get_21QMediaEncoderSettings16m_videoFrameRate(
    QMediaEncoderSettings *self) {
  return self->m_videoFrameRate;
}

//  writes the data member int QMediaEncoderSettings::m_videoFrameRate
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings16m_videoFrameRate(
    QMediaEncoderSettings *self,
    int value) {
  self->m_videoFrameRate = value;
}

//  reads the data member int QMediaEncoderSettings::m_videoBitRate
extern "C" Q_DECL_EXPORT
int ritual_get_21QMediaEncoderSettings14m_videoBitRate(
    QMediaEncoderSettings *self) {
  return self->m_videoBitRate;
}

//  writes the data member int QMediaEncoderSettings::m_videoBitRate
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaEncoderSettings14m_videoBitRate(
    QMediaEncoderSettings *self,
    int value) {
  self->m_videoBitRate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMediaEncoderSettings, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaEncoderSettings() {
  return new QMetaType(QMetaType::fromType<QMediaEncoderSettings>());
}
