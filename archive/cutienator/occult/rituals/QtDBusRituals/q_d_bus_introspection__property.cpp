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

//  bool QDBusIntrospection::Property::operator==(const Property &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDBusIntrospection8PropertyeqERKS0_(
    const QDBusIntrospection::Property *self,
    const QDBusIntrospection::Property *other) {
  return self->operator==(*other);
}

//  QDBusIntrospection::Property::~Property()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection8PropertyD1Ev(
    QDBusIntrospection::Property *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>

//  QDBusIntrospection::Property::Property()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Property *ritual_ZN18QDBusIntrospection8PropertyC1Ev() {
  return new QDBusIntrospection::Property();
}

//  QDBusIntrospection::Property::Property(const QDBusIntrospection::Property
//      &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Property *ritual_ZN18QDBusIntrospection8PropertyC1ERKS0_(
    const QDBusIntrospection::Property *other) {
  return new QDBusIntrospection::Property(*other);
}

//  reads the data member SourceLocation
//      QDBusIntrospection::Property::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection8Property8location(
    QDBusIntrospection::Property *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Property::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Property8location(
    QDBusIntrospection::Property *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Property::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection8Property4name(
    QDBusIntrospection::Property *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusIntrospection::Property::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Property4name(
    QDBusIntrospection::Property *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QDBusIntrospection::Property::type
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection8Property4type(
    QDBusIntrospection::Property *self) {
  return new QString(self->type);
}

//  writes the data member QString QDBusIntrospection::Property::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Property4type(
    QDBusIntrospection::Property *self,
    const QString *value) {
  self->type = *value;
}

//  reads the data member Access QDBusIntrospection::Property::access
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Property::Access ritual_get_18QDBusIntrospection8Property6access(
    QDBusIntrospection::Property *self) {
  return self->access;
}

//  writes the data member Access QDBusIntrospection::Property::access
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Property6access(
    QDBusIntrospection::Property *self,
    QDBusIntrospection::Property::Access value) {
  self->access = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Property, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Property() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Property>());
}

#endif  // !defined(QT_NO_DBUS)
