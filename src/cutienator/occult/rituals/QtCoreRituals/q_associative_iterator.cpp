//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qassociativeiterable.h, Qt 6.12.0. Edited by hand on 2026-11-27:
//  the ritual of the destructor the compiler writes for the class, which its
//  cute class calls to remove what Python holds, and which the generator no
//  longer writes for it. Edited by hand on 2026-12-06:
//  ritual_cute_associative_iterator_from_iterator and
//  ritual_cute_associative_iterator_from_meta_iterator, for
//  QAssociativeIterator.__init__. Kept as it is when the generator runs
//  again. Edited by hand on 2026-12-12:
//  ritual_cute_associative_iterator_value, for QAssociativeIterator.value,
//  and ritual_cute_associative_iterator_read,
//  ritual_cute_associative_iterator_step and
//  ritual_cute_associative_iterator_equals, for
//  QAssociativeIterator.__iter__.
#include <QtCore/qglobal.h>
#if QT_DEPRECATED_SINCE(6, 15)
#include <QtCore/qassociativeiterable.h>
#include <QtCore/qvariant.h>
#include <QtCore/QAssociativeIterator>
#include <QtCore/qmetaassociation.h>

//  QAssociativeIterator::QAssociativeIterator(QIterator<QMetaAssociation>
//      &&it)
extern "C" Q_DECL_EXPORT
QAssociativeIterator *ritual_ZN20QAssociativeIteratorC1EO9QIteratorI16QMetaAssociationE(
    QIterator<QMetaAssociation> *it) {
  return new QAssociativeIterator(std::move(*it));
}

//  QVariant QAssociativeIterator::key() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QAssociativeIterator3keyEv(
    const QAssociativeIterator *self) {
  return new QVariant(self->key());
}

//  QVariantRef<QAssociativeIterator> QAssociativeIterator::value() const
extern "C" Q_DECL_EXPORT
QVariantRef<QAssociativeIterator> *ritual_ZNK20QAssociativeIterator5valueEv(
    const QAssociativeIterator *self) {
  return new QVariantRef<QAssociativeIterator>(self->value());
}

//  QVariantRef<QAssociativeIterator> QAssociativeIterator::operator*() const
extern "C" Q_DECL_EXPORT
QVariantRef<QAssociativeIterator> *ritual_ZNK20QAssociativeIteratordeEv(
    const QAssociativeIterator *self) {
  return new QVariantRef<QAssociativeIterator>(self->operator*());
}

//  QVariantPointer<QAssociativeIterator> QAssociativeIterator::operator->()
//      const
extern "C" Q_DECL_EXPORT
QVariantPointer<QAssociativeIterator> *ritual_ZNK20QAssociativeIteratorptEv(
    const QAssociativeIterator *self) {
  return new QVariantPointer<QAssociativeIterator>(self->operator->());
}

//  a QVariantRef<QAssociativeIterator> a ritual of QAssociativeIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAssociativeIterator__QVariantRef_QAssociativeIterator(
    QVariantRef<QAssociativeIterator> *self) {
  delete self;
}

//  a QVariantPointer<QAssociativeIterator> a ritual of QAssociativeIterator
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAssociativeIterator__QVariantPointer_QAssociativeIterator(
    QVariantPointer<QAssociativeIterator> *self) {
  delete self;
}

//  QAssociativeIterator::~QAssociativeIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAssociativeIteratorD1Ev(QAssociativeIterator *self) {
  delete self;
}

//  QAssociativeIterator::QAssociativeIterator(QIterator<QMetaAssociation>
//      &&it), written by hand on 2026-12-06, for
//  QAssociativeIterator.__init__ given a QAssociativeIterator, which C++
//  takes for the QIterator<QMetaAssociation> it is built on. C++ moves
//  'it' in and leaves it empty; Python keeps its own iterator valid, so
//  Qt's constructor is handed a copy of that QIterator<QMetaAssociation>,
//  made by its own copy constructor: it stands at the same entry of the
//  same container.
extern "C" Q_DECL_EXPORT
QAssociativeIterator *ritual_cute_associative_iterator_from_iterator(
    const QAssociativeIterator *it) {
  QIterator<QMetaAssociation> copy(*it);
  return new QAssociativeIterator(std::move(copy));
}

//  QAssociativeIterator::QAssociativeIterator(QIterator<QMetaAssociation>
//      &&it), written by hand on 2026-12-06, for
//  QAssociativeIterator.__init__ given a
//  QtMetaContainerPrivate::AssociativeIterator, the other class of Qt built
//  on QIterator<QMetaAssociation>: as the ritual above, on a copy.
extern "C" Q_DECL_EXPORT
QAssociativeIterator *ritual_cute_associative_iterator_from_meta_iterator(
    const QtMetaContainerPrivate::AssociativeIterator *it) {
  QIterator<QMetaAssociation> copy(*it);
  return new QAssociativeIterator(std::move(copy));
}

//  Added by hand on 2026-12-12, for QAssociativeIterator.value: Qt's
//  public 'QVariantRef<QAssociativeIterator> QAssociativeIterator::value()
//  const', taken as a QVariant at once, by the public 'operator QVariant()'
//  Qt's header writes for it, as C++ takes it: the mapped value at the
//  iterator, or an invalid QVariant where the container maps none, as Qt
//  then hands its QVariantRef no iterator (qassociativeiterable.cpp). Only
//  'operator*()', which the ritual below reads, gives the key there.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_associative_iterator_value(
    const QAssociativeIterator *self) {
  const QVariant value = self->value();
  return new QVariant(value);
}

//  Added by hand on 2026-12-12, for QAssociativeIterator.__iter__: Qt's
//  public 'QVariantRef<QAssociativeIterator>
//  QAssociativeIterator::operator*() const', taken as a QVariant at once,
//  as the ritual above takes 'value()': the mapped value, or the key where
//  the container maps none, as Qt then hands its QVariantRef this iterator.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_associative_iterator_read(
    const QAssociativeIterator *self) {
  const QVariant value = self->operator*();
  return new QVariant(value);
}

//  Added by hand on 2026-12-12, for QAssociativeIterator.__iter__: Qt's
//  public 'QIterator<QMetaAssociation>
//  &QIterator<QMetaAssociation>::operator++()', which the class has of the
//  class template it is built on: the iterator steps to the next entry.
extern "C" Q_DECL_EXPORT
void ritual_cute_associative_iterator_step(QAssociativeIterator *self) {
  ++(*self);
}

//  Added by hand on 2026-12-12, for QAssociativeIterator.__iter__: Qt's
//  public 'bool QIterator<QMetaAssociation>::operator==(const QIterator &o)
//  const', which the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
bool ritual_cute_associative_iterator_equals(
    const QAssociativeIterator *self,
    const QAssociativeIterator *other) {
  const QIterator<QMetaAssociation> &here = *self;
  const QIterator<QMetaAssociation> &there = *other;
  return here == there;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 15)

//  the QMetaType of QAssociativeIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAssociativeIterator() {
  return new QMetaType(QMetaType::fromType<QAssociativeIterator>());
}

#endif  // QT_DEPRECATED_SINCE(6, 15)
