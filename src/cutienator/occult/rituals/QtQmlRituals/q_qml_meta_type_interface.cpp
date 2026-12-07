//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlmetatype_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlmetatype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QQmlMetaTypeInterface::QQmlMetaTypeInterface(QByteArray name)
extern "C" Q_DECL_EXPORT
QQmlMetaTypeInterface *ritual_ZN21QQmlMetaTypeInterfaceC1E10QByteArray(
    const QByteArray *name) {
  return new QQmlMetaTypeInterface(*name);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QQmlMetaTypeInterface::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QQmlMetaTypeInterface4name(
    QQmlMetaTypeInterface *self) {
  return &self->name;
}

//  writes the data member QByteArray QQmlMetaTypeInterface::name
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlMetaTypeInterface4name(
    QQmlMetaTypeInterface *self,
    const QByteArray *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlMetaTypeInterface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlMetaTypeInterface() {
  return new QMetaType(QMetaType::fromType<QQmlMetaTypeInterface>());
}
