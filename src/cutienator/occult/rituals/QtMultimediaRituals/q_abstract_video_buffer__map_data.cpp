//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qabstractvideobuffer.h, Qt 6.12.0. Changes made here are
//  lost.
//  Edited by hand on 2026-12-26 (the ledger's P345): ritual_cute_map_data_read
//  and _write.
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

//  The three data members of QAbstractVideoBuffer::MapData that are arrays of
//  four, which RitualGenerator writes nothing for: read and written one place
//  at a time. 0 is 'bytesPerLine', 1 'dataSize', 2 'data', as an address. By
//  hand on 2026-12-26 (the ledger's P345).
extern "C" Q_DECL_EXPORT
long long ritual_cute_map_data_read(
    const QAbstractVideoBuffer::MapData *self,
    int member,
    int plane) {
  if (member == 0)
    return self->bytesPerLine[plane];
  if (member == 1)
    return self->dataSize[plane];
  return static_cast<long long>(reinterpret_cast<qintptr>(self->data[plane]));
}

extern "C" Q_DECL_EXPORT
void ritual_cute_map_data_write(
    QAbstractVideoBuffer::MapData *self,
    int member,
    int plane,
    long long value) {
  if (member == 0)
    self->bytesPerLine[plane] = static_cast<int>(value);
  else if (member == 1)
    self->dataSize[plane] = static_cast<int>(value);
  else
    self->data[plane] = reinterpret_cast<uchar *>(static_cast<qintptr>(value));
}
