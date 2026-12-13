//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsequentialiterable.h, Qt 6.12.0. Edited by hand on 2026-11-27:
//  the ritual of the destructor the compiler writes for the class, which its
//  cute class calls to remove what Python holds, and which the generator no
//  longer writes for it. Edited by hand on 2026-12-06:
//  ritual_cute_sequential_const_iterator_from_iterator and
//  ritual_cute_sequential_const_iterator_from_meta_iterator, for
//  QSequentialConstIterator.__init__. Edited by hand on 2026-12-12:
//  ritual_cute_sequential_const_iterator_step and
//  ritual_cute_sequential_const_iterator_equal, for
//  QSequentialConstIterator.__iter__. Kept as it is when the generator runs
//  again.
#include <QtCore/qglobal.h>
#if QT_DEPRECATED_SINCE(6, 15)
#include <QtCore/qsequentialiterable.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetasequence.h>

//  QSequentialConstIterator::QSequentialConstIterator(QConstIterator<QMetaSe
//      quence> &&it)
extern "C" Q_DECL_EXPORT
QSequentialConstIterator *ritual_ZN24QSequentialConstIteratorC1EO14QConstIteratorI13QMetaSequenceE(
    QConstIterator<QMetaSequence> *it) {
  return new QSequentialConstIterator(std::move(*it));
}

//  QVariant QSequentialConstIterator::operator*() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK24QSequentialConstIteratordeEv(
    const QSequentialConstIterator *self) {
  return new QVariant(self->operator*());
}

//  QSequentialConstIterator::~QSequentialConstIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSequentialConstIteratorD1Ev(
    QSequentialConstIterator *self) {
  delete self;
}

//  QSequentialConstIterator::QSequentialConstIterator(
//      QConstIterator<QMetaSequence> &&it), written by hand on 2026-12-06,
//  for QSequentialConstIterator.__init__ given a QSequentialConstIterator,
//  which C++ takes for the QConstIterator<QMetaSequence> it is built on.
//  C++ moves 'it' in and leaves it empty; Python keeps its own iterator
//  valid, so Qt's constructor is handed a copy of that
//  QConstIterator<QMetaSequence>, made by its own copy constructor: it
//  stands at the same element of the same container.
extern "C" Q_DECL_EXPORT
QSequentialConstIterator *
ritual_cute_sequential_const_iterator_from_iterator(
    const QSequentialConstIterator *it) {
  QConstIterator<QMetaSequence> copy(*it);
  return new QSequentialConstIterator(std::move(copy));
}

//  QSequentialConstIterator::QSequentialConstIterator(
//      QConstIterator<QMetaSequence> &&it), written by hand on 2026-12-06,
//  for QSequentialConstIterator.__init__ given a
//  QtMetaContainerPrivate::SequentialConstIterator, the other class of Qt
//  built on QConstIterator<QMetaSequence>: as the ritual above, on a copy.
extern "C" Q_DECL_EXPORT
QSequentialConstIterator *
ritual_cute_sequential_const_iterator_from_meta_iterator(
    const QtMetaContainerPrivate::SequentialConstIterator *it) {
  QConstIterator<QMetaSequence> copy(*it);
  return new QSequentialConstIterator(std::move(copy));
}

//  QConstIterator<QMetaSequence>
//      &QConstIterator<QMetaSequence>::operator++(), written by hand on
//  2026-12-12, for QSequentialConstIterator.__iter__:
//  steps the iterator to the next element, by the public step of Qt's
//  class it is built on, which asks the container's QMetaSequence.
extern "C" Q_DECL_EXPORT
void ritual_cute_sequential_const_iterator_step(
    QSequentialConstIterator *self) {
  ++*self;
}

//  bool QConstIterator<QMetaSequence>::operator==(const QConstIterator &o)
//      const, written by hand on 2026-12-12, for
//  QSequentialConstIterator.__iter__: whether the iterator stands where
//  'other' stands, the end its iterable gives, a QSequentialConstIterator
//  or a QtMetaContainerPrivate::SequentialConstIterator: both are built on
//  QConstIterator<QMetaSequence>, which compares them by the container's
//  QMetaSequence.
extern "C" Q_DECL_EXPORT
bool ritual_cute_sequential_const_iterator_equal(
    const QSequentialConstIterator *self,
    const QConstIterator<QMetaSequence> *other) {
  return *self == *other;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 15)

//  QVariantConstPointer QSequentialConstIterator::operator->() const
extern "C" Q_DECL_EXPORT
QVariantConstPointer *ritual_ZNK24QSequentialConstIteratorptEv(
    const QSequentialConstIterator *self) {
  return new QVariantConstPointer(self->operator->());
}

//  a QVariantConstPointer a ritual of QSequentialConstIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSequentialConstIterator__QVariantConstPointer(
    QVariantConstPointer *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 15)

//  the QMetaType of QSequentialConstIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSequentialConstIterator() {
  return new QMetaType(QMetaType::fromType<QSequentialConstIterator>());
}

#endif  // QT_DEPRECATED_SINCE(6, 15)
