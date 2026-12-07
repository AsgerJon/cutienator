//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qwavedecoder.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#if QT_DEPRECATED_SINCE(6, 11)
#include <QtMultimedia/qwavedecoder.h>

//  QWaveDecoder::CombinedHeader::CombinedHeader()
extern "C" Q_DECL_EXPORT
QWaveDecoder::CombinedHeader *ritual_ZN12QWaveDecoder14CombinedHeaderC1Ev() {
  return new QWaveDecoder::CombinedHeader();
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 11)

//  QWaveDecoder::CombinedHeader::~CombinedHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaveDecoder14CombinedHeaderD1Ev(
    QWaveDecoder::CombinedHeader *self) {
  delete self;
}

//  reads the data member RIFFHeader QWaveDecoder::CombinedHeader::riff
extern "C" Q_DECL_EXPORT
QWaveDecoder::RIFFHeader *ritual_get_12QWaveDecoder14CombinedHeader4riff(
    QWaveDecoder::CombinedHeader *self) {
  return &self->riff;
}

//  writes the data member RIFFHeader QWaveDecoder::CombinedHeader::riff
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder14CombinedHeader4riff(
    QWaveDecoder::CombinedHeader *self,
    const QWaveDecoder::RIFFHeader *value) {
  self->riff = *value;
}

//  reads the data member WAVEHeader QWaveDecoder::CombinedHeader::wave
extern "C" Q_DECL_EXPORT
QWaveDecoder::WAVEHeader *ritual_get_12QWaveDecoder14CombinedHeader4wave(
    QWaveDecoder::CombinedHeader *self) {
  return &self->wave;
}

//  writes the data member WAVEHeader QWaveDecoder::CombinedHeader::wave
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder14CombinedHeader4wave(
    QWaveDecoder::CombinedHeader *self,
    const QWaveDecoder::WAVEHeader *value) {
  self->wave = *value;
}

//  reads the data member DATAHeader QWaveDecoder::CombinedHeader::data
extern "C" Q_DECL_EXPORT
QWaveDecoder::DATAHeader *ritual_get_12QWaveDecoder14CombinedHeader4data(
    QWaveDecoder::CombinedHeader *self) {
  return &self->data;
}

//  writes the data member DATAHeader QWaveDecoder::CombinedHeader::data
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder14CombinedHeader4data(
    QWaveDecoder::CombinedHeader *self,
    const QWaveDecoder::DATAHeader *value) {
  self->data = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 11)

//  the QMetaType of QWaveDecoder::CombinedHeader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaveDecoder_CombinedHeader() {
  return new QMetaType(QMetaType::fromType<QWaveDecoder::CombinedHeader>());
}

#endif  // QT_DEPRECATED_SINCE(6, 11)
