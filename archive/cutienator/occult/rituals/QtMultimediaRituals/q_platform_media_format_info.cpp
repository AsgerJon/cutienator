//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformmediaformatinfo_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediaformatinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediaformat.h>
#include <QtCore/QList>
#include <QtMultimedia/QMediaFormat>

//  QPlatformMediaFormatInfo::QPlatformMediaFormatInfo()
extern "C" Q_DECL_EXPORT
QPlatformMediaFormatInfo *ritual_ZN24QPlatformMediaFormatInfoC1Ev() {
  return new QPlatformMediaFormatInfo();
}

//  QPlatformMediaFormatInfo::~QPlatformMediaFormatInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformMediaFormatInfoD1Ev(
    QPlatformMediaFormatInfo *self) {
  delete self;
}

//  QList<QMediaFormat::FileFormat>
//      QPlatformMediaFormatInfo::supportedFileFormats(const QMediaFormat
//      &constraints, QMediaFormat::ConversionMode m) const
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::FileFormat> *ritual_ZNK24QPlatformMediaFormatInfo20supportedFileFormatsERK12QMediaFormatNS0_14ConversionModeE(
    const QPlatformMediaFormatInfo *self,
    const QMediaFormat *constraints,
    QMediaFormat::ConversionMode m) {
  return new QList<QMediaFormat::FileFormat>(
      self->supportedFileFormats(
          *constraints,
          m));
}

//  QList<QMediaFormat::AudioCodec>
//      QPlatformMediaFormatInfo::supportedAudioCodecs(const QMediaFormat
//      &constraints, QMediaFormat::ConversionMode m) const
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::AudioCodec> *ritual_ZNK24QPlatformMediaFormatInfo20supportedAudioCodecsERK12QMediaFormatNS0_14ConversionModeE(
    const QPlatformMediaFormatInfo *self,
    const QMediaFormat *constraints,
    QMediaFormat::ConversionMode m) {
  return new QList<QMediaFormat::AudioCodec>(
      self->supportedAudioCodecs(
          *constraints,
          m));
}

//  QList<QMediaFormat::VideoCodec>
//      QPlatformMediaFormatInfo::supportedVideoCodecs(const QMediaFormat
//      &constraints, QMediaFormat::ConversionMode m) const
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::VideoCodec> *ritual_ZNK24QPlatformMediaFormatInfo20supportedVideoCodecsERK12QMediaFormatNS0_14ConversionModeE(
    const QPlatformMediaFormatInfo *self,
    const QMediaFormat *constraints,
    QMediaFormat::ConversionMode m) {
  return new QList<QMediaFormat::VideoCodec>(
      self->supportedVideoCodecs(
          *constraints,
          m));
}

//  bool QPlatformMediaFormatInfo::isSupported(const QMediaFormat &format,
//      QMediaFormat::ConversionMode m) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QPlatformMediaFormatInfo11isSupportedERK12QMediaFormatNS0_14ConversionModeE(
    const QPlatformMediaFormatInfo *self,
    const QMediaFormat *format,
    QMediaFormat::ConversionMode m) {
  return self->isSupported(*format, m);
}

//  void QPlatformMediaFormatInfo::fixupCodecMaps()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformMediaFormatInfo14fixupCodecMapsEv(
    QPlatformMediaFormatInfo *self) {
  self->fixupCodecMaps();
}

//  a QList<QMediaFormat::FileFormat> a ritual of QPlatformMediaFormatInfo
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformMediaFormatInfo__QList_QMediaFormat_FileFormat(
    QList<QMediaFormat::FileFormat> *self) {
  delete self;
}

//  a QList<QMediaFormat::AudioCodec> a ritual of QPlatformMediaFormatInfo
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformMediaFormatInfo__QList_QMediaFormat_AudioCodec(
    QList<QMediaFormat::AudioCodec> *self) {
  delete self;
}

//  a QList<QMediaFormat::VideoCodec> a ritual of QPlatformMediaFormatInfo
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformMediaFormatInfo__QList_QMediaFormat_VideoCodec(
    QList<QMediaFormat::VideoCodec> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformMediaFormatInfo::QPlatformMediaFormatInfo(const
//      QPlatformMediaFormatInfo &other)
extern "C" Q_DECL_EXPORT
QPlatformMediaFormatInfo *ritual_ZN24QPlatformMediaFormatInfoC1ERKS_(
    const QPlatformMediaFormatInfo *other) {
  return new QPlatformMediaFormatInfo(*other);
}

//  reads the data member QList<CodecMap> QPlatformMediaFormatInfo::encoders
extern "C" Q_DECL_EXPORT
QList<QPlatformMediaFormatInfo::CodecMap> *ritual_get_24QPlatformMediaFormatInfo8encoders(
    QPlatformMediaFormatInfo *self) {
  return &self->encoders;
}

//  writes the data member QList<CodecMap> QPlatformMediaFormatInfo::encoders
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformMediaFormatInfo8encoders(
    QPlatformMediaFormatInfo *self,
    const QList<QPlatformMediaFormatInfo::CodecMap> *value) {
  self->encoders = *value;
}

//  reads the data member QList<CodecMap> QPlatformMediaFormatInfo::decoders
extern "C" Q_DECL_EXPORT
QList<QPlatformMediaFormatInfo::CodecMap> *ritual_get_24QPlatformMediaFormatInfo8decoders(
    QPlatformMediaFormatInfo *self) {
  return &self->decoders;
}

//  writes the data member QList<CodecMap> QPlatformMediaFormatInfo::decoders
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformMediaFormatInfo8decoders(
    QPlatformMediaFormatInfo *self,
    const QList<QPlatformMediaFormatInfo::CodecMap> *value) {
  self->decoders = *value;
}

//  reads the data member QList<QImageCapture::FileFormat>
//      QPlatformMediaFormatInfo::imageFormats
extern "C" Q_DECL_EXPORT
QList<QImageCapture::FileFormat> *ritual_get_24QPlatformMediaFormatInfo12imageFormats(
    QPlatformMediaFormatInfo *self) {
  return &self->imageFormats;
}

//  writes the data member QList<QImageCapture::FileFormat>
//      QPlatformMediaFormatInfo::imageFormats
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformMediaFormatInfo12imageFormats(
    QPlatformMediaFormatInfo *self,
    const QList<QImageCapture::FileFormat> *value) {
  self->imageFormats = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformMediaFormatInfo, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformMediaFormatInfo() {
  return new QMetaType(QMetaType::fromType<QPlatformMediaFormatInfo>());
}
