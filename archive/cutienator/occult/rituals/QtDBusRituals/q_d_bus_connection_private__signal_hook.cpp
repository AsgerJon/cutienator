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

//  QDBusConnectionPrivate::SignalHook::SignalHook()
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::SignalHook *ritual_ZN22QDBusConnectionPrivate10SignalHookC1Ev() {
  return new QDBusConnectionPrivate::SignalHook();
}

//  QDBusConnectionPrivate::SignalHook::~SignalHook()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusConnectionPrivate10SignalHookD1Ev(
    QDBusConnectionPrivate::SignalHook *self) {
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
#include <QtCore/qmetatype.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QDBusConnectionPrivate::SignalHook::SignalHook(const
//      QDBusConnectionPrivate::SignalHook &other)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::SignalHook *ritual_ZN22QDBusConnectionPrivate10SignalHookC1ERKS0_(
    const QDBusConnectionPrivate::SignalHook *other) {
  return new QDBusConnectionPrivate::SignalHook(*other);
}

//  reads the data member QString QDBusConnectionPrivate::SignalHook::service
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate10SignalHook7service(
    QDBusConnectionPrivate::SignalHook *self) {
  return new QString(self->service);
}

//  writes the data member QString
//      QDBusConnectionPrivate::SignalHook::service
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook7service(
    QDBusConnectionPrivate::SignalHook *self,
    const QString *value) {
  self->service = *value;
}

//  reads the data member QString QDBusConnectionPrivate::SignalHook::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate10SignalHook4path(
    QDBusConnectionPrivate::SignalHook *self) {
  return new QString(self->path);
}

//  writes the data member QString QDBusConnectionPrivate::SignalHook::path
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook4path(
    QDBusConnectionPrivate::SignalHook *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QString
//      QDBusConnectionPrivate::SignalHook::signature
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate10SignalHook9signature(
    QDBusConnectionPrivate::SignalHook *self) {
  return new QString(self->signature);
}

//  writes the data member QString
//      QDBusConnectionPrivate::SignalHook::signature
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook9signature(
    QDBusConnectionPrivate::SignalHook *self,
    const QString *value) {
  self->signature = *value;
}

//  reads the data member QObject * QDBusConnectionPrivate::SignalHook::obj
extern "C" Q_DECL_EXPORT
QObject *ritual_get_22QDBusConnectionPrivate10SignalHook3obj(
    QDBusConnectionPrivate::SignalHook *self) {
  return self->obj;
}

//  writes the data member QObject * QDBusConnectionPrivate::SignalHook::obj
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook3obj(
    QDBusConnectionPrivate::SignalHook *self,
    QObject *value) {
  self->obj = value;
}

//  reads the data member int QDBusConnectionPrivate::SignalHook::midx
extern "C" Q_DECL_EXPORT
int ritual_get_22QDBusConnectionPrivate10SignalHook4midx(
    QDBusConnectionPrivate::SignalHook *self) {
  return self->midx;
}

//  writes the data member int QDBusConnectionPrivate::SignalHook::midx
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook4midx(
    QDBusConnectionPrivate::SignalHook *self,
    int value) {
  self->midx = value;
}

//  reads the data member QList<QMetaType>
//      QDBusConnectionPrivate::SignalHook::params
extern "C" Q_DECL_EXPORT
QList<QMetaType> *ritual_get_22QDBusConnectionPrivate10SignalHook6params(
    QDBusConnectionPrivate::SignalHook *self) {
  return &self->params;
}

//  writes the data member QList<QMetaType>
//      QDBusConnectionPrivate::SignalHook::params
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook6params(
    QDBusConnectionPrivate::SignalHook *self,
    const QList<QMetaType> *value) {
  self->params = *value;
}

//  reads the data member ArgMatchRules
//      QDBusConnectionPrivate::SignalHook::argumentMatch
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::ArgMatchRules *ritual_get_22QDBusConnectionPrivate10SignalHook13argumentMatch(
    QDBusConnectionPrivate::SignalHook *self) {
  return &self->argumentMatch;
}

//  writes the data member ArgMatchRules
//      QDBusConnectionPrivate::SignalHook::argumentMatch
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook13argumentMatch(
    QDBusConnectionPrivate::SignalHook *self,
    const QDBusConnectionPrivate::ArgMatchRules *value) {
  self->argumentMatch = *value;
}

//  reads the data member QByteArray
//      QDBusConnectionPrivate::SignalHook::matchRule
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_22QDBusConnectionPrivate10SignalHook9matchRule(
    QDBusConnectionPrivate::SignalHook *self) {
  return &self->matchRule;
}

//  writes the data member QByteArray
//      QDBusConnectionPrivate::SignalHook::matchRule
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate10SignalHook9matchRule(
    QDBusConnectionPrivate::SignalHook *self,
    const QByteArray *value) {
  self->matchRule = *value;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  the QMetaType of QDBusConnectionPrivate::SignalHook, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusConnectionPrivate_SignalHook() {
  return new QMetaType(QMetaType::fromType<QDBusConnectionPrivate::SignalHook>());
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)
