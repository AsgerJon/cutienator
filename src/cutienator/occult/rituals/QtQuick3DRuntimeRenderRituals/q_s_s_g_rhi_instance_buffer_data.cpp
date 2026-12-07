//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiInstanceBufferData::~QSSGRhiInstanceBufferData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRhiInstanceBufferDataD1Ev(
    QSSGRhiInstanceBufferData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QSSGRhiInstanceBufferData::QSSGRhiInstanceBufferData()
extern "C" Q_DECL_EXPORT
QSSGRhiInstanceBufferData *ritual_ZN25QSSGRhiInstanceBufferDataC1Ev() {
  return new QSSGRhiInstanceBufferData();
}

//  QSSGRhiInstanceBufferData::QSSGRhiInstanceBufferData(const
//      QSSGRhiInstanceBufferData &other)
extern "C" Q_DECL_EXPORT
QSSGRhiInstanceBufferData *ritual_ZN25QSSGRhiInstanceBufferDataC1ERKS_(
    const QSSGRhiInstanceBufferData *other) {
  return new QSSGRhiInstanceBufferData(*other);
}

//  reads the data member QRhiBuffer * QSSGRhiInstanceBufferData::buffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_25QSSGRhiInstanceBufferData6buffer(
    QSSGRhiInstanceBufferData *self) {
  return self->buffer;
}

//  writes the data member QRhiBuffer * QSSGRhiInstanceBufferData::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData6buffer(
    QSSGRhiInstanceBufferData *self,
    QRhiBuffer *value) {
  self->buffer = value;
}

//  reads the data member QByteArray QSSGRhiInstanceBufferData::sortedData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_25QSSGRhiInstanceBufferData10sortedData(
    QSSGRhiInstanceBufferData *self) {
  return &self->sortedData;
}

//  writes the data member QByteArray QSSGRhiInstanceBufferData::sortedData
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData10sortedData(
    QSSGRhiInstanceBufferData *self,
    const QByteArray *value) {
  self->sortedData = *value;
}

//  reads the data member QList<QSSGRhiSortData>
//      QSSGRhiInstanceBufferData::sortData
extern "C" Q_DECL_EXPORT
QList<QSSGRhiSortData> *ritual_get_25QSSGRhiInstanceBufferData8sortData(
    QSSGRhiInstanceBufferData *self) {
  return &self->sortData;
}

//  writes the data member QList<QSSGRhiSortData>
//      QSSGRhiInstanceBufferData::sortData
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData8sortData(
    QSSGRhiInstanceBufferData *self,
    const QList<QSSGRhiSortData> *value) {
  self->sortData = *value;
}

//  reads the data member QVector3D
//      QSSGRhiInstanceBufferData::sortedCameraDirection
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRhiInstanceBufferData21sortedCameraDirection(
    QSSGRhiInstanceBufferData *self) {
  return &self->sortedCameraDirection;
}

//  writes the data member QVector3D
//      QSSGRhiInstanceBufferData::sortedCameraDirection
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData21sortedCameraDirection(
    QSSGRhiInstanceBufferData *self,
    const QVector3D *value) {
  self->sortedCameraDirection = *value;
}

//  reads the data member QVector3D QSSGRhiInstanceBufferData::cameraPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRhiInstanceBufferData14cameraPosition(
    QSSGRhiInstanceBufferData *self) {
  return &self->cameraPosition;
}

//  writes the data member QVector3D
//      QSSGRhiInstanceBufferData::cameraPosition
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData14cameraPosition(
    QSSGRhiInstanceBufferData *self,
    const QVector3D *value) {
  self->cameraPosition = *value;
}

//  reads the data member QByteArray QSSGRhiInstanceBufferData::lodData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_25QSSGRhiInstanceBufferData7lodData(
    QSSGRhiInstanceBufferData *self) {
  return &self->lodData;
}

//  writes the data member QByteArray QSSGRhiInstanceBufferData::lodData
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData7lodData(
    QSSGRhiInstanceBufferData *self,
    const QByteArray *value) {
  self->lodData = *value;
}

//  reads the data member int QSSGRhiInstanceBufferData::serial
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRhiInstanceBufferData6serial(
    QSSGRhiInstanceBufferData *self) {
  return self->serial;
}

//  writes the data member int QSSGRhiInstanceBufferData::serial
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData6serial(
    QSSGRhiInstanceBufferData *self,
    int value) {
  self->serial = value;
}

//  reads the data member bool QSSGRhiInstanceBufferData::owned
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRhiInstanceBufferData5owned(
    QSSGRhiInstanceBufferData *self) {
  return self->owned;
}

//  writes the data member bool QSSGRhiInstanceBufferData::owned
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData5owned(
    QSSGRhiInstanceBufferData *self,
    bool value) {
  self->owned = value;
}

//  reads the data member bool QSSGRhiInstanceBufferData::sorting
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRhiInstanceBufferData7sorting(
    QSSGRhiInstanceBufferData *self) {
  return self->sorting;
}

//  writes the data member bool QSSGRhiInstanceBufferData::sorting
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiInstanceBufferData7sorting(
    QSSGRhiInstanceBufferData *self,
    bool value) {
  self->sorting = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>:
//      QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>()
extern "C" Q_DECL_EXPORT
QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *ritual_map_make_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData() {
  return new QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>();
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>: insert(const
//      Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self,
    QSSGRenderInstanceTable *key,
    const QSSGRhiInstanceBufferData *value) {
  self->insert(key, *value);
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    const QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self) {
  return self->size();
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QSSGRenderInstanceTable *ritual_map_key_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    const QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>: the value at
//      a place
extern "C" Q_DECL_EXPORT
QSSGRhiInstanceBufferData *ritual_map_value_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    const QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self,
    long long index) {
  return new QSSGRhiInstanceBufferData(*std::next(self->constBegin(), index));
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    const QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self,
    QSSGRenderInstanceTable *key) {
  return self->contains(key);
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>: value(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
QSSGRhiInstanceBufferData *ritual_map_get_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    const QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self,
    QSSGRenderInstanceTable *key) {
  return new QSSGRhiInstanceBufferData(self->value(key));
}

//  QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData(
    QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiInstanceBufferData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiInstanceBufferData() {
  return new QMetaType(QMetaType::fromType<QSSGRhiInstanceBufferData>());
}

//  the QMetaType of QHash<QSSGRenderInstanceTable *,
//      QSSGRhiInstanceBufferData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData() {
  return new QMetaType(QMetaType::fromType<QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>>());
}

//  the QMetaAssociation of QHash<QSSGRenderInstanceTable *,
//      QSSGRhiInstanceBufferData>, as QMetaAssociation::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>>());
}
