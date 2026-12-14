//  Written by hand on 2026-12-07, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. The rituals of the cute QFuture
//  (QtCore/_q_future.py) that do not depend on what the future gives, and
//  those of Qt's QFuture<void>. Qt's QFuture is a class template, a
//  pattern for classes, which RitualGenerator does not read. The rituals
//  of one QFuture<T> that a function of Qt gives stand in the ritual file
//  of that function, under a tag the cute QFuture is told:
//  'ritual_cute_future_base_<tag>', 'ritual_cute_future_result_at_<tag>'
//  and 'ritual_cute_future_results_<tag>', with the ritual removing it.
//  The tag of QFuture<void> is 'void'. Edited by hand on 2026-12-14 (the
//  ledger's P90): the eight rituals 'ritual_cute_future_then...',
//  'ritual_cute_future_on_failed...' and
//  'ritual_cute_future_on_canceled...', for 'QFuture.then', 'onFailed'
//  and 'onCanceled'.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#include <QtCore/qfuture.h>
#include <QtCore/qfutureinterface.h>
#include <QtCore/qobject.h>
#include <QtCore/qthreadpool.h>
#include <memory>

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

//  The functions of C that Python hands a ritual below: Qt's functor calls
//  the first with the key Python knows its own function by, and the
//  second is called with that key when Qt lets go of the functor.
typedef void (*CuteFutureCall)(void *);

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.then(function)': Qt's 'template <class Function>
//  QFuture<ResultType<Function>> QFuture<T>::then(Function &&function)', a
//  function template taking a function of C++, which the compiler makes a
//  function of for one functor alone. It runs on a QFuture<void> made of
//  the state of the future, which every QFuture<T> shares with its copies,
//  with a functor of C++ around two functions of C that Python hands over.
//  Qt calls the functor once the work of the future has ended with its
//  results, at once where it has ended already, and not at all where it
//  was canceled or ended with an exception: the functor calls 'call' with
//  'key'. Qt keeps the functor until the work has ended, and Python its
//  function as long: 'drop' is called with 'key' when the last copy of the
//  functor goes, called or not. The shared pointer counts the copies, as
//  C++ copies and moves a functor on its way in. The functor gives
//  nothing, so Qt gives a QFuture<void>, of which a copy is made for
//  Python.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_then(
    QFutureInterfaceBase *state,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.then([call, held]() { call(held.get()); }));
}

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.then(policy, function)': Qt's 'template <class Function>
//  QFuture<ResultType<Function>> QFuture<T>::then(QtFuture::Launch policy,
//  Function &&function)', as above. With 'Async' Qt runs the functor in a
//  thread of its global thread pool.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_then_launch(
    QFutureInterfaceBase *state,
    int policy,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(future.then(
      static_cast<QtFuture::Launch>(policy),
      [call, held]() { call(held.get()); }));
}

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.then(pool, function)': Qt's 'template <class Function>
//  QFuture<ResultType<Function>> QFuture<T>::then(QThreadPool *pool,
//  Function &&function)', as above. Qt runs the functor in a thread of
//  'pool'.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_then_pool(
    QFutureInterfaceBase *state,
    QThreadPool *pool,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.then(pool, [call, held]() { call(held.get()); }));
}

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.then(context, function)': Qt's 'template <class Function>
//  QFuture<ResultType<Function>> QFuture<T>::then(QObject *context,
//  Function &&function)', as above. Qt runs the functor in the thread of
//  'context', and lets go of it, never called, where 'context' goes
//  first.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_then_context(
    QFutureInterfaceBase *state,
    QObject *context,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.then(context, [call, held]() { call(held.get()); }));
}

#ifndef QT_NO_EXCEPTIONS
//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.onFailed(function)': Qt's 'template <class Function> QFuture<T>
//  QFuture<T>::onFailed(Function &&handler)', a function template, on a
//  QFuture<void> made of the state of the future, as 'then' above. Qt
//  calls the functor where the work ended with an exception of C++, of
//  any type, as the functor takes nothing; the exception itself is not
//  handed over. The functor gives nothing, as a handler of a QFuture<void>
//  does.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_on_failed(
    QFutureInterfaceBase *state,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.onFailed([call, held]() { call(held.get()); }));
}

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.onFailed(context, function)': Qt's 'template <class Function>
//  QFuture<T> QFuture<T>::onFailed(QObject *context, Function &&handler)',
//  as above, in the thread of 'context'.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_on_failed_context(
    QFutureInterfaceBase *state,
    QObject *context,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.onFailed(context, [call, held]() { call(held.get()); }));
}
#endif  // QT_NO_EXCEPTIONS

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.onCanceled(function)': Qt's 'template <class Function>
//  QFuture<T> QFuture<T>::onCanceled(Function &&handler)', a function
//  template, on a QFuture<void> made of the state of the future, as 'then'
//  above. Qt calls the functor where the work was canceled. Qt keeps this
//  functor for as long as the state of the future lives, and Python its
//  function as long.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_on_canceled(
    QFutureInterfaceBase *state,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.onCanceled([call, held]() { call(held.get()); }));
}

//  Written by hand on 2026-12-14 (the ledger's P90), for
//  'QFuture.onCanceled(context, function)': Qt's 'template <class Function>
//  QFuture<T> QFuture<T>::onCanceled(QObject *context, Function
//  &&handler)', as above, in the thread of 'context'.
extern "C" Q_DECL_EXPORT
QFuture<void> *ritual_cute_future_on_canceled_context(
    QFutureInterfaceBase *state,
    QObject *context,
    CuteFutureCall call,
    CuteFutureCall drop,
    void *key) {
  std::shared_ptr<void> held(key, drop);
  QFuture<void> future(state);
  return new QFuture<void>(
      future.onCanceled(context, [call, held]() { call(held.get()); }));
}

#endif  // QT_CONFIG(future)
