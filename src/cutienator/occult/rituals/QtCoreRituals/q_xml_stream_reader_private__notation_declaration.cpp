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

//  QXmlStreamReaderPrivate::NotationDeclaration::~NotationDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate19NotationDeclarationD1Ev(
    QXmlStreamReaderPrivate::NotationDeclaration *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReaderPrivate::NotationDeclaration::NotationDeclaration()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::NotationDeclaration *ritual_ZN23QXmlStreamReaderPrivate19NotationDeclarationC1Ev() {
  return new QXmlStreamReaderPrivate::NotationDeclaration();
}

//  QXmlStreamReaderPrivate::NotationDeclaration::NotationDeclaration(const
//      QXmlStreamReaderPrivate::NotationDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::NotationDeclaration *ritual_ZN23QXmlStreamReaderPrivate19NotationDeclarationC1ERKS0_(
    const QXmlStreamReaderPrivate::NotationDeclaration *other) {
  return new QXmlStreamReaderPrivate::NotationDeclaration(*other);
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::NotationDeclaration::name
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate19NotationDeclaration4name(
    QXmlStreamReaderPrivate::NotationDeclaration *self) {
  return &self->name;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::NotationDeclaration::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate19NotationDeclaration4name(
    QXmlStreamReaderPrivate::NotationDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->name = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::NotationDeclaration::publicId
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate19NotationDeclaration8publicId(
    QXmlStreamReaderPrivate::NotationDeclaration *self) {
  return &self->publicId;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::NotationDeclaration::publicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate19NotationDeclaration8publicId(
    QXmlStreamReaderPrivate::NotationDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->publicId = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::NotationDeclaration::systemId
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate19NotationDeclaration8systemId(
    QXmlStreamReaderPrivate::NotationDeclaration *self) {
  return &self->systemId;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::NotationDeclaration::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate19NotationDeclaration8systemId(
    QXmlStreamReaderPrivate::NotationDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->systemId = *value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReaderPrivate::NotationDeclaration, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReaderPrivate_NotationDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReaderPrivate::NotationDeclaration>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
