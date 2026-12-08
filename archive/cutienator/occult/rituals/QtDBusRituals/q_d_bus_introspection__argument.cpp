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

//  bool QDBusIntrospection::Argument::operator==(const Argument &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDBusIntrospection8ArgumenteqERKS0_(
    const QDBusIntrospection::Argument *self,
    const QDBusIntrospection::Argument *other) {
  return self->operator==(*other);
}

//  QDBusIntrospection::Argument::~Argument()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection8ArgumentD1Ev(
    QDBusIntrospection::Argument *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>

//  QDBusIntrospection::Argument::Argument()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Argument *ritual_ZN18QDBusIntrospection8ArgumentC1Ev() {
  return new QDBusIntrospection::Argument();
}

//  QDBusIntrospection::Argument::Argument(const QDBusIntrospection::Argument
//      &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Argument *ritual_ZN18QDBusIntrospection8ArgumentC1ERKS0_(
    const QDBusIntrospection::Argument *other) {
  return new QDBusIntrospection::Argument(*other);
}

//  reads the data member SourceLocation
//      QDBusIntrospection::Argument::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection8Argument8location(
    QDBusIntrospection::Argument *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Argument::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Argument8location(
    QDBusIntrospection::Argument *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Argument::type
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection8Argument4type(
    QDBusIntrospection::Argument *self) {
  return new QString(self->type);
}

//  writes the data member QString QDBusIntrospection::Argument::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Argument4type(
    QDBusIntrospection::Argument *self,
    const QString *value) {
  self->type = *value;
}

//  reads the data member QString QDBusIntrospection::Argument::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection8Argument4name(
    QDBusIntrospection::Argument *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusIntrospection::Argument::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection8Argument4name(
    QDBusIntrospection::Argument *self,
    const QString *value) {
  self->name = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Argument, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Argument() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Argument>());
}

#endif  // !defined(QT_NO_DBUS)
