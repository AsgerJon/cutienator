//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qthreadfunctiontask.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: 'd_func' gives the private class as
//  QtTaskTree::<Class>Private, as the compiler needs it written.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtTaskTree/qttasktreeglobal.h>
#if QT_CONFIG(concurrent)
#if QT_CONFIG(concurrent)
#include <QtTaskTree/qthreadfunctiontask.h>

//  QThreadFunctionBasePrivate *QtTaskTree::QThreadFunctionBase::d_func()
extern "C" Q_DECL_EXPORT
QtTaskTree::QThreadFunctionBasePrivate *ritual_ZN10QtTaskTree19QThreadFunctionBase6d_funcEv(
    QtTaskTree::QThreadFunctionBase *self) {
  return self->d_func();
}

//  const QThreadFunctionBasePrivate
//      *QtTaskTree::QThreadFunctionBase::d_func() const
extern "C" Q_DECL_EXPORT
const QtTaskTree::QThreadFunctionBasePrivate *ritual_ZNK10QtTaskTree19QThreadFunctionBase6d_funcEv(
    const QtTaskTree::QThreadFunctionBase *self) {
  return self->d_func();
}

//  QtTaskTree::QThreadFunctionBase::~QThreadFunctionBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QThreadFunctionBaseD1Ev(
    QtTaskTree::QThreadFunctionBase *self) {
  delete self;
}

#endif  // QT_CONFIG(concurrent)
#endif  // QT_CONFIG(concurrent)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(concurrent)
#if QT_CONFIG(concurrent)

//  QtTaskTree::QThreadFunctionBase::QThreadFunctionBase()
extern "C" Q_DECL_EXPORT
QtTaskTree::QThreadFunctionBase *ritual_ZN10QtTaskTree19QThreadFunctionBaseC1Ev() {
  return new QtTaskTree::QThreadFunctionBase();
}

//  void QtTaskTree::QThreadFunctionBase::setThreadPool(QThreadPool *pool)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QThreadFunctionBase13setThreadPoolEP11QThreadPool(
    QtTaskTree::QThreadFunctionBase *self,
    QThreadPool *pool) {
  self->setThreadPool(pool);
}

//  QThreadPool *QtTaskTree::QThreadFunctionBase::threadPool() const
extern "C" Q_DECL_EXPORT
QThreadPool *ritual_ZNK10QtTaskTree19QThreadFunctionBase10threadPoolEv(
    const QtTaskTree::QThreadFunctionBase *self) {
  return self->threadPool();
}

//  void QtTaskTree::QThreadFunctionBase::setAutoDelayedSync(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QThreadFunctionBase18setAutoDelayedSyncEb(
    QtTaskTree::QThreadFunctionBase *self,
    bool on) {
  self->setAutoDelayedSync(on);
}

//  bool QtTaskTree::QThreadFunctionBase::isAutoDelayedSync() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtTaskTree19QThreadFunctionBase17isAutoDelayedSyncEv(
    const QtTaskTree::QThreadFunctionBase *self) {
  return self->isAutoDelayedSync();
}

//  void QtTaskTree::QThreadFunctionBase::setSyncSkipped(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QThreadFunctionBase14setSyncSkippedEb(
    QtTaskTree::QThreadFunctionBase *self,
    bool on) {
  self->setSyncSkipped(on);
}

//  bool QtTaskTree::QThreadFunctionBase::isSyncSkipped() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtTaskTree19QThreadFunctionBase13isSyncSkippedEv(
    const QtTaskTree::QThreadFunctionBase *self) {
  return self->isSyncSkipped();
}

//  void QtTaskTree::QThreadFunctionBase::syncAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QThreadFunctionBase7syncAllEv() {
  QtTaskTree::QThreadFunctionBase::syncAll();
}

#endif  // QT_CONFIG(concurrent)
#endif  // QT_CONFIG(concurrent)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(concurrent)
#if QT_CONFIG(concurrent)

//  void QtTaskTree::QThreadFunctionBase::storeFuture(const QFuture<void>
//      &future)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QThreadFunctionBase11storeFutureERK7QFutureIvE(
    QtTaskTree::QThreadFunctionBase *self,
    const QFuture<void> *future) {
  self->storeFuture(*future);
}

#endif  // QT_CONFIG(concurrent)
#endif  // QT_CONFIG(concurrent)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(concurrent)
#if QT_CONFIG(concurrent)

//  the QMetaType of QtTaskTree::QThreadFunctionBase, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QThreadFunctionBase() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QThreadFunctionBase>());
}

#endif  // QT_CONFIG(concurrent)
#endif  // QT_CONFIG(concurrent)
