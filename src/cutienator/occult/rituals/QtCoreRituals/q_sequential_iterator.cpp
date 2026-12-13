//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsequentialiterable.h, Qt 6.12.0. Edited by hand on 2026-11-27:
//  the ritual of the destructor the compiler writes for the class, which its
//  cute class calls to remove what Python holds, and which RitualGenerator
//  no longer writes for it. Edited by hand on 2026-12-06:
//  ritual_cute_sequential_iterator_from_iterator and
//  ritual_cute_sequential_iterator_from_meta_iterator, for
//  QSequentialIterator.__init__. Edited by hand on 2026-12-12:
//  ritual_cute_sequential_iterator_value,
//  ritual_cute_sequential_iterator_step,
//  ritual_cute_sequential_iterator_equals_iterator and
//  ritual_cute_sequential_iterator_equals_meta_iterator, for
//  QSequentialIterator.__iter__. Kept as it is when RitualGenerator runs
//  again.
#include <QtCore/qglobal.h>
#if QT_DEPRECATED_SINCE(6, 15)
#include <QtCore/qsequentialiterable.h>
#include <QtCore/QSequentialIterator>
#include <QtCore/qmetasequence.h>
#include <QtCore/qvariant.h>

//  QSequentialIterator::QSequentialIterator(QIterator<QMetaSequence> &&it)
extern "C" Q_DECL_EXPORT
QSequentialIterator *ritual_ZN19QSequentialIteratorC1EO9QIteratorI13QMetaSequenceE(
    QIterator<QMetaSequence> *it) {
  return new QSequentialIterator(std::move(*it));
}

//  QVariantRef<QSequentialIterator> QSequentialIterator::operator*() const
extern "C" Q_DECL_EXPORT
QVariantRef<QSequentialIterator> *ritual_ZNK19QSequentialIteratordeEv(
    const QSequentialIterator *self) {
  return new QVariantRef<QSequentialIterator>(self->operator*());
}

//  QVariantPointer<QSequentialIterator> QSequentialIterator::operator->()
//      const
extern "C" Q_DECL_EXPORT
QVariantPointer<QSequentialIterator> *ritual_ZNK19QSequentialIteratorptEv(
    const QSequentialIterator *self) {
  return new QVariantPointer<QSequentialIterator>(self->operator->());
}

//  a QVariantRef<QSequentialIterator> a ritual of QSequentialIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSequentialIterator__QVariantRef_QSequentialIterator(
    QVariantRef<QSequentialIterator> *self) {
  delete self;
}

//  a QVariantPointer<QSequentialIterator> a ritual of QSequentialIterator
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSequentialIterator__QVariantPointer_QSequentialIterator(
    QVariantPointer<QSequentialIterator> *self) {
  delete self;
}

//  QSequentialIterator::~QSequentialIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSequentialIteratorD1Ev(QSequentialIterator *self) {
  delete self;
}

//  QSequentialIterator::QSequentialIterator(QIterator<QMetaSequence> &&it),
//  written by hand on 2026-12-06, for QSequentialIterator.__init__ given a
//  QSequentialIterator, which C++ takes for the QIterator<QMetaSequence> it
//  is built on. C++ moves 'it' in and leaves it empty; Python keeps its own
//  iterator valid, so Qt's constructor is handed a copy of that
//  QIterator<QMetaSequence>, made by its own copy constructor: it stands at
//  the same element of the same container.
extern "C" Q_DECL_EXPORT
QSequentialIterator *ritual_cute_sequential_iterator_from_iterator(
    const QSequentialIterator *it) {
  QIterator<QMetaSequence> copy(*it);
  return new QSequentialIterator(std::move(copy));
}

//  QSequentialIterator::QSequentialIterator(QIterator<QMetaSequence> &&it),
//  written by hand on 2026-12-06, for QSequentialIterator.__init__ given a
//  QtMetaContainerPrivate::SequentialIterator, the other class of Qt built
//  on QIterator<QMetaSequence>: as the ritual above, on a copy.
extern "C" Q_DECL_EXPORT
QSequentialIterator *ritual_cute_sequential_iterator_from_meta_iterator(
    const QtMetaContainerPrivate::SequentialIterator *it) {
  QIterator<QMetaSequence> copy(*it);
  return new QSequentialIterator(std::move(copy));
}

//  Added by hand on 2026-12-12, for QSequentialIterator.__iter__: Qt's
//  'QVariantRef<QSequentialIterator> QSequentialIterator::operator*()
//  const', taken as a QVariant at once by the 'operator QVariant()' Qt's
//  header writes for QVariantRef<QSequentialIterator>, as C++ takes it:
//  the element the iterator stands at. Qt's 'operator->()' reads the same
//  element: its QVariantPointer gives this QVariantRef by its 'operator*'.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_sequential_iterator_value(
    const QSequentialIterator *self) {
  const QVariant value = self->operator*();
  return new QVariant(value);
}

//  Added by hand on 2026-12-12, for QSequentialIterator.__iter__: Qt's
//  'QIterator<QMetaSequence> &QIterator<QMetaSequence>::operator++()',
//  which the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
void ritual_cute_sequential_iterator_step(QSequentialIterator *self) {
  ++(*self);
}

//  Added by hand on 2026-12-12, for QSequentialIterator.__iter__: Qt's
//  'bool QIterator<QMetaSequence>::operator==(const QIterator &o) const',
//  which the class has of the class template it is built on, given the
//  end of a QSequentialIterable, a QSequentialIterator.
extern "C" Q_DECL_EXPORT
bool ritual_cute_sequential_iterator_equals_iterator(
    const QSequentialIterator *self,
    const QSequentialIterator *other) {
  const QIterator<QMetaSequence> &here = *self;
  const QIterator<QMetaSequence> &there = *other;
  return here == there;
}

//  Added by hand on 2026-12-12, for QSequentialIterator.__iter__: as the
//  ritual above, given the end of a QtMetaContainerPrivate::Sequence, a
//  QtMetaContainerPrivate::SequentialIterator, the other class of Qt
//  built on QIterator<QMetaSequence>, which C++ takes there as well.
extern "C" Q_DECL_EXPORT
bool ritual_cute_sequential_iterator_equals_meta_iterator(
    const QSequentialIterator *self,
    const QtMetaContainerPrivate::SequentialIterator *other) {
  const QIterator<QMetaSequence> &here = *self;
  const QIterator<QMetaSequence> &there = *other;
  return here == there;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 15)

//  the QMetaType of QSequentialIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSequentialIterator() {
  return new QMetaType(QMetaType::fromType<QSequentialIterator>());
}

#endif  // QT_DEPRECATED_SINCE(6, 15)
