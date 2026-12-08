//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QXmlStreamPrivateTagStack::Tag::~Tag()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QXmlStreamPrivateTagStack3TagD1Ev(
    QXmlStreamPrivateTagStack::Tag *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)

//  QXmlStreamPrivateTagStack::Tag::Tag()
extern "C" Q_DECL_EXPORT
QXmlStreamPrivateTagStack::Tag *ritual_ZN25QXmlStreamPrivateTagStack3TagC1Ev() {
  return new QXmlStreamPrivateTagStack::Tag();
}

//  QXmlStreamPrivateTagStack::Tag::Tag(const QXmlStreamPrivateTagStack::Tag
//      &other)
extern "C" Q_DECL_EXPORT
QXmlStreamPrivateTagStack::Tag *ritual_ZN25QXmlStreamPrivateTagStack3TagC1ERKS0_(
    const QXmlStreamPrivateTagStack::Tag *other) {
  return new QXmlStreamPrivateTagStack::Tag(*other);
}

//  reads the data member XmlStringRef QXmlStreamPrivateTagStack::Tag::name
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_25QXmlStreamPrivateTagStack3Tag4name(
    QXmlStreamPrivateTagStack::Tag *self) {
  return &self->name;
}

//  writes the data member XmlStringRef QXmlStreamPrivateTagStack::Tag::name
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack3Tag4name(
    QXmlStreamPrivateTagStack::Tag *self,
    const QtPrivate::XmlStringRef *value) {
  self->name = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamPrivateTagStack::Tag::qualifiedName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_25QXmlStreamPrivateTagStack3Tag13qualifiedName(
    QXmlStreamPrivateTagStack::Tag *self) {
  return &self->qualifiedName;
}

//  writes the data member XmlStringRef
//      QXmlStreamPrivateTagStack::Tag::qualifiedName
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack3Tag13qualifiedName(
    QXmlStreamPrivateTagStack::Tag *self,
    const QtPrivate::XmlStringRef *value) {
  self->qualifiedName = *value;
}

//  reads the data member NamespaceDeclaration
//      QXmlStreamPrivateTagStack::Tag::namespaceDeclaration
extern "C" Q_DECL_EXPORT
QXmlStreamPrivateTagStack::NamespaceDeclaration *ritual_get_25QXmlStreamPrivateTagStack3Tag20namespaceDeclaration(
    QXmlStreamPrivateTagStack::Tag *self) {
  return &self->namespaceDeclaration;
}

//  writes the data member NamespaceDeclaration
//      QXmlStreamPrivateTagStack::Tag::namespaceDeclaration
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack3Tag20namespaceDeclaration(
    QXmlStreamPrivateTagStack::Tag *self,
    const QXmlStreamPrivateTagStack::NamespaceDeclaration *value) {
  self->namespaceDeclaration = *value;
}

//  reads the data member qsizetype
//      QXmlStreamPrivateTagStack::Tag::tagStackStringStorageSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_25QXmlStreamPrivateTagStack3Tag25tagStackStringStorageSize(
    QXmlStreamPrivateTagStack::Tag *self) {
  return self->tagStackStringStorageSize;
}

//  writes the data member qsizetype
//      QXmlStreamPrivateTagStack::Tag::tagStackStringStorageSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack3Tag25tagStackStringStorageSize(
    QXmlStreamPrivateTagStack::Tag *self,
    qsizetype value) {
  self->tagStackStringStorageSize = value;
}

//  reads the data member qsizetype
//      QXmlStreamPrivateTagStack::Tag::namespaceDeclarationsSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_25QXmlStreamPrivateTagStack3Tag25namespaceDeclarationsSize(
    QXmlStreamPrivateTagStack::Tag *self) {
  return self->namespaceDeclarationsSize;
}

//  writes the data member qsizetype
//      QXmlStreamPrivateTagStack::Tag::namespaceDeclarationsSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack3Tag25namespaceDeclarationsSize(
    QXmlStreamPrivateTagStack::Tag *self,
    qsizetype value) {
  self->namespaceDeclarationsSize = value;
}

#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamPrivateTagStack::Tag, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamPrivateTagStack_Tag() {
  return new QMetaType(QMetaType::fromType<QXmlStreamPrivateTagStack::Tag>());
}

#endif  // QT_CONFIG(xmlstream)
