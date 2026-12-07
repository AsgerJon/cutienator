//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlatin1stringview.h>

//  QXmlStreamReaderPrivate::Entity::Entity()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Entity *ritual_ZN23QXmlStreamReaderPrivate6EntityC1Ev() {
  return new QXmlStreamReaderPrivate::Entity();
}

//  QXmlStreamReaderPrivate::Entity::Entity(const QString &name, const
//      QString &value)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Entity *ritual_ZN23QXmlStreamReaderPrivate6EntityC1ERK7QStringS3_(
    const QString *name,
    const QString *value) {
  return new QXmlStreamReaderPrivate::Entity(*name, *value);
}

//  Entity QXmlStreamReaderPrivate::Entity::createLiteral(QLatin1StringView
//      name, QLatin1StringView value)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Entity *ritual_ZN23QXmlStreamReaderPrivate6Entity13createLiteralE13QLatin1StringS1_(
    const QLatin1String *name,
    const QLatin1String *value) {
  return new QXmlStreamReaderPrivate::Entity(
      QXmlStreamReaderPrivate::Entity::createLiteral(
          *name,
          *value));
}

//  QXmlStreamReaderPrivate::Entity::~Entity()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate6EntityD1Ev(
    QXmlStreamReaderPrivate::Entity *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReaderPrivate::Entity::Entity(const
//      QXmlStreamReaderPrivate::Entity &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Entity *ritual_ZN23QXmlStreamReaderPrivate6EntityC1ERKS0_(
    const QXmlStreamReaderPrivate::Entity *other) {
  return new QXmlStreamReaderPrivate::Entity(*other);
}

//  reads the data member QString QXmlStreamReaderPrivate::Entity::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate6Entity4name(
    QXmlStreamReaderPrivate::Entity *self) {
  return new QString(self->name);
}

//  writes the data member QString QXmlStreamReaderPrivate::Entity::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity4name(
    QXmlStreamReaderPrivate::Entity *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QXmlStreamReaderPrivate::Entity::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate6Entity5value(
    QXmlStreamReaderPrivate::Entity *self) {
  return new QString(self->value);
}

//  writes the data member QString QXmlStreamReaderPrivate::Entity::value
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity5value(
    QXmlStreamReaderPrivate::Entity *self,
    const QString *value) {
  self->value = *value;
}

//  reads the data member uint QXmlStreamReaderPrivate::Entity::external
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate6Entity8external(
    QXmlStreamReaderPrivate::Entity *self) {
  return self->external;
}

//  writes the data member uint QXmlStreamReaderPrivate::Entity::external
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity8external(
    QXmlStreamReaderPrivate::Entity *self,
    uint value) {
  self->external = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::Entity::unparsed
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate6Entity8unparsed(
    QXmlStreamReaderPrivate::Entity *self) {
  return self->unparsed;
}

//  writes the data member uint QXmlStreamReaderPrivate::Entity::unparsed
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity8unparsed(
    QXmlStreamReaderPrivate::Entity *self,
    uint value) {
  self->unparsed = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::Entity::literal
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate6Entity7literal(
    QXmlStreamReaderPrivate::Entity *self) {
  return self->literal;
}

//  writes the data member uint QXmlStreamReaderPrivate::Entity::literal
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity7literal(
    QXmlStreamReaderPrivate::Entity *self,
    uint value) {
  self->literal = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::Entity::hasBeenParsed
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate6Entity13hasBeenParsed(
    QXmlStreamReaderPrivate::Entity *self) {
  return self->hasBeenParsed;
}

//  writes the data member uint
//      QXmlStreamReaderPrivate::Entity::hasBeenParsed
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity13hasBeenParsed(
    QXmlStreamReaderPrivate::Entity *self,
    uint value) {
  self->hasBeenParsed = value;
}

//  reads the data member uint
//      QXmlStreamReaderPrivate::Entity::isCurrentlyReferenced
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate6Entity21isCurrentlyReferenced(
    QXmlStreamReaderPrivate::Entity *self) {
  return self->isCurrentlyReferenced;
}

//  writes the data member uint
//      QXmlStreamReaderPrivate::Entity::isCurrentlyReferenced
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6Entity21isCurrentlyReferenced(
    QXmlStreamReaderPrivate::Entity *self,
    uint value) {
  self->isCurrentlyReferenced = value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReaderPrivate::Entity, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReaderPrivate_Entity() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReaderPrivate::Entity>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
