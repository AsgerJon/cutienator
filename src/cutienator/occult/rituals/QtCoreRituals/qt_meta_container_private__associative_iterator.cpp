//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaassociation.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetaassociation.h>
#include <QtCore/qvariant.h>

//  QtMetaContainerPrivate::AssociativeIterator::AssociativeIterator(QIterato
//      r<QMetaAssociation> &&it)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeIterator *ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorC1EO9QIteratorI16QMetaAssociationE(
    QIterator<QMetaAssociation> *it) {
  return new QtMetaContainerPrivate::AssociativeIterator(std::move(*it));
}

//  key_type QtMetaContainerPrivate::AssociativeIterator::key() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QtMetaContainerPrivate19AssociativeIterator3keyEv(
    const QtMetaContainerPrivate::AssociativeIterator *self) {
  return new QVariant(self->key());
}

//  reference QtMetaContainerPrivate::AssociativeIterator::value() const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeIterator::reference *ritual_ZNK22QtMetaContainerPrivate19AssociativeIterator5valueEv(
    const QtMetaContainerPrivate::AssociativeIterator *self) {
  return new QtMetaContainerPrivate::AssociativeIterator::reference(
      self->value());
}

//  reference QtMetaContainerPrivate::AssociativeIterator::operator*() const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeIterator::reference *ritual_ZNK22QtMetaContainerPrivate19AssociativeIteratordeEv(
    const QtMetaContainerPrivate::AssociativeIterator *self) {
  return new QtMetaContainerPrivate::AssociativeIterator::reference(
      self->operator*());
}

//  pointer QtMetaContainerPrivate::AssociativeIterator::operator->() const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeIterator::pointer *ritual_ZNK22QtMetaContainerPrivate19AssociativeIteratorptEv(
    const QtMetaContainerPrivate::AssociativeIterator *self) {
  return new QtMetaContainerPrivate::AssociativeIterator::pointer(
      self->operator->());
}

//  QtMetaContainerPrivate::AssociativeIterator::~AssociativeIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorD1Ev(
    QtMetaContainerPrivate::AssociativeIterator *self) {
  delete self;
}

//  a QtMetaContainerPrivate::AssociativeIterator::reference a ritual of
//      QtMetaContainerPrivate::AssociativeIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMetaContainerPrivate_AssociativeIterator__QtMetaContainerPrivate_AssociativeIterator_reference(
    QtMetaContainerPrivate::AssociativeIterator::reference *self) {
  delete self;
}

//  a QtMetaContainerPrivate::AssociativeIterator::pointer a ritual of
//      QtMetaContainerPrivate::AssociativeIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMetaContainerPrivate_AssociativeIterator__QtMetaContainerPrivate_AssociativeIterator_pointer(
    QtMetaContainerPrivate::AssociativeIterator::pointer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaContainerPrivate::AssociativeIterator::AssociativeIterator(const
//      QtMetaContainerPrivate::AssociativeIterator &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeIterator *ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorC1ERKS0_(
    const QtMetaContainerPrivate::AssociativeIterator *other) {
  return new QtMetaContainerPrivate::AssociativeIterator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMetaContainerPrivate::AssociativeIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_AssociativeIterator() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::AssociativeIterator>());
}
