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

//  bool QDBusIntrospection::Annotation::operator==(const Annotation &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDBusIntrospection10AnnotationeqERKS0_(
    const QDBusIntrospection::Annotation *self,
    const QDBusIntrospection::Annotation *other) {
  return self->operator==(*other);
}

//  QDBusIntrospection::Annotation::~Annotation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusIntrospection10AnnotationD1Ev(
    QDBusIntrospection::Annotation *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>

//  QDBusIntrospection::Annotation::Annotation()
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Annotation *ritual_ZN18QDBusIntrospection10AnnotationC1Ev() {
  return new QDBusIntrospection::Annotation();
}

//  QDBusIntrospection::Annotation::Annotation(const
//      QDBusIntrospection::Annotation &other)
extern "C" Q_DECL_EXPORT
QDBusIntrospection::Annotation *ritual_ZN18QDBusIntrospection10AnnotationC1ERKS0_(
    const QDBusIntrospection::Annotation *other) {
  return new QDBusIntrospection::Annotation(*other);
}

//  reads the data member SourceLocation
//      QDBusIntrospection::Annotation::location
extern "C" Q_DECL_EXPORT
QDBusIntrospection::SourceLocation *ritual_get_18QDBusIntrospection10Annotation8location(
    QDBusIntrospection::Annotation *self) {
  return &self->location;
}

//  writes the data member SourceLocation
//      QDBusIntrospection::Annotation::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection10Annotation8location(
    QDBusIntrospection::Annotation *self,
    const QDBusIntrospection::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member QString QDBusIntrospection::Annotation::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection10Annotation4name(
    QDBusIntrospection::Annotation *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusIntrospection::Annotation::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection10Annotation4name(
    QDBusIntrospection::Annotation *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QDBusIntrospection::Annotation::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDBusIntrospection10Annotation5value(
    QDBusIntrospection::Annotation *self) {
  return new QString(self->value);
}

//  writes the data member QString QDBusIntrospection::Annotation::value
extern "C" Q_DECL_EXPORT
void ritual_set_18QDBusIntrospection10Annotation5value(
    QDBusIntrospection::Annotation *self,
    const QString *value) {
  self->value = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusIntrospection::Annotation, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusIntrospection_Annotation() {
  return new QMetaType(QMetaType::fromType<QDBusIntrospection::Annotation>());
}

#endif  // !defined(QT_NO_DBUS)
