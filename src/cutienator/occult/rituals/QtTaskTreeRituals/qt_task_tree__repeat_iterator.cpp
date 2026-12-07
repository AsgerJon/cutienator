//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::RepeatIterator::RepeatIterator(qsizetype count)
extern "C" Q_DECL_EXPORT
QtTaskTree::RepeatIterator *ritual_ZN10QtTaskTree14RepeatIteratorC1Ex(
    qsizetype count) {
  return new QtTaskTree::RepeatIterator(count);
}

//  QtTaskTree::RepeatIterator::~RepeatIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree14RepeatIteratorD1Ev(
    QtTaskTree::RepeatIterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::RepeatIterator::RepeatIterator(const
//      QtTaskTree::RepeatIterator &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::RepeatIterator *ritual_ZN10QtTaskTree14RepeatIteratorC1ERKS0_(
    const QtTaskTree::RepeatIterator *other) {
  return new QtTaskTree::RepeatIterator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::RepeatIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_RepeatIterator() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::RepeatIterator>());
}
