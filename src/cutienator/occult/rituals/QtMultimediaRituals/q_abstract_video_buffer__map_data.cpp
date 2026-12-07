//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qabstractvideobuffer.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtMultimedia/qabstractvideobuffer.h>

//  QAbstractVideoBuffer::MapData::~MapData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractVideoBuffer7MapDataD1Ev(
    QAbstractVideoBuffer::MapData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractVideoBuffer::MapData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractVideoBuffer_MapData() {
  return new QMetaType(QMetaType::fromType<QAbstractVideoBuffer::MapData>());
}
