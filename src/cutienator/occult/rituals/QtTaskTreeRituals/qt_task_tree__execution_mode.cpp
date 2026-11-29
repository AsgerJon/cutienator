//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::ExecutionMode::ExecutionMode(int limit)
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutionMode *ritual_ZN10QtTaskTree13ExecutionModeC1Ei(
    int limit) {
  return new QtTaskTree::ExecutionMode(limit);
}

//  QtTaskTree::ExecutionMode::~ExecutionMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree13ExecutionModeD1Ev(
    QtTaskTree::ExecutionMode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::ExecutionMode::ExecutionMode(const QtTaskTree::ExecutionMode
//      &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutionMode *ritual_ZN10QtTaskTree13ExecutionModeC1ERKS0_(
    const QtTaskTree::ExecutionMode *other) {
  return new QtTaskTree::ExecutionMode(*other);
}
