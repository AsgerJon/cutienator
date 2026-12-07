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

//  QDBusIntrospection::Object::~Object()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection6ObjectD1Ev(
    QDBusIntrospection::Object *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QDBusIntrospection::Object::Object()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Object *ritual_ZN18QDBusIntrospection6ObjectC1Ev() {
  return new QDBusIntrospection::Object();
}

//  QDBusIntrospection::Object::Object(const QDBusIntrospection::Object
//      &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Object *ritual_ZN18QDBusIntrospection6ObjectC1ERKS0_(
    const QDBusIntrospection::Object *other) {
  return new QDBusIntrospection::Object(*other);
}

//  reads the data member SourceLocation QDBusIntrospection::Object::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection6Object8location(
    QDBusIntrospection::Object *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Object::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Object8location(
    QDBusIntrospection::Object *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Object::service
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection6Object7service(
    QDBusIntrospection::Object *self) {
  return new QString(self->service);
}

//  writes the data member QString QDBusIntrospection::Object::service
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Object7service(
    QDBusIntrospection::Object *self,
    const QString *value) {
  self->service = *value;
}

//  reads the data member QString QDBusIntrospection::Object::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection6Object4path(
    QDBusIntrospection::Object *self) {
  return new QString(self->path);
}

//  writes the data member QString QDBusIntrospection::Object::path
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Object4path(
    QDBusIntrospection::Object *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QStringList QDBusIntrospection::Object::interfaces
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18QDBusIntrospection6Object10interfaces(
    QDBusIntrospection::Object *self) {
  return &self->interfaces;
}

//  writes the data member QStringList QDBusIntrospection::Object::interfaces
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Object10interfaces(
    QDBusIntrospection::Object *self,
    const QList<QString> *value) {
  self->interfaces = *value;
}

//  reads the data member QStringList
//      QDBusIntrospection::Object::childObjects
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18QDBusIntrospection6Object12childObjects(
    QDBusIntrospection::Object *self) {
  return &self->childObjects;
}

//  writes the data member QStringList
//      QDBusIntrospection::Object::childObjects
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection6Object12childObjects(
    QDBusIntrospection::Object *self,
    const QList<QString> *value) {
  self->childObjects = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Object, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Object() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Object>());
}

#endif  // !defined(QT_NO_DBUS)
