//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcontiguouscache.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcontiguouscache.h>
#include <QtCore/qmetatype.h>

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

//  the QMetaType of QContiguousCacheData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QContiguousCacheData() {
  return new QMetaType(QMetaType::fromType<QContiguousCacheData>());
}
