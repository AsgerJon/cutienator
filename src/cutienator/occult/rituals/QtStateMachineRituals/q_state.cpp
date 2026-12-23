//  Written by dev_tooling.RitualGenerator from the records of
//  QtStateMachine/qstate.h, Qt 6.12.0. Changes made here are lost, save what
//  the constructors, 'setErrorState', 'setInitialState' and 'addTransition'
//  from a signal do beside Qt's own, written by hand on 2026-12-23, and the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtStateMachine/qstate.h>
#include <QtCore/qstring.h>
#include <QtStateMachine/qabstracttransition.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtStateMachine/qsignaltransition.h>

//  Of the ritual file of QStateMachine.
void cuteForgetState(QAbstractState *state);

//  By hand on 2026-12-23 (the ledger's P251): has the machine of a state
//  forget it as it goes.
template <typename State>
static State *cuteFollowed(State *state) {
  cuteForgetState(state);
  return state;
}

//  Of the ritual file of QSignalTransition.
void cuteFollowSender(QSignalTransition *self, const QObject *sender);
#include <QtCore/QBindable>
#include <QtStateMachine/QAbstractState>
#include <QtStateMachine/QState>

//  Only a class built on QState may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQState : QState {
  using QState::onEntry;
  using QState::onExit;
  using QState::event;
};

//  A QState that Python can take functions over in. Every QState
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQStateCall0)(const void *, QEvent *, int *);
typedef void (*CuteQStateCall1)(const void *, QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStateCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStateCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStateCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStateCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStateCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStateCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStateCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQState : public QState {
public:
  using QState::QState;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QAbstractState7onEntryEP6QEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QAbstractState6onExitEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QState::onEntry(QEvent *event)
  void onEntry(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQStateCall0 cuteCall = reinterpret_cast<CuteQStateCall0>(taken[0]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QState::onEntry(event);
  }

  //  void QState::onExit(QEvent *event)
  void onExit(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQStateCall1 cuteCall = reinterpret_cast<CuteQStateCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QState::onExit(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QState::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQStateCall2 cuteCall = reinterpret_cast<CuteQStateCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QState::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQStateCall3 cuteCall = reinterpret_cast<CuteQStateCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQStateCall4 cuteCall = reinterpret_cast<CuteQStateCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQStateCall5 cuteCall = reinterpret_cast<CuteQStateCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQStateCall6 cuteCall = reinterpret_cast<CuteQStateCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQStateCall7 cuteCall = reinterpret_cast<CuteQStateCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQStateCall8 cuteCall = reinterpret_cast<CuteQStateCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QState::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return QState::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QState::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK6QState10metaObjectEv(const QState *self) {
  return self->metaObject();
}

//  void *QState::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QState11qt_metacastEPKc(QState *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QState::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QState11qt_metacallEN11QMetaObject4CallEiPPv(
    QState *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QState::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QState2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QState::tr(s, c, n));
}

//  QState::QState(QState *parent)
extern "C" Q_DECL_EXPORT
QState *ritual_ZN6QStateC1EPS_(QState *parent) {
  return cuteFollowed(new CuteQState(parent));
}

//  QState::QState(ChildMode childMode, QState *parent)
extern "C" Q_DECL_EXPORT
QState *ritual_ZN6QStateC1ENS_9ChildModeEPS_(
    QState::ChildMode childMode,
    QState *parent) {
  return cuteFollowed(new CuteQState(childMode, parent));
}

//  QState::~QState()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QStateD1Ev(QState *self) {
  delete self;
}

//  QAbstractState *QState::errorState() const
extern "C" Q_DECL_EXPORT
QAbstractState *ritual_ZNK6QState10errorStateEv(const QState *self) {
  return self->errorState();
}

//  void QState::setErrorState(QAbstractState *state)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState13setErrorStateEP14QAbstractState(
    QState *self,
    QAbstractState *state) {
  self->setErrorState(state);
  //  By hand on 2026-12-23 (the ledger's P251): Qt goes to an error state
  //  by its address, also where it is gone.
  if (state)
    QObject::connect(
        state, &QObject::destroyed, self,
        [self, state] {
          if (self->errorState() == state)
            self->setErrorState(nullptr);
        },
        Qt::DirectConnection);
}

//  QBindable<QAbstractState *> QState::bindableErrorState()
extern "C" Q_DECL_EXPORT
QBindable<QAbstractState *> *ritual_ZN6QState18bindableErrorStateEv(
    QState *self) {
  return new QBindable<QAbstractState *>(self->bindableErrorState());
}

//  void QState::addTransition(QAbstractTransition *transition)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState13addTransitionEP19QAbstractTransition(
    QState *self,
    QAbstractTransition *transition) {
  self->addTransition(transition);
}

