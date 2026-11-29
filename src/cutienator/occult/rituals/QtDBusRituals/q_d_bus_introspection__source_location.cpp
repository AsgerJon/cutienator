//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusintrospection_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/6.12.0/QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/6.12.0/QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/6.12.0/QtDBus/private/qdbusintrospection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDBusIntrospection::SourceLocation::~SourceLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection14SourceLocationD1Ev(
    QDBusIntrospection::SourceLocation *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusIntrospection::SourceLocation::SourceLocation()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_ZN18QDBusIntrospection14SourceLocationC1Ev() {
  return new QDBusIntrospection::SourceLocation();
}

//  QDBusIntrospection::SourceLocation::SourceLocation(const
//      QDBusIntrospection::SourceLocation &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_ZN18QDBusIntrospection14SourceLocationC1ERKS0_(
    const QDBusIntrospection::SourceLocation *other) {
  return new QDBusIntrospection::SourceLocation(*other);
}

//  reads the data member qint64
//      QDBusIntrospection::SourceLocation::lineNumber
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QDBusIntrospection14SourceLocation10lineNumber(
    QDBusIntrospection::SourceLocation *self) {
  return self->lineNumber;
}

//  writes the data member qint64
//      QDBusIntrospection::SourceLocation::lineNumber
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection14SourceLocation10lineNumber(
    QDBusIntrospection::SourceLocation *self,
    qint64 value) {
  self->lineNumber = value;
}

//  reads the data member qint64
//      QDBusIntrospection::SourceLocation::columnNumber
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QDBusIntrospection14SourceLocation12columnNumber(
    QDBusIntrospection::SourceLocation *self) {
  return self->columnNumber;
}

//  writes the data member qint64
//      QDBusIntrospection::SourceLocation::columnNumber
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection14SourceLocation12columnNumber(
    QDBusIntrospection::SourceLocation *self,
    qint64 value) {
  self->columnNumber = value;
}

#endif  // !defined(QT_NO_DBUS)
