//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaassociation.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_meta_associative_const_iterator_step and
//  ritual_cute_meta_associative_const_iterator_equals, added by hand on
//  2026-12-12 for QtMetaContainerPrivate.AssociativeConstIterator.__iter__,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qmetaassociation.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>

//  QtMetaContainerPrivate::AssociativeConstIterator::AssociativeConstIterato
//      r(QConstIterator<QMetaAssociation> &&it)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeConstIterator *ritual_ZN22QtMetaContainerPrivate24AssociativeConstIteratorC1EO14QConstIteratorI16QMetaAssociationE(
    QConstIterator<QMetaAssociation> *it) {
  return new QtMetaContainerPrivate::AssociativeConstIterator(
      std::move(*it));
}

//  key_type QtMetaContainerPrivate::AssociativeConstIterator::key() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QtMetaContainerPrivate24AssociativeConstIterator3keyEv(
    const QtMetaContainerPrivate::AssociativeConstIterator *self) {
  return new QVariant(self->key());
}

//  mapped_type QtMetaContainerPrivate::AssociativeConstIterator::value()
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QtMetaContainerPrivate24AssociativeConstIterator5valueEv(
    const QtMetaContainerPrivate::AssociativeConstIterator *self) {
  return new QVariant(self->value());
}

//  mapped_type QtMetaContainerPrivate::AssociativeConstIterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QtMetaContainerPrivate24AssociativeConstIteratordeEv(
    const QtMetaContainerPrivate::AssociativeConstIterator *self) {
  return new QVariant(self->operator*());
}

//  pointer QtMetaContainerPrivate::AssociativeConstIterator::operator->()
//      const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeConstIterator::pointer *ritual_ZNK22QtMetaContainerPrivate24AssociativeConstIteratorptEv(
    const QtMetaContainerPrivate::AssociativeConstIterator *self) {
  return new QtMetaContainerPrivate::AssociativeConstIterator::pointer(
      self->operator->());
}

//  QtMetaContainerPrivate::AssociativeConstIterator::AssociativeConstIterato
//      r(const QtMetaContainerPrivate::AssociativeConstIterator &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeConstIterator *ritual_ZN22QtMetaContainerPrivate24AssociativeConstIteratorC1ERKS0_(
    const QtMetaContainerPrivate::AssociativeConstIterator *other) {
  return new QtMetaContainerPrivate::AssociativeConstIterator(*other);
}

//  QtMetaContainerPrivate::AssociativeConstIterator::~AssociativeConstIterat
//      or()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate24AssociativeConstIteratorD1Ev(
    QtMetaContainerPrivate::AssociativeConstIterator *self) {
  delete self;
}

//  the QMetaType of QtMetaContainerPrivate::AssociativeConstIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_AssociativeConstIterator() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::AssociativeConstIterator>());
}

//  a QtMetaContainerPrivate::AssociativeConstIterator::pointer a ritual of
//      QtMetaContainerPrivate::AssociativeConstIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMetaContainerPrivate_AssociativeConstIterator__QtMetaContainerPrivate_AssociativeConstIterator_pointer(
    QtMetaContainerPrivate::AssociativeConstIterator::pointer *self) {
  delete self;
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.AssociativeConstIterator.__iter__: Qt's public
//  'QConstIterator<QMetaAssociation>
//  &QConstIterator<QMetaAssociation>::operator++()', which the class has
//  of the class template it is built on: the iterator steps to the next
//  entry of its container.
extern "C" Q_DECL_EXPORT
void ritual_cute_meta_associative_const_iterator_step(
    QtMetaContainerPrivate::AssociativeConstIterator *self) {
  ++(*self);
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.AssociativeConstIterator.__iter__: Qt's public
//  'bool QConstIterator<QMetaAssociation>::operator==(const QConstIterator
//  &o) const', which the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
bool ritual_cute_meta_associative_const_iterator_equals(
    const QtMetaContainerPrivate::AssociativeConstIterator *self,
    const QtMetaContainerPrivate::AssociativeConstIterator *other) {
  const QConstIterator<QMetaAssociation> &here = *self;
  const QConstIterator<QMetaAssociation> &there = *other;
  return here == there;
}
