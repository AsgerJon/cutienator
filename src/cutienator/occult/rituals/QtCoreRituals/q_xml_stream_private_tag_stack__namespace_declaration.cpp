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

//  QXmlStreamPrivateTagStack::NamespaceDeclaration::~NamespaceDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QXmlStreamPrivateTagStack20NamespaceDeclarationD1Ev(
    QXmlStreamPrivateTagStack::NamespaceDeclaration *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)

//  QXmlStreamPrivateTagStack::NamespaceDeclaration::NamespaceDeclaration()
extern "C" Q_DECL_EXPORT
QXmlStreamPrivateTagStack::NamespaceDeclaration *ritual_ZN25QXmlStreamPrivateTagStack20NamespaceDeclarationC1Ev() {
  return new QXmlStreamPrivateTagStack::NamespaceDeclaration();
}

//  QXmlStreamPrivateTagStack::NamespaceDeclaration::NamespaceDeclaration(con
//      st QXmlStreamPrivateTagStack::NamespaceDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamPrivateTagStack::NamespaceDeclaration *ritual_ZN25QXmlStreamPrivateTagStack20NamespaceDeclarationC1ERKS0_(
    const QXmlStreamPrivateTagStack::NamespaceDeclaration *other) {
  return new QXmlStreamPrivateTagStack::NamespaceDeclaration(*other);
}

//  reads the data member XmlStringRef
//      QXmlStreamPrivateTagStack::NamespaceDeclaration::prefix
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_25QXmlStreamPrivateTagStack20NamespaceDeclaration6prefix(
    QXmlStreamPrivateTagStack::NamespaceDeclaration *self) {
  return &self->prefix;
}

//  writes the data member XmlStringRef
//      QXmlStreamPrivateTagStack::NamespaceDeclaration::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack20NamespaceDeclaration6prefix(
    QXmlStreamPrivateTagStack::NamespaceDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->prefix = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamPrivateTagStack::NamespaceDeclaration::namespaceUri
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_25QXmlStreamPrivateTagStack20NamespaceDeclaration12namespaceUri(
    QXmlStreamPrivateTagStack::NamespaceDeclaration *self) {
  return &self->namespaceUri;
}

//  writes the data member XmlStringRef
//      QXmlStreamPrivateTagStack::NamespaceDeclaration::namespaceUri
extern "C" Q_DECL_EXPORT
void ritual_set_25QXmlStreamPrivateTagStack20NamespaceDeclaration12namespaceUri(
    QXmlStreamPrivateTagStack::NamespaceDeclaration *self,
    const QtPrivate::XmlStringRef *value) {
  self->namespaceUri = *value;
}

#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamPrivateTagStack::NamespaceDeclaration, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamPrivateTagStack_NamespaceDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamPrivateTagStack::NamespaceDeclaration>());
}

#endif  // QT_CONFIG(xmlstream)
