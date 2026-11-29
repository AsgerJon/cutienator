//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QXmlStreamReaderPrivate::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate9AttributeD1Ev(
    QXmlStreamReaderPrivate::Attribute *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReaderPrivate::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Attribute *ritual_ZN23QXmlStreamReaderPrivate9AttributeC1Ev() {
  return new QXmlStreamReaderPrivate::Attribute();
}

//  QXmlStreamReaderPrivate::Attribute::Attribute(const
//      QXmlStreamReaderPrivate::Attribute &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Attribute *ritual_ZN23QXmlStreamReaderPrivate9AttributeC1ERKS0_(
    const QXmlStreamReaderPrivate::Attribute *other) {
  return new QXmlStreamReaderPrivate::Attribute(*other);
}

//  reads the data member Value QXmlStreamReaderPrivate::Attribute::key
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Value *ritual_get_23QXmlStreamReaderPrivate9Attribute3key(
    QXmlStreamReaderPrivate::Attribute *self) {
  return &self->key;
}

//  writes the data member Value QXmlStreamReaderPrivate::Attribute::key
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate9Attribute3key(
    QXmlStreamReaderPrivate::Attribute *self,
    const QXmlStreamReaderPrivate::Value *value) {
  self->key = *value;
}

//  reads the data member Value QXmlStreamReaderPrivate::Attribute::value
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Value *ritual_get_23QXmlStreamReaderPrivate9Attribute5value(
    QXmlStreamReaderPrivate::Attribute *self) {
  return &self->value;
}

//  writes the data member Value QXmlStreamReaderPrivate::Attribute::value
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate9Attribute5value(
    QXmlStreamReaderPrivate::Attribute *self,
    const QXmlStreamReaderPrivate::Value *value) {
  self->value = *value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
