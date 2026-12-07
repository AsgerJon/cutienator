//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlopenmetaobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlopenmetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QQmlOpenMetaObjectType::QQmlOpenMetaObjectType(const QMetaObject *base)
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObjectType *ritual_ZN22QQmlOpenMetaObjectTypeC1EPK11QMetaObject(
    const QMetaObject *base) {
  return new QQmlOpenMetaObjectType(base);
}

//  QQmlOpenMetaObjectType::~QQmlOpenMetaObjectType()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlOpenMetaObjectTypeD1Ev(QQmlOpenMetaObjectType *self) {
  delete self;
}

//  void QQmlOpenMetaObjectType::createProperties(const QList<QByteArray>
//      &names)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlOpenMetaObjectType16createPropertiesERK5QListI10QByteArrayE(
    QQmlOpenMetaObjectType *self,
    const QList<QByteArray> *names) {
  self->createProperties(*names);
}

//  int QQmlOpenMetaObjectType::createProperty(const QByteArray &name)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQmlOpenMetaObjectType14createPropertyERK10QByteArray(
    QQmlOpenMetaObjectType *self,
    const QByteArray *name) {
  return self->createProperty(*name);
}

//  int QQmlOpenMetaObjectType::propertyOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQmlOpenMetaObjectType14propertyOffsetEv(
    const QQmlOpenMetaObjectType *self) {
  return self->propertyOffset();
}

//  int QQmlOpenMetaObjectType::signalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQmlOpenMetaObjectType12signalOffsetEv(
    const QQmlOpenMetaObjectType *self) {
  return self->signalOffset();
}

//  int QQmlOpenMetaObjectType::propertyCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQmlOpenMetaObjectType13propertyCountEv(
    const QQmlOpenMetaObjectType *self) {
  return self->propertyCount();
}

//  QByteArray QQmlOpenMetaObjectType::propertyName(int a0) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK22QQmlOpenMetaObjectType12propertyNameEi(
    const QQmlOpenMetaObjectType *self,
    int a0) {
  return new QByteArray(self->propertyName(a0));
}

//  QQmlPropertyCache::Ptr QQmlOpenMetaObjectType::cache() const
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::Ptr *ritual_ZNK22QQmlOpenMetaObjectType5cacheEv(
    const QQmlOpenMetaObjectType *self) {
  return new QQmlPropertyCache::Ptr(self->cache());
}

//  void QQmlOpenMetaObjectType::propertyCreated(int a0, QMetaPropertyBuilder
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlOpenMetaObjectType15propertyCreatedEiR20QMetaPropertyBuilder(
    QQmlOpenMetaObjectType *self,
    int a0,
    QMetaPropertyBuilder *a1) {
  self->propertyCreated(a0, *a1);
}

//  a QQmlPropertyCache::Ptr a ritual of QQmlOpenMetaObjectType gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlOpenMetaObjectType__QQmlPropertyCache_Ptr(
    QQmlPropertyCache::Ptr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlOpenMetaObjectTypePrivate *
//      QQmlOpenMetaObjectType::d
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObjectTypePrivate *ritual_get_22QQmlOpenMetaObjectType1d(
    QQmlOpenMetaObjectType *self) {
  return self->d;
}

//  writes the data member QQmlOpenMetaObjectTypePrivate *
//      QQmlOpenMetaObjectType::d
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlOpenMetaObjectType1d(
    QQmlOpenMetaObjectType *self,
    QQmlOpenMetaObjectTypePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlOpenMetaObjectType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlOpenMetaObjectType() {
  return new QMetaType(QMetaType::fromType<QQmlOpenMetaObjectType>());
}
