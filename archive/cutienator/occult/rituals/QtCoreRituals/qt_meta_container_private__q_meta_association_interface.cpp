//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetacontainer.h>

//  QtMetaContainerPrivate::QMetaAssociationInterface::QMetaAssociationInterf
//      ace()
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::QMetaAssociationInterface *ritual_ZN22QtMetaContainerPrivate25QMetaAssociationInterfaceC1Ev() {
  return new QtMetaContainerPrivate::QMetaAssociationInterface();
}

//  QtMetaContainerPrivate::QMetaAssociationInterface::~QMetaAssociationInter
//      face()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate25QMetaAssociationInterfaceD1Ev(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaContainerPrivate::QMetaAssociationInterface::QMetaAssociationInterf
//      ace(const QtMetaContainerPrivate::QMetaAssociationInterface &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::QMetaAssociationInterface *ritual_ZN22QtMetaContainerPrivate25QMetaAssociationInterfaceC1ERKS0_(
    const QtMetaContainerPrivate::QMetaAssociationInterface *other) {
  return new QtMetaContainerPrivate::QMetaAssociationInterface(*other);
}

//  reads the data member const QtPrivate::QMetaTypeInterface *
//      QtMetaContainerPrivate::QMetaAssociationInterface::keyMetaType
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface11keyMetaType(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return self->keyMetaType;
}

//  writes the data member const QtPrivate::QMetaTypeInterface *
//      QtMetaContainerPrivate::QMetaAssociationInterface::keyMetaType
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface11keyMetaType(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    const QtPrivate::QMetaTypeInterface *value) {
  self->keyMetaType = value;
}

//  reads the data member const QtPrivate::QMetaTypeInterface *
//      QtMetaContainerPrivate::QMetaAssociationInterface::mappedMetaType
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface14mappedMetaType(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return self->mappedMetaType;
}

//  writes the data member const QtPrivate::QMetaTypeInterface *
//      QtMetaContainerPrivate::QMetaAssociationInterface::mappedMetaType
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface14mappedMetaType(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    const QtPrivate::QMetaTypeInterface *value) {
  self->mappedMetaType = value;
}

//  reads the data member InsertKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::insertKeyFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface11insertKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->insertKeyFn);
}

//  writes the data member InsertKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::insertKeyFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface11insertKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->insertKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::InsertKeyFn>(value);
}

//  reads the data member RemoveKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::removeKeyFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface11removeKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->removeKeyFn);
}

//  writes the data member RemoveKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::removeKeyFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface11removeKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->removeKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::RemoveKeyFn>(value);
}

//  reads the data member ContainsKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::containsKeyFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface13containsKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->containsKeyFn);
}

//  writes the data member ContainsKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::containsKeyFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface13containsKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->containsKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::ContainsKeyFn>(value);
}

//  reads the data member MappedAtKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtKeyFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface13mappedAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->mappedAtKeyFn);
}

//  writes the data member MappedAtKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtKeyFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface13mappedAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->mappedAtKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::MappedAtKeyFn>(value);
}

//  reads the data member SetMappedAtKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtKeyFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface16setMappedAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->setMappedAtKeyFn);
}

//  writes the data member SetMappedAtKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtKeyFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface16setMappedAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->setMappedAtKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::SetMappedAtKeyFn>(value);
}

//  reads the data member CreateIteratorAtKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::createIteratorAtKe
//      yFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface21createIteratorAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->createIteratorAtKeyFn);
}

//  writes the data member CreateIteratorAtKeyFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::createIteratorAtKe
//      yFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface21createIteratorAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->createIteratorAtKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::CreateIteratorAtKeyFn>(value);
}

//  reads the data member CreateConstIteratorAtKeyFn QtMetaContainerPrivate::
//      QMetaAssociationInterface::createConstIteratorAtKeyFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface26createConstIteratorAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->createConstIteratorAtKeyFn);
}

//  writes the data member CreateConstIteratorAtKeyFn QtMetaContainerPrivate:
//      :QMetaAssociationInterface::createConstIteratorAtKeyFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface26createConstIteratorAtKeyFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->createConstIteratorAtKeyFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::CreateConstIteratorAtKeyFn>(value);
}

//  reads the data member KeyAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::keyAtIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface15keyAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->keyAtIteratorFn);
}

//  writes the data member KeyAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::keyAtIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface15keyAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->keyAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::KeyAtIteratorFn>(value);
}

//  reads the data member KeyAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::keyAtConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface20keyAtConstIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->keyAtConstIteratorFn);
}

//  writes the data member KeyAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::keyAtConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface20keyAtConstIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->keyAtConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::KeyAtIteratorFn>(value);
}

//  reads the data member MappedAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface18mappedAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->mappedAtIteratorFn);
}

//  writes the data member MappedAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface18mappedAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->mappedAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::MappedAtIteratorFn>(value);
}

//  reads the data member MappedAtIteratorFn QtMetaContainerPrivate::QMetaAss
//      ociationInterface::mappedAtConstIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface23mappedAtConstIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->mappedAtConstIteratorFn);
}

//  writes the data member MappedAtIteratorFn QtMetaContainerPrivate::QMetaAs
//      sociationInterface::mappedAtConstIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface23mappedAtConstIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->mappedAtConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::MappedAtIteratorFn>(value);
}

//  reads the data member SetMappedAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtIterato
//      rFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface21setMappedAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->setMappedAtIteratorFn);
}

//  writes the data member SetMappedAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtIterato
//      rFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface21setMappedAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->setMappedAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::SetMappedAtIteratorFn>(value);
}

//  reads the data member EraseKeyAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::eraseKeyAtIterator
//      Fn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface20eraseKeyAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self) {
  return reinterpret_cast<void *>(self->eraseKeyAtIteratorFn);
}

//  writes the data member EraseKeyAtIteratorFn
//      QtMetaContainerPrivate::QMetaAssociationInterface::eraseKeyAtIterator
//      Fn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface20eraseKeyAtIteratorFn(
    QtMetaContainerPrivate::QMetaAssociationInterface *self,
    void *value) {
  self->eraseKeyAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaAssociationInterface::EraseKeyAtIteratorFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMetaContainerPrivate::QMetaAssociationInterface, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_QMetaAssociationInterface() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::QMetaAssociationInterface>());
}
