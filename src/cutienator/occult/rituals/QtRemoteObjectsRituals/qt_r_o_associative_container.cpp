//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectcontainers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaassociation.h>
#include <QtCore/qbytearray.h>

//  QtROAssociativeContainer::QtROAssociativeContainer()
extern "C" Q_DECL_EXPORT
QtROAssociativeContainer *ritual_ZN24QtROAssociativeContainerC1Ev() {
  return new QtROAssociativeContainer();
}

//  QtROAssociativeContainer::QtROAssociativeContainer(const
//      QMetaAssociation::Iterable &map)
extern "C" Q_DECL_EXPORT
QtROAssociativeContainer *ritual_ZN24QtROAssociativeContainerC1ERKN22QtMetaContainerPrivate11AssociationE(
    const QtMetaContainerPrivate::Association *map) {
  return new QtROAssociativeContainer(*map);
}

//  void QtROAssociativeContainer::setTypes(const QByteArray &keyTypeName,
//      const QByteArray &valueTypeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QtROAssociativeContainer8setTypesERK10QByteArrayS2_(
    QtROAssociativeContainer *self,
    const QByteArray *keyTypeName,
    const QByteArray *valueTypeName) {
  self->setTypes(*keyTypeName, *valueTypeName);
}

//  QtROAssociativeContainer::~QtROAssociativeContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QtROAssociativeContainerD1Ev(
    QtROAssociativeContainer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QtROAssociativeContainer::QtROAssociativeContainer(const
//      QtROAssociativeContainer &other)
extern "C" Q_DECL_EXPORT
QtROAssociativeContainer *ritual_ZN24QtROAssociativeContainerC1ERKS_(
    const QtROAssociativeContainer *other) {
  return new QtROAssociativeContainer(*other);
}

//  reads the data member QMetaType QtROAssociativeContainer::m_keyType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_24QtROAssociativeContainer9m_keyType(
    QtROAssociativeContainer *self) {
  return &self->m_keyType;
}

//  writes the data member QMetaType QtROAssociativeContainer::m_keyType
extern "C" Q_DECL_EXPORT
void ritual_set_24QtROAssociativeContainer9m_keyType(
    QtROAssociativeContainer *self,
    const QMetaType *value) {
  self->m_keyType = *value;
}

//  reads the data member QMetaType QtROAssociativeContainer::m_valueType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_24QtROAssociativeContainer11m_valueType(
    QtROAssociativeContainer *self) {
  return &self->m_valueType;
}

//  writes the data member QMetaType QtROAssociativeContainer::m_valueType
extern "C" Q_DECL_EXPORT
void ritual_set_24QtROAssociativeContainer11m_valueType(
    QtROAssociativeContainer *self,
    const QMetaType *value) {
  self->m_valueType = *value;
}

//  reads the data member QByteArray QtROAssociativeContainer::m_typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QtROAssociativeContainer10m_typeName(
    QtROAssociativeContainer *self) {
  return &self->m_typeName;
}

//  writes the data member QByteArray QtROAssociativeContainer::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_24QtROAssociativeContainer10m_typeName(
    QtROAssociativeContainer *self,
    const QByteArray *value) {
  self->m_typeName = *value;
}

//  reads the data member QByteArray QtROAssociativeContainer::m_keyTypeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QtROAssociativeContainer13m_keyTypeName(
    QtROAssociativeContainer *self) {
  return &self->m_keyTypeName;
}

//  writes the data member QByteArray QtROAssociativeContainer::m_keyTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_24QtROAssociativeContainer13m_keyTypeName(
    QtROAssociativeContainer *self,
    const QByteArray *value) {
  self->m_keyTypeName = *value;
}

//  reads the data member QByteArray
//      QtROAssociativeContainer::m_valueTypeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QtROAssociativeContainer15m_valueTypeName(
    QtROAssociativeContainer *self) {
  return &self->m_valueTypeName;
}

//  writes the data member QByteArray
//      QtROAssociativeContainer::m_valueTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_24QtROAssociativeContainer15m_valueTypeName(
    QtROAssociativeContainer *self,
    const QByteArray *value) {
  self->m_valueTypeName = *value;
}

//  reads the data member QVariantList QtROAssociativeContainer::m_keys
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_24QtROAssociativeContainer6m_keys(
    QtROAssociativeContainer *self) {
  return &self->m_keys;
}

//  writes the data member QVariantList QtROAssociativeContainer::m_keys
extern "C" Q_DECL_EXPORT
void ritual_set_24QtROAssociativeContainer6m_keys(
    QtROAssociativeContainer *self,
    const QList<QVariant> *value) {
  self->m_keys = *value;
}
