//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qmetatype.h>

//  QtTaskTree::RepeatIterator::RepeatIterator(qsizetype count)
extern "C" Q_DECL_EXPORT
QtTaskTree::RepeatIterator *ritual_ZN10QtTaskTree14RepeatIteratorC1Ex(
    qsizetype count) {
  return new QtTaskTree::RepeatIterator(count);
}

//  QtTaskTree::RepeatIterator::RepeatIterator(const
//      QtTaskTree::RepeatIterator &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::RepeatIterator *ritual_ZN10QtTaskTree14RepeatIteratorC1ERKS0_(
    const QtTaskTree::RepeatIterator *other) {
  return new QtTaskTree::RepeatIterator(*other);
}

//  QtTaskTree::RepeatIterator::~RepeatIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree14RepeatIteratorD1Ev(
    QtTaskTree::RepeatIterator *self) {
  delete self;
}

//  the QMetaType of QtTaskTree::RepeatIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_RepeatIterator() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::RepeatIterator>());
}
