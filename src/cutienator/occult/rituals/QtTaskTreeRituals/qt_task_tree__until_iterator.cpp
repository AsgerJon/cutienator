//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qmetatype.h>

//  QtTaskTree::UntilIterator::UntilIterator(const Condition &condition)
extern "C" Q_DECL_EXPORT
QtTaskTree::UntilIterator *ritual_ZN10QtTaskTree13UntilIteratorC1ERKSt8functionIFbxEE(
    const QtTaskTree::Iterator::Condition *condition) {
  return new QtTaskTree::UntilIterator(*condition);
}

//  QtTaskTree::UntilIterator::UntilIterator(const QtTaskTree::UntilIterator
//      &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::UntilIterator *ritual_ZN10QtTaskTree13UntilIteratorC1ERKS0_(
    const QtTaskTree::UntilIterator *other) {
  return new QtTaskTree::UntilIterator(*other);
}

//  QtTaskTree::UntilIterator::~UntilIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree13UntilIteratorD1Ev(
    QtTaskTree::UntilIterator *self) {
  delete self;
}

//  the QMetaType of QtTaskTree::UntilIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_UntilIterator() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::UntilIterator>());
}
