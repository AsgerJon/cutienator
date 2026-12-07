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

//  bool QDBusIntrospection::Signal::operator==(const Signal &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDBusIntrospection6SignaleqERKS0_(
    const QDBusIntrospection::Signal *self,
    const QDBusIntrospection::Signal *other) {
  return self->operator==(*other);
}

//  QDBusIntrospection::Signal::~Signal()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection6SignalD1Ev(
    QDBusIntrospection::Signal *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QDBusIntrospection::Signal::Signal()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Signal *ritual_ZN18QDBusIntrospection6SignalC1Ev() {
  return new QDBusIntrospection::Signal();
}

//  QDBusIntrospection::Signal::Signal(const QDBusIntrospection::Signal
//      &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Signal *ritual_ZN18QDBusIntrospection6SignalC1ERKS0_(
    const QDBusIntrospection::Signal *other) {
  return new QDBusIntrospection::Signal(*other);
}

//  reads the data member SourceLocation QDBusIntrospection::Signal::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection6Signal8location(
    QDBusIntrospection::Signal *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Signal::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Signal8location(
    QDBusIntrospection::Signal *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Signal::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection6Signal4name(
    QDBusIntrospection::Signal *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusIntrospection::Signal::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Signal4name(
    QDBusIntrospection::Signal *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member Arguments QDBusIntrospection::Signal::outputArgs
extern "C" Q_DECL_EXPORT
QList<QDBusIntrospection::Argument> *ritual_get_18QDBusIntrospection6Signal10outputArgs(
    QDBusIntrospection::Signal *self) {
  return &self->outputArgs;
}

//  writes the data member Arguments QDBusIntrospection::Signal::outputArgs
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Signal10outputArgs(
    QDBusIntrospection::Signal *self,
    const QList<QDBusIntrospection::Argument> *value) {
  self->outputArgs = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Signal, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Signal() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Signal>());
}

#endif  // !defined(QT_NO_DBUS)
