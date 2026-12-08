//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlproxymetaobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlproxymetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlProxyMetaObject::ProxyData::~ProxyData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProxyMetaObject9ProxyDataD1Ev(
    QQmlProxyMetaObject::ProxyData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlProxyMetaObject::ProxyData::ProxyData()
extern "C" Q_DECL_EXPORT
QQmlProxyMetaObject::ProxyData *ritual_ZN19QQmlProxyMetaObject9ProxyDataC1Ev() {
  return new QQmlProxyMetaObject::ProxyData();
}

//  QQmlProxyMetaObject::ProxyData::ProxyData(const
//      QQmlProxyMetaObject::ProxyData &other)
extern "C" Q_DECL_EXPORT
QQmlProxyMetaObject::ProxyData *ritual_ZN19QQmlProxyMetaObject9ProxyDataC1ERKS0_(
    const QQmlProxyMetaObject::ProxyData *other) {
  return new QQmlProxyMetaObject::ProxyData(*other);
}

//  reads the data member QMetaObject *
//      QQmlProxyMetaObject::ProxyData::metaObject
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_get_19QQmlProxyMetaObject9ProxyData10metaObject(
    QQmlProxyMetaObject::ProxyData *self) {
  return self->metaObject;
}

//  writes the data member QMetaObject *
//      QQmlProxyMetaObject::ProxyData::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject9ProxyData10metaObject(
    QQmlProxyMetaObject::ProxyData *self,
    QMetaObject *value) {
  self->metaObject = value;
}

//  reads the data member CreateFunc
//      QQmlProxyMetaObject::ProxyData::createFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_19QQmlProxyMetaObject9ProxyData10createFunc(
    QQmlProxyMetaObject::ProxyData *self) {
  return reinterpret_cast<void *>(self->createFunc);
}

//  writes the data member CreateFunc
//      QQmlProxyMetaObject::ProxyData::createFunc
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject9ProxyData10createFunc(
    QQmlProxyMetaObject::ProxyData *self,
    void *value) {
  self->createFunc = reinterpret_cast<QQmlProxyMetaObject::ProxyData::CreateFunc>(value);
}

//  reads the data member int QQmlProxyMetaObject::ProxyData::propertyOffset
extern "C" Q_DECL_EXPORT
int ritual_get_19QQmlProxyMetaObject9ProxyData14propertyOffset(
    QQmlProxyMetaObject::ProxyData *self) {
  return self->propertyOffset;
}

//  writes the data member int QQmlProxyMetaObject::ProxyData::propertyOffset
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject9ProxyData14propertyOffset(
    QQmlProxyMetaObject::ProxyData *self,
    int value) {
  self->propertyOffset = value;
}

//  reads the data member int QQmlProxyMetaObject::ProxyData::methodOffset
extern "C" Q_DECL_EXPORT
int ritual_get_19QQmlProxyMetaObject9ProxyData12methodOffset(
    QQmlProxyMetaObject::ProxyData *self) {
  return self->methodOffset;
}

//  writes the data member int QQmlProxyMetaObject::ProxyData::methodOffset
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject9ProxyData12methodOffset(
    QQmlProxyMetaObject::ProxyData *self,
    int value) {
  self->methodOffset = value;
}

//  QList<QQmlProxyMetaObject::ProxyData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlProxyMetaObject::ProxyData> *ritual_list_make_QQmlProxyMetaObject__ProxyData() {
  return new QList<QQmlProxyMetaObject::ProxyData>();
}

//  void QList<QQmlProxyMetaObject::ProxyData>::append(const
//      QQmlProxyMetaObject::ProxyData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlProxyMetaObject__ProxyData(
    QList<QQmlProxyMetaObject::ProxyData> *self,
    const QQmlProxyMetaObject::ProxyData *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlProxyMetaObject::ProxyData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlProxyMetaObject__ProxyData(
    const QList<QQmlProxyMetaObject::ProxyData> *self) {
  return self->size();
}

//  const QQmlProxyMetaObject::ProxyData
//      &QList<QQmlProxyMetaObject::ProxyData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlProxyMetaObject::ProxyData *ritual_list_at_QQmlProxyMetaObject__ProxyData(
    const QList<QQmlProxyMetaObject::ProxyData> *self,
    long long index) {
  return new QQmlProxyMetaObject::ProxyData(self->at(index));
}

//  QList<QQmlProxyMetaObject::ProxyData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlProxyMetaObject__ProxyData(
    QList<QQmlProxyMetaObject::ProxyData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlProxyMetaObject::ProxyData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlProxyMetaObject_ProxyData() {
  return new QMetaType(QMetaType::fromType<QQmlProxyMetaObject::ProxyData>());
}

//  the QMetaType of QList<QQmlProxyMetaObject::ProxyData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlProxyMetaObject__ProxyData() {
  return new QMetaType(QMetaType::fromType<QList<QQmlProxyMetaObject::ProxyData>>());
}

//  the QMetaSequence of QList<QQmlProxyMetaObject::ProxyData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlProxyMetaObject__ProxyData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlProxyMetaObject::ProxyData>>());
}
