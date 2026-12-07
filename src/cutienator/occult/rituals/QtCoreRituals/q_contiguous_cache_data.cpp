//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcontiguouscache.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcontiguouscache.h>

//  QContiguousCacheData *QContiguousCacheData::allocateData(qsizetype size,
//      qsizetype alignment)
extern "C" Q_DECL_EXPORT
QContiguousCacheData *ritual_ZN20QContiguousCacheData12allocateDataExx(
    qsizetype size,
    qsizetype alignment) {
  return QContiguousCacheData::allocateData(size, alignment);
}

//  void QContiguousCacheData::freeData(QContiguousCacheData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QContiguousCacheData8freeDataEPS_(
    QContiguousCacheData *data) {
  QContiguousCacheData::freeData(data);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QContiguousCacheData::QContiguousCacheData()
extern "C" Q_DECL_EXPORT
QContiguousCacheData *ritual_ZN20QContiguousCacheDataC1Ev() {
  return new QContiguousCacheData();
}

//  reads the data member qsizetype QContiguousCacheData::alloc
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QContiguousCacheData5alloc(
    QContiguousCacheData *self) {
  return self->alloc;
}

//  writes the data member qsizetype QContiguousCacheData::alloc
extern "C" Q_DECL_EXPORT
void ritual_set_20QContiguousCacheData5alloc(
    QContiguousCacheData *self,
    qsizetype value) {
  self->alloc = value;
}

//  reads the data member qsizetype QContiguousCacheData::count
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QContiguousCacheData5count(
    QContiguousCacheData *self) {
  return self->count;
}

//  writes the data member qsizetype QContiguousCacheData::count
extern "C" Q_DECL_EXPORT
void ritual_set_20QContiguousCacheData5count(
    QContiguousCacheData *self,
    qsizetype value) {
  self->count = value;
}

//  reads the data member qsizetype QContiguousCacheData::start
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QContiguousCacheData5start(
    QContiguousCacheData *self) {
  return self->start;
}

//  writes the data member qsizetype QContiguousCacheData::start
extern "C" Q_DECL_EXPORT
void ritual_set_20QContiguousCacheData5start(
    QContiguousCacheData *self,
    qsizetype value) {
  self->start = value;
}

//  reads the data member qsizetype QContiguousCacheData::offset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QContiguousCacheData6offset(
    QContiguousCacheData *self) {
  return self->offset;
}

//  writes the data member qsizetype QContiguousCacheData::offset
extern "C" Q_DECL_EXPORT
void ritual_set_20QContiguousCacheData6offset(
    QContiguousCacheData *self,
    qsizetype value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QContiguousCacheData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QContiguousCacheData() {
  return new QMetaType(QMetaType::fromType<QContiguousCacheData>());
}