//  QSignalTransition *QState::addTransition(const QObject *sender, const
//      char *signal, QAbstractState *target)
extern "C" Q_DECL_EXPORT
QSignalTransition *ritual_ZN6QState13addTransitionEPK7QObjectPKcP14QAbstractState(
    QState *self,
    const QObject *sender,
    const char *signal,
    QAbstractState *target) {
  QSignalTransition *const made = self->addTransition(sender, signal, target);
  cuteFollowSender(made, sender);
  return made;
}

//  QAbstractTransition *QState::addTransition(QAbstractState *target)
extern "C" Q_DECL_EXPORT
QAbstractTransition *ritual_ZN6QState13addTransitionEP14QAbstractState(
    QState *self,
    QAbstractState *target) {
  return self->addTransition(target);
}

//  void QState::removeTransition(QAbstractTransition *transition)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState16removeTransitionEP19QAbstractTransition(
    QState *self,
    QAbstractTransition *transition) {
  self->removeTransition(transition);
}

//  QList<QAbstractTransition *> QState::transitions() const
extern "C" Q_DECL_EXPORT
QList<QAbstractTransition *> *ritual_ZNK6QState11transitionsEv(
    const QState *self) {
  return new QList<QAbstractTransition *>(self->transitions());
}

//  QAbstractState *QState::initialState() const
extern "C" Q_DECL_EXPORT
QAbstractState *ritual_ZNK6QState12initialStateEv(const QState *self) {
  return self->initialState();
}

//  void QState::setInitialState(QAbstractState *state)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState15setInitialStateEP14QAbstractState(
    QState *self,
    QAbstractState *state) {
  self->setInitialState(state);
  //  By hand on 2026-12-23 (the ledger's P251): Qt goes to an initial
  //  state by its address, also where it is gone.
  if (state)
    QObject::connect(
        state, &QObject::destroyed, self,
        [self, state] {
          if (self->initialState() == state)
            self->setInitialState(nullptr);
        },
        Qt::DirectConnection);
}

//  QBindable<QAbstractState *> QState::bindableInitialState()
extern "C" Q_DECL_EXPORT
QBindable<QAbstractState *> *ritual_ZN6QState20bindableInitialStateEv(
    QState *self) {
  return new QBindable<QAbstractState *>(self->bindableInitialState());
}

//  ChildMode QState::childMode() const
extern "C" Q_DECL_EXPORT
QState::ChildMode ritual_ZNK6QState9childModeEv(const QState *self) {
  return self->childMode();
}

//  void QState::setChildMode(ChildMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState12setChildModeENS_9ChildModeE(
    QState *self,
    QState::ChildMode mode) {
  self->setChildMode(mode);
}

//  QBindable<QState::ChildMode> QState::bindableChildMode()
extern "C" Q_DECL_EXPORT
QBindable<QState::ChildMode> *ritual_ZN6QState17bindableChildModeEv(
    QState *self) {
  return new QBindable<QState::ChildMode>(self->bindableChildMode());
}

#if !defined(QT_NO_PROPERTIES)
//  void QState::assignProperty(QObject *object, const char *name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState14assignPropertyEP7QObjectPKcRK8QVariant(
    QState *self,
    QObject *object,
    const char *name,
    const QVariant *value) {
  self->assignProperty(object, name, *value);
}
#endif  // !defined(QT_NO_PROPERTIES)

//  void QState::onEntry(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState7onEntryEP6QEvent(QState *self, QEvent *event) {
  self->onEntry(event);
}

//  void QState::onExit(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QState6onExitEP6QEvent(QState *self, QEvent *event) {
  self->onExit(event);
}

//  bool QState::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QState5eventEP6QEvent(QState *self, QEvent *e) {
  return self->event(e);
}

//  QState::QState(QStatePrivate &dd, QState *parent)
extern "C" Q_DECL_EXPORT
QState *ritual_ZN6QStateC1ER13QStatePrivatePS_(
    QStatePrivate *dd,
    QState *parent) {
  return new CuteQState(*dd, parent);
}

//  a Python function taken by a CuteQState, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QState(QState *self, const char *key, void *call) {
  return static_cast<CuteQState *>(self)->take(key, call);
}

//  the method list moc wrote for QState, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QState() {
  return &QState::staticMetaObject;
}

//  void QState::onEntry(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QState7onEntryEP6QEvent(QState *self, QEvent *event) {
  static_cast<OwnQState *>(self)->OwnQState::onEntry(event);
}

//  void QState::onExit(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QState6onExitEP6QEvent(QState *self, QEvent *event) {
  static_cast<OwnQState *>(self)->OwnQState::onExit(event);
}

//  bool QState::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN6QState5eventEP6QEvent(QState *self, QEvent *e) {
  return static_cast<OwnQState *>(self)->OwnQState::event(e);
}

//  a QBindable<QAbstractState *> a ritual of QState gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QState__QBindable_QAbstractState(
    QBindable<QAbstractState *> *self) {
  delete self;
}

//  a QBindable<QState::ChildMode> a ritual of QState gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QState__QBindable_QState_ChildMode(
    QBindable<QState::ChildMode> *self) {
  delete self;
}
