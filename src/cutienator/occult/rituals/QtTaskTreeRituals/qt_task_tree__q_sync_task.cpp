//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_sync_task, for
//  QSyncTask(handler).
#include <QtTaskTree/qtasktree.h>
#include <memory>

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

//  QtTaskTree::QSyncTask::QSyncTask<Handler>(Handler &&handler), written by
//  hand on 2026-12-06, for QSyncTask(handler): Qt's template with a functor
//  of C++ around two functions of C that Python hands over. Qt keeps the
//  functor in the task and in every copy of it, a recipe and a running task
//  tree among them, and calls it as the task runs: the functor calls 'call'
//  with 'key', and the number that gives is the DoneResult. Python keeps
//  its function as long: 'drop' is called with 'key' when the last copy of
//  the functor goes, which the shared pointer counts.
extern "C" Q_DECL_EXPORT
QtTaskTree::QSyncTask *ritual_cute_sync_task(
    int (*call)(void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::QSyncTask([call, held]() {
    return static_cast<QtTaskTree::DoneResult>(call(held.get()));
  });
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::QSyncTask, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QSyncTask() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QSyncTask>());
}
