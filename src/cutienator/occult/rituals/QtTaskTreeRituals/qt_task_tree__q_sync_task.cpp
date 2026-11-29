//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::QSyncTask::~QSyncTask()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QSyncTaskD1Ev(QtTaskTree::QSyncTask *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::QSyncTask::QSyncTask(const QtTaskTree::QSyncTask &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::QSyncTask *ritual_ZN10QtTaskTree9QSyncTaskC1ERKS0_(
    const QtTaskTree::QSyncTask *other) {
  return new QtTaskTree::QSyncTask(*other);
}
