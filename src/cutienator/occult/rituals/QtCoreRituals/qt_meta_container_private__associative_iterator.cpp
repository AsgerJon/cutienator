//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaassociation.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_meta_associative_iterator_value, for
//  QtMetaContainerPrivate.AssociativeIterator.value and __iter__, and
//  ritual_cute_meta_associative_iterator_step and
//  ritual_cute_meta_associative_iterator_equals, for its __iter__, added by
//  hand on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qmetaassociation.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>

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

//  QtMetaContainerPrivate::AssociativeIterator::AssociativeIterator(const
//      QtMetaContainerPrivate::AssociativeIterator &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::AssociativeIterator *ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorC1ERKS0_(
    const QtMetaContainerPrivate::AssociativeIterator *other) {
  return new QtMetaContainerPrivate::AssociativeIterator(*other);
}

//  QtMetaContainerPrivate::AssociativeIterator::~AssociativeIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorD1Ev(
    QtMetaContainerPrivate::AssociativeIterator *self) {
  delete self;
}

//  the QMetaType of QtMetaContainerPrivate::AssociativeIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_AssociativeIterator() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::AssociativeIterator>());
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

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.AssociativeIterator.value and __iter__: Qt's
//  public 'reference QtMetaContainerPrivate::AssociativeIterator::value()
//  const', which is Qt's 'operator*()', a QVariant::Reference, taken as a
//  QVariant at once by the public 'operator QVariant()' Qt's header writes
//  for it, as C++ takes it: the mapped value at the iterator; where the
//  container maps none, an invalid QVariant, as Qt's
//  QtPrivate::associativeIteratorToVariant reads it.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_meta_associative_iterator_value(
    const QtMetaContainerPrivate::AssociativeIterator *self) {
  const QVariant value = self->value();
  return new QVariant(value);
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.AssociativeIterator.__iter__: Qt's public
//  'QIterator<QMetaAssociation> &QIterator<QMetaAssociation>::operator++()',
//  which the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
void ritual_cute_meta_associative_iterator_step(
    QtMetaContainerPrivate::AssociativeIterator *self) {
  ++(*self);
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.AssociativeIterator.__iter__: Qt's public 'bool
//  QIterator<QMetaAssociation>::operator==(const QIterator &o) const',
//  which the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
bool ritual_cute_meta_associative_iterator_equals(
    const QtMetaContainerPrivate::AssociativeIterator *self,
    const QtMetaContainerPrivate::AssociativeIterator *other) {
  const QIterator<QMetaAssociation> &here = *self;
  const QIterator<QMetaAssociation> &there = *other;
  return here == there;
}
