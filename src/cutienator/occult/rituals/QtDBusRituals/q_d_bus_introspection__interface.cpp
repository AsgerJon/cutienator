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

//  bool QDBusIntrospection::Interface::operator==(const Interface &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDBusIntrospection9InterfaceeqERKS0_(
    const QDBusIntrospection::Interface *self,
    const QDBusIntrospection::Interface *other) {
  return self->operator==(*other);
}

//  QDBusIntrospection::Interface::~Interface()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection9InterfaceD1Ev(
    QDBusIntrospection::Interface *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>

//  QDBusIntrospection::Interface::Interface()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Interface *ritual_ZN18QDBusIntrospection9InterfaceC1Ev() {
  return new QDBusIntrospection::Interface();
}

//  QDBusIntrospection::Interface::Interface(const
//      QDBusIntrospection::Interface &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Interface *ritual_ZN18QDBusIntrospection9InterfaceC1ERKS0_(
    const QDBusIntrospection::Interface *other) {
  return new QDBusIntrospection::Interface(*other);
}

//  reads the data member SourceLocation
//      QDBusIntrospection::Interface::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection9Interface8location(
    QDBusIntrospection::Interface *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Interface::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection9Interface8location(
    QDBusIntrospection::Interface *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Interface::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection9Interface4name(
    QDBusIntrospection::Interface *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusIntrospection::Interface::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection9Interface4name(
    QDBusIntrospection::Interface *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString
//      QDBusIntrospection::Interface::introspection
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection9Interface13introspection(
    QDBusIntrospection::Interface *self) {
  return new QString(self->introspection);
}

//  writes the data member QString
//      QDBusIntrospection::Interface::introspection
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection9Interface13introspection(
    QDBusIntrospection::Interface *self,
    const QString *value) {
  self->introspection = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Interface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Interface() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Interface>());
}

#endif  // !defined(QT_NO_DBUS)
