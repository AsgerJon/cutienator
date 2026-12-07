//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusintrospection_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusintrospection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QDBusIntrospection::Method::operator==(const Method &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDBusIntrospection6MethodeqERKS0_(
    const QDBusIntrospection::Method *self,
    const QDBusIntrospection::Method *other) {
  return self->operator==(*other);
}

//  QDBusIntrospection::Method::~Method()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection6MethodD1Ev(
    QDBusIntrospection::Method *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QDBusIntrospection::Method::Method()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Method *ritual_ZN18QDBusIntrospection6MethodC1Ev() {
  return new QDBusIntrospection::Method();
}

//  QDBusIntrospection::Method::Method(const QDBusIntrospection::Method
//      &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Method *ritual_ZN18QDBusIntrospection6MethodC1ERKS0_(
    const QDBusIntrospection::Method *other) {
  return new QDBusIntrospection::Method(*other);
}

//  reads the data member SourceLocation QDBusIntrospection::Method::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection6Method8location(
    QDBusIntrospection::Method *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Method::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Method8location(
    QDBusIntrospection::Method *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Method::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection6Method4name(
    QDBusIntrospection::Method *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusIntrospection::Method::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Method4name(
    QDBusIntrospection::Method *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member Arguments QDBusIntrospection::Method::inputArgs
extern "C" Q_DECL_EXPORT
QList<QDBusIntrospection::Argument> *ritual_get_18QDBusIntrospection6Method9inputArgs(
    QDBusIntrospection::Method *self) {
  return &self->inputArgs;
}

//  writes the data member Arguments QDBusIntrospection::Method::inputArgs
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Method9inputArgs(
    QDBusIntrospection::Method *self,
    const QList<QDBusIntrospection::Argument> *value) {
  self->inputArgs = *value;
}

//  reads the data member Arguments QDBusIntrospection::Method::outputArgs
extern "C" Q_DECL_EXPORT
QList<QDBusIntrospection::Argument> *ritual_get_18QDBusIntrospection6Method10outputArgs(
    QDBusIntrospection::Method *self) {
  return &self->outputArgs;
}

//  writes the data member Arguments QDBusIntrospection::Method::outputArgs
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Method10outputArgs(
    QDBusIntrospection::Method *self,
    const QList<QDBusIntrospection::Argument> *value) {
  self->outputArgs = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Method, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Method() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Method>());
}

#endif  // !defined(QT_NO_DBUS)
