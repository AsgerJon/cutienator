//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlmetatype_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlmetatype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QQmlListMetaTypeInterface::QQmlListMetaTypeInterface(QByteArray name,
//      const QtPrivate::QMetaTypeInterface *valueType)
extern "C" Q_DECL_EXPORT
QQmlListMetaTypeInterface *ritual_ZN25QQmlListMetaTypeInterfaceC1E10QByteArrayPKN9QtPrivate18QMetaTypeInterfaceE(
    const QByteArray *name,
    const QtPrivate::QMetaTypeInterface *valueType) {
  return new QQmlListMetaTypeInterface(*name, valueType);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QQmlListMetaTypeInterface::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_25QQmlListMetaTypeInterface4name(
    QQmlListMetaTypeInterface *self) {
  return &self->name;
}

//  writes the data member QByteArray QQmlListMetaTypeInterface::name
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlListMetaTypeInterface4name(
    QQmlListMetaTypeInterface *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member const QtPrivate::QMetaTypeInterface *
//      QQmlListMetaTypeInterface::valueType
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_get_25QQmlListMetaTypeInterface9valueType(
    QQmlListMetaTypeInterface *self) {
  return self->valueType;
}

//  writes the data member const QtPrivate::QMetaTypeInterface *
//      QQmlListMetaTypeInterface::valueType
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlListMetaTypeInterface9valueType(
    QQmlListMetaTypeInterface *self,
    const QtPrivate::QMetaTypeInterface *value) {
  self->valueType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlListMetaTypeInterface, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlListMetaTypeInterface() {
  return new QMetaType(QMetaType::fromType<QQmlListMetaTypeInterface>());
}
