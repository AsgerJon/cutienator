//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetasequence.h, Qt 6.12.0. Edited by hand on 2026-11-30: gives
//  the move constructors of QIterator<QMetaSequence> and
//  QConstIterator<QMetaSequence> on Windows, which Qt's library there does
//  not export (see the block after the includes). Edited by hand on
//  2026-12-12: ritual_cute_meta_sequential_const_iterator_step and
//  ritual_cute_meta_sequential_const_iterator_equal, for
//  QtMetaContainerPrivate.SequentialConstIterator.__iter__. Kept as it is
//  when the generator runs again.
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

//  QtMetaContainerPrivate::SequentialConstIterator::SequentialConstIterator(
//      QConstIterator<QMetaSequence> &&it)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialConstIterator *ritual_ZN22QtMetaContainerPrivate23SequentialConstIteratorC1EO14QConstIteratorI13QMetaSequenceE(
    QConstIterator<QMetaSequence> *it) {
  return new QtMetaContainerPrivate::SequentialConstIterator(std::move(*it));
}

//  value_type QtMetaContainerPrivate::SequentialConstIterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QtMetaContainerPrivate23SequentialConstIteratordeEv(
    const QtMetaContainerPrivate::SequentialConstIterator *self) {
  return new QVariant(self->operator*());
}

//  pointer QtMetaContainerPrivate::SequentialConstIterator::operator->()
//      const
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialConstIterator::pointer *ritual_ZNK22QtMetaContainerPrivate23SequentialConstIteratorptEv(
    const QtMetaContainerPrivate::SequentialConstIterator *self) {
  return new QtMetaContainerPrivate::SequentialConstIterator::pointer(
      self->operator->());
}

//  value_type
//      QtMetaContainerPrivate::SequentialConstIterator::operator[](qsizetype
//      n) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QtMetaContainerPrivate23SequentialConstIteratorixEx(
    const QtMetaContainerPrivate::SequentialConstIterator *self,
    qsizetype n) {
  return new QVariant(self->operator[](n));
}

//  QtMetaContainerPrivate::SequentialConstIterator::~SequentialConstIterator
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate23SequentialConstIteratorD1Ev(
    QtMetaContainerPrivate::SequentialConstIterator *self) {
  delete self;
}

//  a QtMetaContainerPrivate::SequentialConstIterator::pointer a ritual of
//      QtMetaContainerPrivate::SequentialConstIterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMetaContainerPrivate_SequentialConstIterator__QtMetaContainerPrivate_SequentialConstIterator_pointer(
    QtMetaContainerPrivate::SequentialConstIterator::pointer *self) {
  delete self;
}

//  QConstIterator<QMetaSequence>
//      &QConstIterator<QMetaSequence>::operator++(), written by hand on
//  2026-12-12, for
//  QtMetaContainerPrivate.SequentialConstIterator.__iter__: steps the
//  iterator to the next element, by the public step of Qt's class it is
//  built on, which asks the container's QMetaSequence.
extern "C" Q_DECL_EXPORT
void ritual_cute_meta_sequential_const_iterator_step(
    QtMetaContainerPrivate::SequentialConstIterator *self) {
  ++*self;
}

//  bool QConstIterator<QMetaSequence>::operator==(const QConstIterator &o)
//      const, written by hand on 2026-12-12, for
//  QtMetaContainerPrivate.SequentialConstIterator.__iter__: whether the
//  iterator stands where 'other' stands, the end its iterable gives, a
//  QtMetaContainerPrivate::SequentialConstIterator or a
//  QSequentialConstIterator: both are built on
//  QConstIterator<QMetaSequence>, which compares them by the container's
//  QMetaSequence.
extern "C" Q_DECL_EXPORT
bool ritual_cute_meta_sequential_const_iterator_equal(
    const QtMetaContainerPrivate::SequentialConstIterator *self,
    const QConstIterator<QMetaSequence> *other) {
  return *self == *other;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaContainerPrivate::SequentialConstIterator::SequentialConstIterator(
//      const QtMetaContainerPrivate::SequentialConstIterator &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::SequentialConstIterator *ritual_ZN22QtMetaContainerPrivate23SequentialConstIteratorC1ERKS0_(
    const QtMetaContainerPrivate::SequentialConstIterator *other) {
  return new QtMetaContainerPrivate::SequentialConstIterator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMetaContainerPrivate::SequentialConstIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_SequentialConstIterator() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::SequentialConstIterator>());
}
