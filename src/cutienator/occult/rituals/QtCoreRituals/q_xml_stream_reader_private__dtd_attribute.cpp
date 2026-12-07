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

//  QXmlStreamReaderPrivate::DtdAttribute::~DtdAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate12DtdAttributeD1Ev(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReaderPrivate::DtdAttribute::DtdAttribute()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::DtdAttribute *ritual_ZN23QXmlStreamReaderPrivate12DtdAttributeC1Ev() {
  return new QXmlStreamReaderPrivate::DtdAttribute();
}

//  QXmlStreamReaderPrivate::DtdAttribute::DtdAttribute(const
//      QXmlStreamReaderPrivate::DtdAttribute &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::DtdAttribute *ritual_ZN23QXmlStreamReaderPrivate12DtdAttributeC1ERKS0_(
    const QXmlStreamReaderPrivate::DtdAttribute *other) {
  return new QXmlStreamReaderPrivate::DtdAttribute(*other);
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::tagName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate12DtdAttribute7tagName(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return &self->tagName;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::tagName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute7tagName(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    const QtPrivate::XmlStringRef *value) {
  self->tagName = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::attributeQualifiedName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate12DtdAttribute22attributeQualifiedName(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return &self->attributeQualifiedName;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::attributeQualifiedName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute22attributeQualifiedName(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    const QtPrivate::XmlStringRef *value) {
  self->attributeQualifiedName = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::attributePrefix
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate12DtdAttribute15attributePrefix(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return &self->attributePrefix;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::attributePrefix
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute15attributePrefix(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    const QtPrivate::XmlStringRef *value) {
  self->attributePrefix = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::attributeName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate12DtdAttribute13attributeName(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return &self->attributeName;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::attributeName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute13attributeName(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    const QtPrivate::XmlStringRef *value) {
  self->attributeName = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::defaultValue
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate12DtdAttribute12defaultValue(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return &self->defaultValue;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::DtdAttribute::defaultValue
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute12defaultValue(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    const QtPrivate::XmlStringRef *value) {
  self->defaultValue = *value;
}

//  reads the data member bool QXmlStreamReaderPrivate::DtdAttribute::isCDATA
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate12DtdAttribute7isCDATA(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return self->isCDATA;
}

//  writes the data member bool
//      QXmlStreamReaderPrivate::DtdAttribute::isCDATA
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute7isCDATA(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    bool value) {
  self->isCDATA = value;
}

//  reads the data member bool
//      QXmlStreamReaderPrivate::DtdAttribute::isNamespaceAttribute
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate12DtdAttribute20isNamespaceAttribute(
    QXmlStreamReaderPrivate::DtdAttribute *self) {
  return self->isNamespaceAttribute;
}

//  writes the data member bool
//      QXmlStreamReaderPrivate::DtdAttribute::isNamespaceAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12DtdAttribute20isNamespaceAttribute(
    QXmlStreamReaderPrivate::DtdAttribute *self,
    bool value) {
  self->isNamespaceAttribute = value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReaderPrivate::DtdAttribute, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReaderPrivate_DtdAttribute() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReaderPrivate::DtdAttribute>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
