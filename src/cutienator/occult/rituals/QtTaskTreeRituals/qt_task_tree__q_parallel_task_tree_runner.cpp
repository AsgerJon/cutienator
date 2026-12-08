//  Written by hand on 2026-11-25 from QtTaskTree/qtasktreerunner.h, Qt
//  6.12.0, from Qt's source. Kept as it is when the generator runs again.
//  'QParallelTaskTreeRunner' is final and has no virtual function: no Cute
//  class and no 'take'. Not written: 'start' (a template) and
//  'startImpl' (it takes std::function).
#include <QtTaskTree/qttasktreeglobal.h>
#include <QtTaskTree/qtasktreerunner.h>

//  QtTaskTree::QParallelTaskTreeRunner::QParallelTaskTreeRunner()
extern "C" Q_DECL_EXPORT
QtTaskTree::QParallelTaskTreeRunner *ritual_ZN10QtTaskTree23QParallelTaskTreeRunnerC1Ev() {
  return new QtTaskTree::QParallelTaskTreeRunner();
}

//  QtTaskTree::QParallelTaskTreeRunner::~QParallelTaskTreeRunner()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree23QParallelTaskTreeRunnerD1Ev(
    QtTaskTree::QParallelTaskTreeRunner *self) {
  delete self;
}

//  bool QtTaskTree::QParallelTaskTreeRunner::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtTaskTree23QParallelTaskTreeRunner9isRunningEv(
    const QtTaskTree::QParallelTaskTreeRunner *self) {
  return self->isRunning();
}

//  void QtTaskTree::QParallelTaskTreeRunner::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree23QParallelTaskTreeRunner6cancelEv(
    QtTaskTree::QParallelTaskTreeRunner *self) {
  self->cancel();
}

//  void QtTaskTree::QParallelTaskTreeRunner::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree23QParallelTaskTreeRunner5resetEv(
    QtTaskTree::QParallelTaskTreeRunner *self) {
  self->reset();
}



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtTaskTree/qtasktree.h>


//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::QParallelTaskTreeRunner, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QParallelTaskTreeRunner() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QParallelTaskTreeRunner>());
}
