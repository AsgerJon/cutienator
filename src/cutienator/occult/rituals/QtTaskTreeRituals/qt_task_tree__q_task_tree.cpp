//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: 'd_func' gives the private class as
//  QtTaskTree::<Class>Private, as the compiler needs it written.
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-06: ritual_cute_setup_storage_handler, for
//  QTaskTree.setupStorageHandler.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <functional>
#include <memory>

//  Only a class built on QtTaskTree::QTaskTree may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtTaskTree_QTaskTree : QtTaskTree::QTaskTree {
  using QtTaskTree::QTaskTree::event;
};

//  A QtTaskTree::QTaskTree that Python can take functions over in. Every QtTaskTree::QTaskTree
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtTaskTree_QTaskTreeCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtTaskTree_QTaskTreeCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QTaskTreeCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QTaskTreeCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QTaskTreeCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QTaskTreeCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QTaskTreeCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtTaskTree_QTaskTree : public QtTaskTree::QTaskTree {
public:
  using QtTaskTree::QTaskTree::QTaskTree;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QtTaskTree::QTaskTree::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall0 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QtTaskTree::QTaskTree::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall1 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall2 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall3 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall4 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall5 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQtTaskTree_QTaskTreeCall6 call = reinterpret_cast<CuteQtTaskTree_QTaskTreeCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QtTaskTree::QTaskTree::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QtTaskTree::QTaskTree::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtTaskTree::QTaskTree::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QtTaskTree9QTaskTree10metaObjectEv(
    const QtTaskTree::QTaskTree *self) {
  return self->metaObject();
}

//  void *QtTaskTree::QTaskTree::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QtTaskTree9QTaskTree11qt_metacastEPKc(
    QtTaskTree::QTaskTree *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QtTaskTree::QTaskTree::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QtTaskTree9QTaskTree2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtTaskTree::QTaskTree::tr(s, c, n));
}

//  QTaskTreePrivate *QtTaskTree::QTaskTree::d_func()
extern "C" Q_DECL_EXPORT
QtTaskTree::QTaskTreePrivate *ritual_ZN10QtTaskTree9QTaskTree6d_funcEv(
    QtTaskTree::QTaskTree *self) {
  return self->d_func();
}

//  const QTaskTreePrivate *QtTaskTree::QTaskTree::d_func() const
extern "C" Q_DECL_EXPORT
const QtTaskTree::QTaskTreePrivate *ritual_ZNK10QtTaskTree9QTaskTree6d_funcEv(
    const QtTaskTree::QTaskTree *self) {
  return self->d_func();
}

//  QtTaskTree::QTaskTree::QTaskTree()
extern "C" Q_DECL_EXPORT
QtTaskTree::QTaskTree *ritual_ZN10QtTaskTree9QTaskTreeC1Ev() {
  return new CuteQtTaskTree_QTaskTree();
}

//  qsizetype QtTaskTree::QTaskTree::progressMaximum() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QtTaskTree9QTaskTree15progressMaximumEv(
    const QtTaskTree::QTaskTree *self) {
  return self->progressMaximum();
}

//  a Python function taken by a CuteQtTaskTree_QTaskTree, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtTaskTree_QTaskTree(
    QtTaskTree::QTaskTree *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtTaskTree_QTaskTree *>(self)->take(key, call);
}

//  the method list moc wrote for QtTaskTree::QTaskTree, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtTaskTree_QTaskTree() {
  return &QtTaskTree::QTaskTree::staticMetaObject;
}

//  bool QtTaskTree::QTaskTree::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QtTaskTree9QTaskTree5eventEP6QEvent(
    QtTaskTree::QTaskTree *self,
    QEvent *event) {
  return static_cast<OwnQtTaskTree_QTaskTree *>(self)->OwnQtTaskTree_QTaskTree::event(
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  QtTaskTree::QTaskTree::QTaskTree(QObject *parent)
extern "C" Q_DECL_EXPORT
QtTaskTree::QTaskTree *ritual_ZN10QtTaskTree9QTaskTreeC1EP7QObject(
    QObject *parent) {
  return new CuteQtTaskTree_QTaskTree(parent);
}

//  QtTaskTree::QTaskTree::QTaskTree(const Group &recipe, QObject *parent)
extern "C" Q_DECL_EXPORT
QtTaskTree::QTaskTree *ritual_ZN10QtTaskTree9QTaskTreeC1ERKNS_5GroupEP7QObject(
    const QtTaskTree::Group *recipe,
    QObject *parent) {
  return new CuteQtTaskTree_QTaskTree(*recipe, parent);
}

//  void QtTaskTree::QTaskTree::setRecipe(const Group &recipe)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree9setRecipeERKNS_5GroupE(
    QtTaskTree::QTaskTree *self,
    const QtTaskTree::Group *recipe) {
  self->setRecipe(*recipe);
}

//  void QtTaskTree::QTaskTree::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree5startEv(QtTaskTree::QTaskTree *self) {
  self->start();
}

//  void QtTaskTree::QTaskTree::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree6cancelEv(QtTaskTree::QTaskTree *self) {
  self->cancel();
}

//  bool QtTaskTree::QTaskTree::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtTaskTree9QTaskTree9isRunningEv(
    const QtTaskTree::QTaskTree *self) {
  return self->isRunning();
}

//  DoneWith QtTaskTree::QTaskTree::runBlocking()
extern "C" Q_DECL_EXPORT
QtTaskTree::DoneWith ritual_ZN10QtTaskTree9QTaskTree11runBlockingEv(
    QtTaskTree::QTaskTree *self) {
  return self->runBlocking();
}

