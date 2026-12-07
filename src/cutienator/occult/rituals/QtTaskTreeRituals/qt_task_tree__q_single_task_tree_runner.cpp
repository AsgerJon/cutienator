//  Written by hand on 2026-11-25 from QtTaskTree/qtasktreerunner.h, Qt
//  6.12.0, from Qt's source. Kept as it is when the generator runs again.
//  'QSingleTaskTreeRunner' is final and has no virtual function: no Cute
//  class and no 'take'. Not written: 'start' or 'enqueue' (templates) and
//  'startImpl' or 'enqueueImpl' (they take std::function).
//  Edited by hand on 2026-12-06: ritual_cute_tree_setup_handler,
//  ritual_cute_tree_done_handler and the two rituals dropping what they
//  give, for 'start' of QSingleTaskTreeRunner and QParallelTaskTreeRunner
//  and 'enqueue' of QSequentialTaskTreeRunner.
#include <QtTaskTree/qttasktreeglobal.h>
#include <QtTaskTree/qtasktreerunner.h>
#include <memory>

//  QtTaskTree::QSingleTaskTreeRunner::QSingleTaskTreeRunner()
extern "C" Q_DECL_EXPORT
QtTaskTree::QSingleTaskTreeRunner *ritual_ZN10QtTaskTree21QSingleTaskTreeRunnerC1Ev() {
  return new QtTaskTree::QSingleTaskTreeRunner();
}

//  QtTaskTree::QSingleTaskTreeRunner::~QSingleTaskTreeRunner()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree21QSingleTaskTreeRunnerD1Ev(
    QtTaskTree::QSingleTaskTreeRunner *self) {
  delete self;
}

//  bool QtTaskTree::QSingleTaskTreeRunner::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtTaskTree21QSingleTaskTreeRunner9isRunningEv(
    const QtTaskTree::QSingleTaskTreeRunner *self) {
  return self->isRunning();
}

//  void QtTaskTree::QSingleTaskTreeRunner::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree21QSingleTaskTreeRunner6cancelEv(
    QtTaskTree::QSingleTaskTreeRunner *self) {
  self->cancel();
}

//  void QtTaskTree::QSingleTaskTreeRunner::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree21QSingleTaskTreeRunner5resetEv(
    QtTaskTree::QSingleTaskTreeRunner *self) {
  self->reset();
}

//  QSingleTaskTreeRunnerPrivate *QtTaskTree::QSingleTaskTreeRunner::d_func()
extern "C" Q_DECL_EXPORT
QtTaskTree::QSingleTaskTreeRunnerPrivate *ritual_ZN10QtTaskTree21QSingleTaskTreeRunner6d_funcEv(
    QtTaskTree::QSingleTaskTreeRunner *self) {
  return self->d_func();
}

//  const QSingleTaskTreeRunnerPrivate
//      *QtTaskTree::QSingleTaskTreeRunner::d_func() const
extern "C" Q_DECL_EXPORT
const QtTaskTree::QSingleTaskTreeRunnerPrivate *ritual_ZNK10QtTaskTree21QSingleTaskTreeRunner6d_funcEv(
    const QtTaskTree::QSingleTaskTreeRunner *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtTaskTree/qtasktree.h>

//  void QtTaskTree::QSingleTaskTreeRunner::startImpl(const Group &recipe,
//      const TreeSetupHandler &setupHandler, const TreeDoneHandler
//      &doneHandler, CallDone callDone)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree21QSingleTaskTreeRunner9startImplERKNS_5GroupERKSt8functionIFvRNS_9QTaskTreeEEERKS4_IFvRKS5_NS_8DoneWithEEE6QFlagsINS_12CallDoneFlagEE(
    QtTaskTree::QSingleTaskTreeRunner *self,
    const QtTaskTree::Group *recipe,
    const QtTaskTree::TreeSetupHandler *setupHandler,
    const QtTaskTree::TreeDoneHandler *doneHandler,
    int callDone) {
  self->startImpl(
      *recipe,
      *setupHandler,
      *doneHandler,
      QFlags<QtTaskTree::CallDoneFlag>::fromInt(callDone));
}

//  QtTaskTree::wrapTreeSetupHandler<Handler>(Handler &&handler), written by
//  hand on 2026-12-06, for 'start' and 'enqueue' of the three task tree
//  runners, each of which is one line in Qt: its 'startImpl' or
//  'enqueueImpl' with what this template and 'wrapTreeDoneHandler' give.
//  Gives a new TreeSetupHandler, which the ritual of that inner step takes
//  by its address: Qt's template with a functor of C++ around two
//  functions of C that Python hands over, or, with no 'call', the empty
//  handler C++ writes '{}'. Qt copies the handler where it keeps it and
//  calls it as a task tree is about to start: the functor calls 'call'
//  with 'key' and the task tree. Python keeps its function as long as a
//  copy lives: 'drop' is called with 'key' when the last one goes, which
//  the shared pointer counts.
extern "C" Q_DECL_EXPORT
QtTaskTree::TreeSetupHandler *ritual_cute_tree_setup_handler(
    void (*call)(void *, QtTaskTree::QTaskTree *),
    void (*drop)(void *),
    void *key) {
  if (!call)
    return new QtTaskTree::TreeSetupHandler();
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::TreeSetupHandler(QtTaskTree::wrapTreeSetupHandler(
      [call, held](QtTaskTree::QTaskTree &taskTree) {
        call(held.get(), &taskTree);
      }));
}

//  QtTaskTree::wrapTreeDoneHandler<Handler>(Handler &&handler), written by
//  hand on 2026-12-06, as ritual_cute_tree_setup_handler: gives a new
//  TreeDoneHandler. Qt calls it as a task tree is done: the functor calls
//  'call' with 'key', the task tree and the number of the DoneWith.
extern "C" Q_DECL_EXPORT
QtTaskTree::TreeDoneHandler *ritual_cute_tree_done_handler(
    void (*call)(void *, const QtTaskTree::QTaskTree *, int),
    void (*drop)(void *),
    void *key) {
  if (!call)
    return new QtTaskTree::TreeDoneHandler();
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::TreeDoneHandler(QtTaskTree::wrapTreeDoneHandler(
      [call, held](const QtTaskTree::QTaskTree &taskTree,
                   QtTaskTree::DoneWith result) {
        call(held.get(), &taskTree, static_cast<int>(result));
      }));
}

//  A QtTaskTree::TreeSetupHandler ritual_cute_tree_setup_handler gave,
//  written by hand on 2026-12-06: removes it, once the inner step has
//  taken its copies.
extern "C" Q_DECL_EXPORT
void ritual_cute_tree_setup_handler_drop(
    QtTaskTree::TreeSetupHandler *self) {
  delete self;
}

//  A QtTaskTree::TreeDoneHandler ritual_cute_tree_done_handler gave,
//  written by hand on 2026-12-06: removes it, once the inner step has
//  taken its copies.
extern "C" Q_DECL_EXPORT
void ritual_cute_tree_done_handler_drop(
    QtTaskTree::TreeDoneHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::QSingleTaskTreeRunner, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QSingleTaskTreeRunner() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QSingleTaskTreeRunner>());
}
