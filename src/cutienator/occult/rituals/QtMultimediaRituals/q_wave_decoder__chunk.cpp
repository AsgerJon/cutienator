//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qwavedecoder.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#if QT_DEPRECATED_SINCE(6, 11)
#include <QtMultimedia/qwavedecoder.h>

//  QWaveDecoder::chunk::chunk()
extern "C" Q_DECL_EXPORT
QWaveDecoder::chunk *ritual_ZN12QWaveDecoder5chunkC1Ev() {
  return new QWaveDecoder::chunk();
}

//  reads the data member quint32 QWaveDecoder::chunk::size
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QWaveDecoder5chunk4size(QWaveDecoder::chunk *self) {
  return self->size;
}

//  writes the data member quint32 QWaveDecoder::chunk::size
extern "C" Q_DECL_EXPORT
void ritual_set_12QWaveDecoder5chunk4size(
    QWaveDecoder::chunk *self,
    quint32 value) {
  self->size = value;
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 11)

//  QWaveDecoder::chunk::~chunk()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaveDecoder5chunkD1Ev(QWaveDecoder::chunk *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 11)

//  the QMetaType of QWaveDecoder::chunk, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaveDecoder_chunk() {
  return new QMetaType(QMetaType::fromType<QWaveDecoder::chunk>());
}

#endif  // QT_DEPRECATED_SINCE(6, 11)