//  DoneWith QtTaskTree::QTaskTree::runBlocking(const Group &recipe)
extern "C" Q_DECL_EXPORT
QtTaskTree::DoneWith ritual_ZN10QtTaskTree9QTaskTree11runBlockingERKNS_5GroupE(
    const QtTaskTree::Group *recipe) {
  return QtTaskTree::QTaskTree::runBlocking(*recipe);
}

//  qsizetype QtTaskTree::QTaskTree::asyncCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QtTaskTree9QTaskTree10asyncCountEv(
    const QtTaskTree::QTaskTree *self) {
  return self->asyncCount();
}

//  qsizetype QtTaskTree::QTaskTree::taskCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QtTaskTree9QTaskTree9taskCountEv(
    const QtTaskTree::QTaskTree *self) {
  return self->taskCount();
}

//  qsizetype QtTaskTree::QTaskTree::progressValue() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QtTaskTree9QTaskTree13progressValueEv(
    const QtTaskTree::QTaskTree *self) {
  return self->progressValue();
}

//  void QtTaskTree::QTaskTree::started()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree7startedEv(QtTaskTree::QTaskTree *self) {
  self->started();
}

//  void QtTaskTree::QTaskTree::done(QtTaskTree::DoneWith result)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree4doneENS_8DoneWithE(
    QtTaskTree::QTaskTree *self,
    QtTaskTree::DoneWith result) {
  self->done(result);
}

//  void QtTaskTree::QTaskTree::asyncCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree17asyncCountChangedEx(
    QtTaskTree::QTaskTree *self,
    qsizetype count) {
  self->asyncCountChanged(count);
}

//  void QtTaskTree::QTaskTree::progressValueChanged(qsizetype value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree20progressValueChangedEx(
    QtTaskTree::QTaskTree *self,
    qsizetype value) {
  self->progressValueChanged(value);
}

//  bool QtTaskTree::QTaskTree::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QtTaskTree9QTaskTree5eventEP6QEvent(
    QtTaskTree::QTaskTree *self,
    QEvent *event) {
  return self->event(event);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int QtTaskTree::QTaskTree::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QtTaskTree9QTaskTree11qt_metacallEN11QMetaObject4CallEiPPv(
    QtTaskTree::QTaskTree *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QtTaskTree::QTaskTree::~QTaskTree()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTreeD1Ev(QtTaskTree::QTaskTree *self) {
  delete self;
}

#if QT_CONFIG(future)
//  DoneWith QtTaskTree::QTaskTree::runBlocking(const QFuture<void> &future)
extern "C" Q_DECL_EXPORT
QtTaskTree::DoneWith ritual_ZN10QtTaskTree9QTaskTree11runBlockingERK7QFutureIvE(
    QtTaskTree::QTaskTree *self,
    const QFuture<void> *future) {
  return self->runBlocking(*future);
}
#endif  // QT_CONFIG(future)

#if QT_CONFIG(future)
//  DoneWith QtTaskTree::QTaskTree::runBlocking(const Group &recipe, const
//      QFuture<void> &future)
extern "C" Q_DECL_EXPORT
QtTaskTree::DoneWith ritual_ZN10QtTaskTree9QTaskTree11runBlockingERKNS_5GroupERK7QFutureIvE(
    const QtTaskTree::Group *recipe,
    const QFuture<void> *future) {
  return QtTaskTree::QTaskTree::runBlocking(*recipe, *future);
}
#endif  // QT_CONFIG(future)

//  void QtTaskTree::QTaskTree::setupStorageHandler(const StorageBase
//      &storage, const StorageBase::StorageHandler &setupHandler, const
//      StorageBase::StorageHandler &doneHandler)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9QTaskTree19setupStorageHandlerERKNS_11StorageBaseERKSt8functionIFvPvEES9_(
    QtTaskTree::QTaskTree *self,
    const QtTaskTree::StorageBase *storage,
    const QtTaskTree::StorageBase::StorageHandler *setupHandler,
    const QtTaskTree::StorageBase::StorageHandler *doneHandler) {
  self->setupStorageHandler(*storage, *setupHandler, *doneHandler);
}

//  void QtTaskTree::QTaskTree::setupStorageHandler(const StorageBase
//      &storage, const StorageBase::StorageHandler &setupHandler, const
//      StorageBase::StorageHandler &doneHandler), written by hand on
//  2026-12-06, for QTaskTree.setupStorageHandler. One handler a call:
//  'which' says where it goes (0 the setup handler, 1 the done handler)
//  and the other place is the empty std::function, which Qt passes over,
//  so two calls do what one call with both does. The handler is a functor
//  of C++ calling 'call' with 'key' and the address of the storage struct
//  Qt hands it. Qt keeps it in the task tree until the tree goes or
//  another handler of the storage takes its place, and Python its
//  function as long: 'drop' is called with 'key' when the last copy goes,
//  which the shared pointer counts; each handler has a key of its own, so
//  one let go is let go at once. Without 'call', Qt is handed two empty
//  functions, as C++ handing it no handler.
extern "C" Q_DECL_EXPORT
void ritual_cute_setup_storage_handler(
    void (*call)(void *, void *),
    void (*drop)(void *),
    void *key,
    QtTaskTree::QTaskTree *self,
    const QtTaskTree::StorageBase *storage,
    int which) {
  const QtTaskTree::StorageBase::StorageHandler none;
  if (!call) {
    self->setupStorageHandler(*storage, none, none);
    return;
  }
  std::shared_ptr<void> held(key, drop);
  const QtTaskTree::StorageBase::StorageHandler handler =
      [call, held](void *data) { call(held.get(), data); };
  if (which == 0)
    self->setupStorageHandler(*storage, handler, none);
  else
    self->setupStorageHandler(*storage, none, handler);
}
