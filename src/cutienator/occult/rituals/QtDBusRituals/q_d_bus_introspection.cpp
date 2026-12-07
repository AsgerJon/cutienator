//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusintrospection_p.h, Qt 6.12.0. Changes
//  made here are lost.
//  Edited by hand on 2026-12-07: 'ritual_meta_type_QDBusIntrospection' taken
//  out, which the finishing class run of 2026-12-07 added (MetaTypeExpert):
//  the linker refuses the QMetaType Qt's template 'QMetaType::fromType'
//  makes of QDBusIntrospection, as it needs
//  'QDBusIntrospection::QDBusIntrospection()', which no library of Qt
//  offers, and refuses it at no ritual alone, so Summon left the whole file
//  out. A retake adds it again; take it out again by hand.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusintrospection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/QString>

//  Interface QDBusIntrospection::parseInterface(const QString &xml,
//      DiagnosticsReporter *reporter)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Interface *ritual_ZN18QDBusIntrospection14parseInterfaceERK7QStringPNS_19DiagnosticsReporterE(
    const QString *xml,
    QDBusIntrospection::DiagnosticsReporter *reporter) {
  return new QDBusIntrospection::Interface(
      QDBusIntrospection::parseInterface(
          *xml,
          reporter));
}

//  Interfaces QDBusIntrospection::parseInterfaces(const QString &xml,
//      DiagnosticsReporter *reporter)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Interfaces *ritual_ZN18QDBusIntrospection15parseInterfacesERK7QStringPNS_19DiagnosticsReporterE(
    const QString *xml,
    QDBusIntrospection::DiagnosticsReporter *reporter) {
  return new QDBusIntrospection::Interfaces(
      QDBusIntrospection::parseInterfaces(
          *xml,
          reporter));
}

//  Object QDBusIntrospection::parseObject(const QString &xml, const QString
//      &service, const QString &path, DiagnosticsReporter *reporter)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Object *ritual_ZN18QDBusIntrospection11parseObjectERK7QStringS2_S2_PNS_19DiagnosticsReporterE(
    const QString *xml,
    const QString *service,
    const QString *path,
    QDBusIntrospection::DiagnosticsReporter *reporter) {
  return new QDBusIntrospection::Object(
      QDBusIntrospection::parseObject(
          *xml,
          *service,
          *path,
          reporter));
}

//  QDBusIntrospection::~QDBusIntrospection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospectionD1Ev(QDBusIntrospection *self) {
  delete self;
}

//  a QDBusIntrospection::Interfaces a ritual of QDBusIntrospection gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDBusIntrospection__QDBusIntrospection_Interfaces(
    QDBusIntrospection::Interfaces *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusIntrospection::QDBusIntrospection(const QDBusIntrospection &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection *ritual_ZN18QDBusIntrospectionC1ERKS_(
    const QDBusIntrospection *other) {
  return new QDBusIntrospection(*other);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

#endif  // !defined(QT_NO_DBUS)
