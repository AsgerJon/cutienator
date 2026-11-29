//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::ParallelLimit::ParallelLimit(int limit)
extern "C" Q_DECL_EXPORT
QtTaskTree::ParallelLimit *ritual_ZN10QtTaskTree13ParallelLimitC1Ei(
    int limit) {
  return new QtTaskTree::ParallelLimit(limit);
}

//  QtTaskTree::ParallelLimit::~ParallelLimit()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree13ParallelLimitD1Ev(
    QtTaskTree::ParallelLimit *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::ParallelLimit::ParallelLimit(const QtTaskTree::ParallelLimit
//      &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ParallelLimit *ritual_ZN10QtTaskTree13ParallelLimitC1ERKS0_(
    const QtTaskTree::ParallelLimit *other) {
  return new QtTaskTree::ParallelLimit(*other);
}
