//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetasequence.h, Qt 6.12.0. Edited by hand on 2026-11-30: gives
//  the move constructors of QIterator<QMetaSequence> and
//  QConstIterator<QMetaSequence> on Windows, which Qt's library there does
//  not export (see the block after the includes). Edited by hand on
//  2026-12-12: ritual_cute_meta_sequential_iterator_value,
//  ritual_cute_meta_sequential_iterator_step and
//  ritual_cute_meta_sequential_iterator_equals, for
//  QtMetaContainerPrivate.SequentialIterator.__iter__. Kept as it is when
//  RitualGenerator runs again.
#include <QtCore/qmetasequence.h>
#include <QtCore/qvariant.h>

#if defined(Q_OS_WIN) && defined(Q_CC_MSVC)
//  Edited by hand on 2026-11-30: the move constructors the compiler
//  writes for QIterator<QMetaSequence> and QConstIterator<QMetaSequence>.
//  Code here calls them through the import table, as for every member of
//  a class Qt's library exports (the exported QSequentialIterator and
//  QSequentialConstIterator make their bases imported), but Qt's library
//  for Windows exports the copy constructors and not these. They add
//  nothing to their base, so each moves the base QBaseIterator, whose
//  move constructor Qt exports, as the compiler's would, and the import
//  table entry the calls read is given here.
static QIterator<QMetaSequence> *cuteMoveIterator(
    QIterator<QMetaSequence> *self, QIterator<QMetaSequence> *other) {
  ::new (static_cast<void *>(self))
      QBaseIterator<QMetaSequence>(std::move(*other));
  return self;
}

static QConstIterator<QMetaSequence> *cuteMoveConstIterator(
    QConstIterator<QMetaSequence> *self,
    QConstIterator<QMetaSequence> *other) {
  ::new (static_cast<void *>(self))
      QBaseIterator<QMetaSequence>(std::move(*other));
  return self;
}

__declspec(selectany) void *cuteImportMoveIterator __asm__(
    "__imp_??0?$QIterator@VQMetaSequence@@@@QEAA@$$QEAU0@@Z") =
    reinterpret_cast<void *>(&cuteMoveIterator);
__declspec(selectany) void *cuteImportMoveConstIterator __asm__(
    "__imp_??0?$QConstIterator@VQMetaSequence@@@@QEAA@$$QEAU0@@Z") =
    reinterpret_cast<void *>(&cuteMoveConstIterator);
#endif  // defined(Q_OS_WIN) && defined(Q_CC_MSVC)

//  QtMetaContainerPrivate::SequentialIterator::SequentialIterator(QIterator<
//      QMetaSequence> &&it)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialIterator *ritual_ZN22QtMetaContainerPrivate18SequentialIteratorC1EO9QIteratorI13QMetaSequenceE(
    QIterator<QMetaSequence> *it) {
  return new QtMetaContainerPrivate::SequentialIterator(std::move(*it));
}

//  reference QtMetaContainerPrivate::SequentialIterator::operator*() const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialIterator::reference *ritual_ZNK22QtMetaContainerPrivate18SequentialIteratordeEv(
    const QtMetaContainerPrivate::SequentialIterator *self) {
  return new QtMetaContainerPrivate::SequentialIterator::reference(
      self->operator*());
}

//  pointer QtMetaContainerPrivate::SequentialIterator::operator->() const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialIterator::pointer *ritual_ZNK22QtMetaContainerPrivate18SequentialIteratorptEv(
    const QtMetaContainerPrivate::SequentialIterator *self) {
  return new QtMetaContainerPrivate::SequentialIterator::pointer(
      self->operator->());
}

//  reference
//      QtMetaContainerPrivate::SequentialIterator::operator[](qsizetype n)
//      const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialIterator::reference *ritual_ZNK22QtMetaContainerPrivate18SequentialIteratorixEx(
    const QtMetaContainerPrivate::SequentialIterator *self,
    qsizetype n) {
  return new QtMetaContainerPrivate::SequentialIterator::reference(
      self->operator[](
          n));
}

//  QtMetaContainerPrivate::SequentialIterator::~SequentialIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate18SequentialIteratorD1Ev(
    QtMetaContainerPrivate::SequentialIterator *self) {
  delete self;
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.SequentialIterator.__iter__: Qt's 'reference
//  QtMetaContainerPrivate::SequentialIterator::operator*() const', a
//  QVariant::Reference, taken as a QVariant at once by the 'operator
//  QVariant()' Qt's header writes for it, as C++ takes it: the element the
//  iterator stands at. Qt's 'operator->()' reads the same element: its
//  QVariant::Pointer gives this reference by its 'operator*'.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_meta_sequential_iterator_value(
    const QtMetaContainerPrivate::SequentialIterator *self) {
  const QVariant value = self->operator*();
  return new QVariant(value);
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.SequentialIterator.__iter__: Qt's
//  'QIterator<QMetaSequence> &QIterator<QMetaSequence>::operator++()',
//  which the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
void ritual_cute_meta_sequential_iterator_step(
    QtMetaContainerPrivate::SequentialIterator *self) {
  ++(*self);
}

//  Added by hand on 2026-12-12, for
//  QtMetaContainerPrivate.SequentialIterator.__iter__: Qt's 'bool
//  QIterator<QMetaSequence>::operator==(const QIterator &o) const', which
//  the class has of the class template it is built on.
extern "C" Q_DECL_EXPORT
bool ritual_cute_meta_sequential_iterator_equals(
    const QtMetaContainerPrivate::SequentialIterator *self,
    const QtMetaContainerPrivate::SequentialIterator *other) {
  const QIterator<QMetaSequence> &here = *self;
  const QIterator<QMetaSequence> &there = *other;
  return here == there;
}

//  a QtMetaContainerPrivate::SequentialIterator::reference a ritual of
//      QtMetaContainerPrivate::SequentialIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMetaContainerPrivate_SequentialIterator__QtMetaContainerPrivate_SequentialIterator_reference(
    QtMetaContainerPrivate::SequentialIterator::reference *self) {
  delete self;
}

//  a QtMetaContainerPrivate::SequentialIterator::pointer a ritual of
//      QtMetaContainerPrivate::SequentialIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMetaContainerPrivate_SequentialIterator__QtMetaContainerPrivate_SequentialIterator_pointer(
    QtMetaContainerPrivate::SequentialIterator::pointer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaContainerPrivate::SequentialIterator::SequentialIterator(const
//      QtMetaContainerPrivate::SequentialIterator &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialIterator *ritual_ZN22QtMetaContainerPrivate18SequentialIteratorC1ERKS0_(
    const QtMetaContainerPrivate::SequentialIterator *other) {
  return new QtMetaContainerPrivate::SequentialIterator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMetaContainerPrivate::SequentialIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_SequentialIterator() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::SequentialIterator>());
}
