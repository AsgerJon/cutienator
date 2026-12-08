//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::Iterator::Iterator(const Iterator &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Iterator *ritual_ZN10QtTaskTree8IteratorC1ERKS0_(
    const QtTaskTree::Iterator *other) {
  return new QtTaskTree::Iterator(*other);
}

//  QtTaskTree::Iterator::Iterator(Iterator &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Iterator *ritual_ZN10QtTaskTree8IteratorC1EOS0_(
    QtTaskTree::Iterator *other) {
  return new QtTaskTree::Iterator(std::move(*other));
}

//  void QtTaskTree::Iterator::swap(Iterator &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree8Iterator4swapERS0_(
    QtTaskTree::Iterator *self,
    QtTaskTree::Iterator *other) {
  self->swap(*other);
}

//  qsizetype QtTaskTree::Iterator::iteration() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QtTaskTree8Iterator9iterationEv(
    const QtTaskTree::Iterator *self) {
  return self->iteration();
}
