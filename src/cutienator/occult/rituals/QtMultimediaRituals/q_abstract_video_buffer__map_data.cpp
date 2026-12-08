//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qabstractvideobuffer.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtMultimedia/qabstractvideobuffer.h>
#include <QtCore/qmetatype.h>

//  QAbstractVideoBuffer::MapData::MapData()
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer::MapData *ritual_ZN20QAbstractVideoBuffer7MapDataC1Ev() {
  return new QAbstractVideoBuffer::MapData();
}

//  QAbstractVideoBuffer::MapData::MapData(const
//      QAbstractVideoBuffer::MapData &other)
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer::MapData *ritual_ZN20QAbstractVideoBuffer7MapDataC1ERKS0_(
    const QAbstractVideoBuffer::MapData *other) {
  return new QAbstractVideoBuffer::MapData(*other);
}

//  QAbstractVideoBuffer::MapData::~MapData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractVideoBuffer7MapDataD1Ev(
    QAbstractVideoBuffer::MapData *self) {
  delete self;
}

//  reads the data member int QAbstractVideoBuffer::MapData::planeCount
extern "C" Q_DECL_EXPORT
int ritual_get_20QAbstractVideoBuffer7MapData10planeCount(
    QAbstractVideoBuffer::MapData *self) {
  return self->planeCount;
}

//  writes the data member int QAbstractVideoBuffer::MapData::planeCount
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractVideoBuffer7MapData10planeCount(
    QAbstractVideoBuffer::MapData *self,
    int value) {
  self->planeCount = value;
}

//  the QMetaType of QAbstractVideoBuffer::MapData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractVideoBuffer_MapData() {
  return new QMetaType(QMetaType::fromType<QAbstractVideoBuffer::MapData>());
}
