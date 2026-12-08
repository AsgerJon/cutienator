//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qwavedecoder.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#if QT_DEPRECATED_SINCE(6, 11)
#include <QtMultimedia/qwavedecoder.h>

//  QWaveDecoder::WAVEHeader::WAVEHeader()
extern "C" Q_DECL_EXPORT
QWaveDecoder::WAVEHeader *ritual_ZN12QWaveDecoder10WAVEHeaderC1Ev() {
  return new QWaveDecoder::WAVEHeader();
}

//  reads the data member quint16 QWaveDecoder::WAVEHeader::audioFormat
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12QWaveDecoder10WAVEHeader11audioFormat(
    QWaveDecoder::WAVEHeader *self) {
  return self->audioFormat;
}

//  writes the data member quint16 QWaveDecoder::WAVEHeader::audioFormat
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader11audioFormat(
    QWaveDecoder::WAVEHeader *self,
    quint16 value) {
  self->audioFormat = value;
}

//  reads the data member quint16 QWaveDecoder::WAVEHeader::numChannels
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12QWaveDecoder10WAVEHeader11numChannels(
    QWaveDecoder::WAVEHeader *self) {
  return self->numChannels;
}

//  writes the data member quint16 QWaveDecoder::WAVEHeader::numChannels
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader11numChannels(
    QWaveDecoder::WAVEHeader *self,
    quint16 value) {
  self->numChannels = value;
}

//  reads the data member quint32 QWaveDecoder::WAVEHeader::sampleRate
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QWaveDecoder10WAVEHeader10sampleRate(
    QWaveDecoder::WAVEHeader *self) {
  return self->sampleRate;
}

//  writes the data member quint32 QWaveDecoder::WAVEHeader::sampleRate
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader10sampleRate(
    QWaveDecoder::WAVEHeader *self,
    quint32 value) {
  self->sampleRate = value;
}

//  reads the data member quint32 QWaveDecoder::WAVEHeader::byteRate
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QWaveDecoder10WAVEHeader8byteRate(
    QWaveDecoder::WAVEHeader *self) {
  return self->byteRate;
}

//  writes the data member quint32 QWaveDecoder::WAVEHeader::byteRate
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader8byteRate(
    QWaveDecoder::WAVEHeader *self,
    quint32 value) {
  self->byteRate = value;
}

//  reads the data member quint16 QWaveDecoder::WAVEHeader::blockAlign
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12QWaveDecoder10WAVEHeader10blockAlign(
    QWaveDecoder::WAVEHeader *self) {
  return self->blockAlign;
}

//  writes the data member quint16 QWaveDecoder::WAVEHeader::blockAlign
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader10blockAlign(
    QWaveDecoder::WAVEHeader *self,
    quint16 value) {
  self->blockAlign = value;
}

//  reads the data member quint16 QWaveDecoder::WAVEHeader::bitsPerSample
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12QWaveDecoder10WAVEHeader13bitsPerSample(
    QWaveDecoder::WAVEHeader *self) {
  return self->bitsPerSample;
}

//  writes the data member quint16 QWaveDecoder::WAVEHeader::bitsPerSample
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader13bitsPerSample(
    QWaveDecoder::WAVEHeader *self,
    quint16 value) {
  self->bitsPerSample = value;
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 11)

//  QWaveDecoder::WAVEHeader::~WAVEHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaveDecoder10WAVEHeaderD1Ev(
    QWaveDecoder::WAVEHeader *self) {
  delete self;
}

//  reads the data member chunk QWaveDecoder::WAVEHeader::descriptor
extern "C" Q_DECL_EXPORT
QWaveDecoder::chunk *ritual_get_12QWaveDecoder10WAVEHeader10descriptor(
    QWaveDecoder::WAVEHeader *self) {
  return &self->descriptor;
}

//  writes the data member chunk QWaveDecoder::WAVEHeader::descriptor
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10WAVEHeader10descriptor(
    QWaveDecoder::WAVEHeader *self,
    const QWaveDecoder::chunk *value) {
  self->descriptor = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 11)

//  the QMetaType of QWaveDecoder::WAVEHeader, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaveDecoder_WAVEHeader() {
  return new QMetaType(QMetaType::fromType<QWaveDecoder::WAVEHeader>());
}

#endif  // QT_DEPRECATED_SINCE(6, 11)
