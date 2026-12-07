//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QDBusConnectionPrivate::ArgMatchRules::operator==(const
//      ArgMatchRules &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QDBusConnectionPrivate13ArgMatchRuleseqERKS0_(
    const QDBusConnectionPrivate::ArgMatchRules *self,
    const QDBusConnectionPrivate::ArgMatchRules *other) {
  return self->operator==(*other);
}

//  QDBusConnectionPrivate::ArgMatchRules::~ArgMatchRules()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusConnectionPrivate13ArgMatchRulesD1Ev(
    QDBusConnectionPrivate::ArgMatchRules *self) {
  delete self;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QDBusConnectionPrivate::ArgMatchRules::ArgMatchRules()
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::ArgMatchRules *ritual_ZN22QDBusConnectionPrivate13ArgMatchRulesC1Ev() {
  return new QDBusConnectionPrivate::ArgMatchRules();
}

//  QDBusConnectionPrivate::ArgMatchRules::ArgMatchRules(const
//      QDBusConnectionPrivate::ArgMatchRules &other)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::ArgMatchRules *ritual_ZN22QDBusConnectionPrivate13ArgMatchRulesC1ERKS0_(
    const QDBusConnectionPrivate::ArgMatchRules *other) {
  return new QDBusConnectionPrivate::ArgMatchRules(*other);
}

//  reads the data member QStringList
//      QDBusConnectionPrivate::ArgMatchRules::args
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_22QDBusConnectionPrivate13ArgMatchRules4args(
    QDBusConnectionPrivate::ArgMatchRules *self) {
  return &self->args;
}

//  writes the data member QStringList
//      QDBusConnectionPrivate::ArgMatchRules::args
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate13ArgMatchRules4args(
    QDBusConnectionPrivate::ArgMatchRules *self,
    const QList<QString> *value) {
  self->args = *value;
}

//  reads the data member QString
//      QDBusConnectionPrivate::ArgMatchRules::arg0namespace
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate13ArgMatchRules13arg0namespace(
    QDBusConnectionPrivate::ArgMatchRules *self) {
  return new QString(self->arg0namespace);
}

//  writes the data member QString
//      QDBusConnectionPrivate::ArgMatchRules::arg0namespace
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate13ArgMatchRules13arg0namespace(
    QDBusConnectionPrivate::ArgMatchRules *self,
    const QString *value) {
  self->arg0namespace = *value;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  the QMetaType of QDBusConnectionPrivate::ArgMatchRules, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusConnectionPrivate_ArgMatchRules() {
  return new QMetaType(QMetaType::fromType<QDBusConnectionPrivate::ArgMatchRules>());
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)
