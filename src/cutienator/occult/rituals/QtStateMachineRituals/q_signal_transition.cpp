//  Written by dev_tooling.RitualGenerator from the records of
//  QtStateMachine/qsignaltransition.h, Qt 6.12.0. Changes made here are
//  lost, save 'cuteFollowSender', which 'setSenderObject' and the
//  constructor taking a sender call, written by hand on 2026-12-23, and the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtStateMachine/qsignaltransition.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  By hand on 2026-12-23 (the ledger's P251): a machine asks the sender of
//  each of its transitions for its thread as it starts, also where it is gone.
void cuteFollowSender(QSignalTransition *self, const QObject *sender) {
  if (self && sender)
    QObject::connect(
        sender, &QObject::destroyed, self,
        [self, sender] {
          if (self->senderObject() == sender)
            self->setSenderObject(nullptr);
        },
        Qt::DirectConnection);
}
#include <QtCore/QBindable>
#include <QtCore/QObject>
#include <QtCore/QByteArray>

//  Only a class built on QSignalTransition may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSignalTransition : QSignalTransition {
  using QSignalTransition::eventTest;
  using QSignalTransition::onTransition;
  using QSignalTransition::event;
};

//  A QSignalTransition that Python can take functions over in. Every QSignalTransition
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSignalTransitionCall0)(const void *, QEvent *, int *);
typedef void (*CuteQSignalTransitionCall1)(const void *, QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSignalTransitionCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSignalTransitionCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSignalTransitionCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSignalTransitionCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSignalTransitionCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSignalTransitionCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSignalTransitionCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSignalTransition : public QSignalTransition {
public:
  using QSignalTransition::QSignalTransition;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QAbstractTransition9eventTestEP6QEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QAbstractTransition12onTransitionEP6QEvent")) {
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

  //  bool QSignalTransition::eventTest(QEvent *event)
  bool eventTest(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSignalTransitionCall0 cuteCall = reinterpret_cast<CuteQSignalTransitionCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSignalTransition::eventTest(event);
  }

  //  void QSignalTransition::onTransition(QEvent *event)
  void onTransition(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSignalTransitionCall1 cuteCall = reinterpret_cast<CuteQSignalTransitionCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QSignalTransition::onTransition(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QSignalTransition::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSignalTransitionCall2 cuteCall = reinterpret_cast<CuteQSignalTransitionCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSignalTransition::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSignalTransitionCall3 cuteCall = reinterpret_cast<CuteQSignalTransitionCall3>(taken[3]);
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
      CuteQSignalTransitionCall4 cuteCall = reinterpret_cast<CuteQSignalTransitionCall4>(taken[4]);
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
      CuteQSignalTransitionCall5 cuteCall = reinterpret_cast<CuteQSignalTransitionCall5>(taken[5]);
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
      CuteQSignalTransitionCall6 cuteCall = reinterpret_cast<CuteQSignalTransitionCall6>(taken[6]);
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
      CuteQSignalTransitionCall7 cuteCall = reinterpret_cast<CuteQSignalTransitionCall7>(taken[7]);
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
      CuteQSignalTransitionCall8 cuteCall = reinterpret_cast<CuteQSignalTransitionCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QSignalTransition::metaObject();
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
    return QSignalTransition::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSignalTransition::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QSignalTransition10metaObjectEv(
    const QSignalTransition *self) {
  return self->metaObject();
}

//  void *QSignalTransition::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QSignalTransition11qt_metacastEPKc(
    QSignalTransition *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSignalTransition::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QSignalTransition11qt_metacallEN11QMetaObject4CallEiPPv(
    QSignalTransition *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSignalTransition::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QSignalTransition2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSignalTransition::tr(s, c, n));
}

//  QSignalTransition::QSignalTransition(QState *sourceState)
extern "C" Q_DECL_EXPORT
QSignalTransition *ritual_ZN17QSignalTransitionC1EP6QState(
    QState *sourceState) {
  return new CuteQSignalTransition(sourceState);
}

//  QSignalTransition::QSignalTransition(const QObject *sender, const char
//      *signal, QState *sourceState)
extern "C" Q_DECL_EXPORT
QSignalTransition *ritual_ZN17QSignalTransitionC1EPK7QObjectPKcP6QState(
    const QObject *sender,
    const char *signal,
    QState *sourceState) {
  auto *const made = new CuteQSignalTransition(sender, signal, sourceState);
  cuteFollowSender(made, sender);
  return made;
}

//  QSignalTransition::~QSignalTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSignalTransitionD1Ev(QSignalTransition *self) {
  delete self;
}

//  const QObject *QSignalTransition::senderObject() const
extern "C" Q_DECL_EXPORT
const QObject *ritual_ZNK17QSignalTransition12senderObjectEv(
    const QSignalTransition *self) {
  return self->senderObject();
}

//  void QSignalTransition::setSenderObject(const QObject *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSignalTransition15setSenderObjectEPK7QObject(
    QSignalTransition *self,
    const QObject *sender) {
  self->setSenderObject(sender);
  cuteFollowSender(self, sender);
}

//  QBindable<const QObject *> QSignalTransition::bindableSenderObject()
extern "C" Q_DECL_EXPORT
QBindable<const QObject *> *ritual_ZN17QSignalTransition20bindableSenderObjectEv(
    QSignalTransition *self) {
  return new QBindable<const QObject *>(self->bindableSenderObject());
}

//  QByteArray QSignalTransition::signal() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QSignalTransition6signalEv(
    const QSignalTransition *self) {
  return new QByteArray(self->signal());
}

