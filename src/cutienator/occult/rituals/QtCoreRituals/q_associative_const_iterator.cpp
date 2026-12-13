//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qassociativeiterable.h, Qt 6.12.0. Edited by hand on 2026-11-27:
//  the ritual of the destructor the compiler writes for the class, which its
//  cute class calls to remove what Python holds, and which the generator no
//  longer writes for it. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-06: ritual_cute_associative_const_iterator_of
//  and ritual_cute_associative_const_iterator_of_meta, for
//  QAssociativeConstIterator.__init__. Edited by hand on 2026-12-12:
//  ritual_cute_associative_const_iterator_step and
//  ritual_cute_associative_const_iterator_equals, for
//  QAssociativeConstIterator.__iter__.
#include <QtCore/qglobal.h>
#if QT_DEPRECATED_SINCE(6, 15)
#include <QtCore/qassociativeiterable.h>
#include <QtCore/qmetaassociation.h>
#include <QtCore/qvariant.h>

//  QAssociativeConstIterator::QAssociativeConstIterator(QConstIterator<QMeta
//      Association> &&it)
extern "C" Q_DECL_EXPORT
QAssociativeConstIterator *ritual_ZN25QAssociativeConstIteratorC1EO14QConstIteratorI16QMetaAssociationE(
    QConstIterator<QMetaAssociation> *it) {
  return new QAssociativeConstIterator(std::move(*it));
}

//  QVariant QAssociativeConstIterator::key() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK25QAssociativeConstIterator3keyEv(
    const QAssociativeConstIterator *self) {
  return new QVariant(self->key());
}

//  QVariant QAssociativeConstIterator::value() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK25QAssociativeConstIterator5valueEv(
    const QAssociativeConstIterator *self) {
  return new QVariant(self->value());
}

//  QVariant QAssociativeConstIterator::operator*() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK25QAssociativeConstIteratordeEv(
    const QAssociativeConstIterator *self) {
  return new QVariant(self->operator*());
}

//  QAssociativeConstIterator::~QAssociativeConstIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAssociativeConstIteratorD1Ev(
    QAssociativeConstIterator *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 15)

//  QVariantConstPointer QAssociativeConstIterator::operator->() const
extern "C" Q_DECL_EXPORT
QVariantConstPointer *ritual_ZNK25QAssociativeConstIteratorptEv(
    const QAssociativeConstIterator *self) {
  return new QVariantConstPointer(self->operator->());
}

//  a QVariantConstPointer a ritual of QAssociativeConstIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAssociativeConstIterator__QVariantConstPointer(
    QVariantConstPointer *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by hand on 2026-12-06, for QAssociativeConstIterator.__init__:
//  Qt's 'QAssociativeConstIterator::QAssociativeConstIterator(
//  QConstIterator<QMetaAssociation> &&it)', for each class Python has of
//  a QConstIterator<QMetaAssociation>: QAssociativeConstIterator and
//  QtMetaContainerPrivate::AssociativeConstIterator. C++ empties the
//  iterator it moves from; Python keeps its own valid, so Qt moves from
//  a copy made here by Qt's copy constructor, which copies the position
//  through the iterable's QMetaAssociation.

#if QT_DEPRECATED_SINCE(6, 15)

extern "C" Q_DECL_EXPORT
QAssociativeConstIterator *ritual_cute_associative_const_iterator_of(
    const QAssociativeConstIterator *it) {
  QConstIterator<QMetaAssociation> copy(*it);
  return new QAssociativeConstIterator(std::move(copy));
}

extern "C" Q_DECL_EXPORT
QAssociativeConstIterator *ritual_cute_associative_const_iterator_of_meta(
    const QtMetaContainerPrivate::AssociativeConstIterator *it) {
  QConstIterator<QMetaAssociation> copy(*it);
  return new QAssociativeConstIterator(std::move(copy));
}

//  Added by hand on 2026-12-12, for QAssociativeConstIterator.__iter__:
//  Qt's public 'QConstIterator<QMetaAssociation>
//  &QConstIterator<QMetaAssociation>::operator++()', which the class has
//  of the class template it is built on: the iterator steps to the next
//  entry of its container.
extern "C" Q_DECL_EXPORT
void ritual_cute_associative_const_iterator_step(
    QAssociativeConstIterator *self) {
  ++(*self);
}

//  Added by hand on 2026-12-12, for QAssociativeConstIterator.__iter__:
//  Qt's public 'bool QConstIterator<QMetaAssociation>::operator==(const
//  QConstIterator &o) const', which the class has of the class template
//  it is built on: whether the two stand at the same entry, as the
//  QMetaAssociation of the container compares them.
extern "C" Q_DECL_EXPORT
bool ritual_cute_associative_const_iterator_equals(
    const QAssociativeConstIterator *self,
    const QAssociativeConstIterator *other) {
  const QConstIterator<QMetaAssociation> &here = *self;
  const QConstIterator<QMetaAssociation> &there = *other;
  return here == there;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 15)

//  the QMetaType of QAssociativeConstIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAssociativeConstIterator() {
  return new QMetaType(QMetaType::fromType<QAssociativeConstIterator>());
}

#endif  // QT_DEPRECATED_SINCE(6, 15)
