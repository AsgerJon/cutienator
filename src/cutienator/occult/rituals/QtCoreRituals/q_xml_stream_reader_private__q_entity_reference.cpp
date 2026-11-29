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

//  QXmlStreamReaderPrivate::QEntityReference::~QEntityReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate16QEntityReferenceD1Ev(
    QXmlStreamReaderPrivate::QEntityReference *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  QXmlStreamReaderPrivate::QEntityReference::QEntityReference()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::QEntityReference *ritual_ZN23QXmlStreamReaderPrivate16QEntityReferenceC1Ev() {
  return new QXmlStreamReaderPrivate::QEntityReference();
}

//  QXmlStreamReaderPrivate::QEntityReference::QEntityReference(const
//      QXmlStreamReaderPrivate::QEntityReference &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::QEntityReference *ritual_ZN23QXmlStreamReaderPrivate16QEntityReferenceC1ERKS0_(
    const QXmlStreamReaderPrivate::QEntityReference *other) {
  return new QXmlStreamReaderPrivate::QEntityReference(*other);
}

//  reads the data member QHash<QStringView, Entity> *
//      QXmlStreamReaderPrivate::QEntityReference::hash
extern "C" Q_DECL_EXPORT
QHash<QStringView, QXmlStreamReaderPrivate::Entity> *ritual_get_23QXmlStreamReaderPrivate16QEntityReference4hash(
    QXmlStreamReaderPrivate::QEntityReference *self) {
  return self->hash;
}

//  writes the data member QHash<QStringView, Entity> *
//      QXmlStreamReaderPrivate::QEntityReference::hash
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate16QEntityReference4hash(
    QXmlStreamReaderPrivate::QEntityReference *self,
    QHash<QStringView, QXmlStreamReaderPrivate::Entity> *value) {
  self->hash = value;
}

//  reads the data member QStringView
//      QXmlStreamReaderPrivate::QEntityReference::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate16QEntityReference4name(
    QXmlStreamReaderPrivate::QEntityReference *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView
//      QXmlStreamReaderPrivate::QEntityReference::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate16QEntityReference4name(
    QXmlStreamReaderPrivate::QEntityReference *self,
    const QString *value) {
  self->name = QStringView(*value);
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
