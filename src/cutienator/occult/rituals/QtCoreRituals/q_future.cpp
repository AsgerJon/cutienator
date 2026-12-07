//  Written by hand on 2026-12-07, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. The rituals of the cute QFuture
//  (QtCore/_q_future.py) that do not depend on what the future gives, and
//  those of Qt's QFuture<void>. Qt's QFuture is a class template, a
//  pattern for classes, which RitualGenerator does not read. The rituals
//  of one QFuture<T> that a function of Qt gives stand in the ritual file
//  of that function, under a tag the cute QFuture is told:
//  'ritual_cute_future_base_<tag>', 'ritual_cute_future_result_at_<tag>'
//  and 'ritual_cute_future_results_<tag>', with the ritual removing it.
//  The tag of QFuture<void> is 'void'.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#include <QtCore/qfuture.h>
#include <QtCore/qfutureinterface.h>

//  Written by hand on 2026-12-07, for 'QFuture()': Qt's
//  'QFuture<void>::QFuture()', a future that is canceled and finished and
//  gives nothing.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_void_new() {
  return new QFuture<void>();
}

//  Written by hand on 2026-12-07, for 'QFuture(other)': Qt's 'template
//  <typename U> QFuture<void>::QFuture(const QFuture<U> &other)', which
//  C++ also calls by itself where a QFuture<void> is taken. It copies the
//  state of 'other' alone, 'd(other.d)', and that state is the
//  QFutureInterfaceBase the cute QFuture holds of 'other', copied by
//  'QFutureInterfaceBase::get': so the new future is made of that one, by
//  Qt's own constructor taking it.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_void_of(QFutureInterfaceBase *state) {
  return new QFuture<void>(state);
}

//  Written by hand on 2026-12-07: the state of a QFuture<void>, as Qt's
//  'QFutureInterfaceBase::get' copies it. Every function of QFuture that
//  does not depend on what the future gives runs on this state alone, as
//  'd.isStarted()'; a copy shares the one state of the future.
extern "C" Q_DECL_EXPORT
QFutureInterfaceBase *ritual_cute_future_base_void(
    const QFuture<void> *self) {
  return new QFutureInterfaceBase(QFutureInterfaceBase::get(*self));
}

//  Written by hand on 2026-12-07: removes a QFuture<void> Python owns.
extern "C" Q_DECL_EXPORT
void ritual_cute_future_void_drop(QFuture<void> *self) {
  delete self;
}

//  Written by hand on 2026-12-07, for 'QFuture.waitForFinished': Qt's
//  'void QFutureInterfaceBase::waitForFinished()', on which
//  'QFuture<T>::waitForFinished()' runs for every T. Qt throws again the
//  exception the future holds, and nothing thrown may leave a ritual: so
//  it is caught here, and false comes back where Qt threw.
extern "C" Q_DECL_EXPORT
bool ritual_cute_future_wait_for_finished(QFutureInterfaceBase *state) {
  try {
    state->waitForFinished();
  } catch (...) {
    return false;
  }
  return true;
}

#endif  // QT_CONFIG(future)
