//  Written by hand on 2026-11-25 from QtTaskTree/qtasktreerunner.h, Qt
//  6.12.0, from Qt's source. Kept as it is when the generator runs again.
//  'QSequentialTaskTreeRunner' is final and has no virtual function: no Cute
//  class and no 'take'. Not written: 'start' or 'enqueue' (templates) and
//  'startImpl' or 'enqueueImpl' (they take std::function).
//  Edited by hand on 2026-12-08 (Qt's public API alone): ritual_cute_sequential_runner_enqueue, for
//  'enqueue', on Qt's public template.
#include <QtTaskTree/qttasktreeglobal.h>
#include <QtTaskTree/qtasktreerunner.h>

//  QtTaskTree::QSequentialTaskTreeRunner::QSequentialTaskTreeRunner()
extern "C" Q_DECL_EXPORT
QtTaskTree::QSequentialTaskTreeRunner *ritual_ZN10QtTaskTree25QSequentialTaskTreeRunnerC1Ev() {
  return new QtTaskTree::QSequentialTaskTreeRunner();
}

//  QtTaskTree::QSequentialTaskTreeRunner::~QSequentialTaskTreeRunner()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree25QSequentialTaskTreeRunnerD1Ev(
    QtTaskTree::QSequentialTaskTreeRunner *self) {
  delete self;
}

//  bool QtTaskTree::QSequentialTaskTreeRunner::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtTaskTree25QSequentialTaskTreeRunner9isRunningEv(
    const QtTaskTree::QSequentialTaskTreeRunner *self) {
  return self->isRunning();
}

//  void QtTaskTree::QSequentialTaskTreeRunner::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner6cancelEv(
    QtTaskTree::QSequentialTaskTreeRunner *self) {
  self->cancel();
}

//  void QtTaskTree::QSequentialTaskTreeRunner::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner5resetEv(
    QtTaskTree::QSequentialTaskTreeRunner *self) {
  self->reset();
}

//  void QtTaskTree::QSequentialTaskTreeRunner::cancelCurrent()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner13cancelCurrentEv(
    QtTaskTree::QSequentialTaskTreeRunner *self) {
  self->cancelCurrent();
}

//  void QtTaskTree::QSequentialTaskTreeRunner::resetCurrent()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner12resetCurrentEv(
    QtTaskTree::QSequentialTaskTreeRunner *self) {
  self->resetCurrent();
}



//  Added by hand on 2026-12-08 (Qt's public API alone), for QSequentialTaskTreeRunner.enqueue:
//  Qt's public template 'void QtTaskTree::QSequentialTaskTreeRunner::enqueue(const
//  Group &recipe, SetupHandler &&setupHandler, DoneHandler &&doneHandler,
//  CallDone callDone)' with the two handlers ritual_cute_tree_setup_handler
//  and ritual_cute_tree_done_handler gave, as a TreeSetupHandler and a
//  TreeDoneHandler, of which the template takes copies; an empty one is no
//  handler, as C++ writes '{}'. 'callDone' is the number of the flags.
extern "C" Q_DECL_EXPORT
void ritual_cute_sequential_runner_enqueue(
    QtTaskTree::QSequentialTaskTreeRunner *self,
    const QtTaskTree::Group *recipe,
    const QtTaskTree::TreeSetupHandler *setupHandler,
    const QtTaskTree::TreeDoneHandler *doneHandler,
    int callDone) {
  self->enqueue(
      *recipe, QtTaskTree::TreeSetupHandler(*setupHandler),
      QtTaskTree::TreeDoneHandler(*doneHandler),
      QtTaskTree::CallDone::fromInt(callDone));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtTaskTree/qtasktree.h>


//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::QSequentialTaskTreeRunner, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QSequentialTaskTreeRunner() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QSequentialTaskTreeRunner>());
}
