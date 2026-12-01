//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertycache_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlpropertycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlMetaObjectPointer::SharedHolder::SharedHolder(QMetaObject *shared)
extern "C" Q_DECL_EXPORT
QQmlMetaObjectPointer::SharedHolder *ritual_ZN21QQmlMetaObjectPointer12SharedHolderC1EP11QMetaObject(
    QMetaObject *shared) {
  return new QQmlMetaObjectPointer::SharedHolder(shared);
}

//  QQmlMetaObjectPointer::SharedHolder::~SharedHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMetaObjectPointer12SharedHolderD1Ev(
    QQmlMetaObjectPointer::SharedHolder *self) {
  delete self;
}

//  reads the data member QMetaObject *
//      QQmlMetaObjectPointer::SharedHolder::metaObject
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_get_21QQmlMetaObjectPointer12SharedHolder10metaObject(
    QQmlMetaObjectPointer::SharedHolder *self) {
  return self->metaObject;
}

//  writes the data member QMetaObject *
//      QQmlMetaObjectPointer::SharedHolder::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlMetaObjectPointer12SharedHolder10metaObject(
    QQmlMetaObjectPointer::SharedHolder *self,
    QMetaObject *value) {
  self->metaObject = value;
}
