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

//  void QXmlStreamReaderPrivate::EntityDeclaration::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate17EntityDeclaration5clearEv(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  self->clear();
}

//  QXmlStreamReaderPrivate::EntityDeclaration::~EntityDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate17EntityDeclarationD1Ev(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReaderPrivate::EntityDeclaration::EntityDeclaration()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::EntityDeclaration *ritual_ZN23QXmlStreamReaderPrivate17EntityDeclarationC1Ev() {
  return new QXmlStreamReaderPrivate::EntityDeclaration();
}

//  QXmlStreamReaderPrivate::EntityDeclaration::EntityDeclaration(const
//      QXmlStreamReaderPrivate::EntityDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::EntityDeclaration *ritual_ZN23QXmlStreamReaderPrivate17EntityDeclarationC1ERKS0_(
    const QXmlStreamReaderPrivate::EntityDeclaration *other) {
  return new QXmlStreamReaderPrivate::EntityDeclaration(*other);
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::name
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration4name(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return &self->name;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration4name(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->name = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::notationName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration12notationName(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return &self->notationName;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::notationName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration12notationName(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->notationName = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::publicId
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration8publicId(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return &self->publicId;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::publicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration8publicId(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->publicId = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::systemId
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration8systemId(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return &self->systemId;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration8systemId(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->systemId = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::value
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration5value(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return &self->value;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::EntityDeclaration::value
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration5value(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->value = *value;
}

//  reads the data member bool
//      QXmlStreamReaderPrivate::EntityDeclaration::parameter
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration9parameter(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return self->parameter;
}

//  writes the data member bool
//      QXmlStreamReaderPrivate::EntityDeclaration::parameter
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration9parameter(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    bool value) {
  self->parameter = value;
}

//  reads the data member bool
//      QXmlStreamReaderPrivate::EntityDeclaration::external
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration8external(
    QXmlStreamReaderPrivate::EntityDeclaration *self) {
  return self->external;
}

//  writes the data member bool
//      QXmlStreamReaderPrivate::EntityDeclaration::external
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration8external(
    QXmlStreamReaderPrivate::EntityDeclaration *self,
    bool value) {
  self->external = value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReaderPrivate::EntityDeclaration, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReaderPrivate_EntityDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReaderPrivate::EntityDeclaration>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
