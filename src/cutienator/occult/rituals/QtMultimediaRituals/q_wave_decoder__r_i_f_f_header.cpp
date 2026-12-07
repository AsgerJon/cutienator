//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qwavedecoder.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#if QT_DEPRECATED_SINCE(6, 11)
#include <QtMultimedia/qwavedecoder.h>

//  QWaveDecoder::RIFFHeader::RIFFHeader()
extern "C" Q_DECL_EXPORT
QWaveDecoder::RIFFHeader *ritual_ZN12QWaveDecoder10RIFFHeaderC1Ev() {
  return new QWaveDecoder::RIFFHeader();
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 11)

//  QWaveDecoder::RIFFHeader::~RIFFHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaveDecoder10RIFFHeaderD1Ev(
    QWaveDecoder::RIFFHeader *self) {
  delete self;
}

//  reads the data member chunk QWaveDecoder::RIFFHeader::descriptor
extern "C" Q_DECL_EXPORT
QWaveDecoder::chunk *ritual_get_12QWaveDecoder10RIFFHeader10descriptor(
    QWaveDecoder::RIFFHeader *self) {
  return &self->descriptor;
}

//  writes the data member chunk QWaveDecoder::RIFFHeader::descriptor
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder10RIFFHeader10descriptor(
    QWaveDecoder::RIFFHeader *self,
    const QWaveDecoder::chunk *value) {
  self->descriptor = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 11)

//  the QMetaType of QWaveDecoder::RIFFHeader, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaveDecoder_RIFFHeader() {
  return new QMetaType(QMetaType::fromType<QWaveDecoder::RIFFHeader>());
}

#endif  // QT_DEPRECATED_SINCE(6, 11)
