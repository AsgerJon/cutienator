//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::UntilIterator::UntilIterator(const Condition &condition)
extern "C" Q_DECL_EXPORT
QtTaskTree::UntilIterator *ritual_ZN10QtTaskTree13UntilIteratorC1ERKSt8functionIFbxEE(
    const QtTaskTree::Iterator::Condition *condition) {
  return new QtTaskTree::UntilIterator(*condition);
}

//  QtTaskTree::UntilIterator::~UntilIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree13UntilIteratorD1Ev(
    QtTaskTree::UntilIterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::UntilIterator::UntilIterator(const QtTaskTree::UntilIterator
//      &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::UntilIterator *ritual_ZN10QtTaskTree13UntilIteratorC1ERKS0_(
    const QtTaskTree::UntilIterator *other) {
  return new QtTaskTree::UntilIterator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::UntilIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_UntilIterator() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::UntilIterator>());
}