//  void QSignalTransition::setSignal(const QByteArray &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSignalTransition9setSignalERK10QByteArray(
    QSignalTransition *self,
    const QByteArray *signal) {
  self->setSignal(*signal);
}

//  QBindable<QByteArray> QSignalTransition::bindableSignal()
extern "C" Q_DECL_EXPORT
QBindable<QByteArray> *ritual_ZN17QSignalTransition14bindableSignalEv(
    QSignalTransition *self) {
  return new QBindable<QByteArray>(self->bindableSignal());
}

//  bool QSignalTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QSignalTransition9eventTestEP6QEvent(
    QSignalTransition *self,
    QEvent *event) {
  return self->eventTest(event);
}

//  void QSignalTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSignalTransition12onTransitionEP6QEvent(
    QSignalTransition *self,
    QEvent *event) {
  self->onTransition(event);
}

//  bool QSignalTransition::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QSignalTransition5eventEP6QEvent(
    QSignalTransition *self,
    QEvent *e) {
  return self->event(e);
}

//  a Python function taken by a CuteQSignalTransition, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSignalTransition(
    QSignalTransition *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSignalTransition *>(self)->take(key, call);
}

//  the method list moc wrote for QSignalTransition, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSignalTransition() {
  return &QSignalTransition::staticMetaObject;
}

//  bool QSignalTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QSignalTransition9eventTestEP6QEvent(
    QSignalTransition *self,
    QEvent *event) {
  return static_cast<OwnQSignalTransition *>(self)->OwnQSignalTransition::eventTest(
      event);
}

//  void QSignalTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QSignalTransition12onTransitionEP6QEvent(
    QSignalTransition *self,
    QEvent *event) {
  static_cast<OwnQSignalTransition *>(self)->OwnQSignalTransition::onTransition(
      event);
}

//  bool QSignalTransition::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QSignalTransition5eventEP6QEvent(
    QSignalTransition *self,
    QEvent *e) {
  return static_cast<OwnQSignalTransition *>(self)->OwnQSignalTransition::event(
      e);
}

//  a QBindable<const QObject *> a ritual of QSignalTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSignalTransition__QBindable_const_QObject(
    QBindable<const QObject *> *self) {
  delete self;
}

//  a QBindable<QByteArray> a ritual of QSignalTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSignalTransition__QBindable_QByteArray(
    QBindable<QByteArray> *self) {
  delete self;
}
