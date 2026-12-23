//  Written by hand on 2026-11-25 from QtStateMachine/qkeyeventtransition.h,
//  Qt 6.12.0, the same text on every system. Kept as it is when the
//  generator runs again. Not written: the 'bindable...' functions,
//  which give a template, a 'QBindable'.
#include <QtStateMachine/qstatemachineglobal.h>
#include <QtStateMachine/private/qstatemachineglobal_p.h>
#if QT_CONFIG(qeventtransition)
#include <QtStateMachine/qkeyeventtransition.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QKeyEventTransition may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQKeyEventTransition : QKeyEventTransition {
  using QKeyEventTransition::eventTest;
  using QKeyEventTransition::onTransition;
};

//  A QKeyEventTransition that Python can take functions over in. Every
//  QKeyEventTransition Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without
//  one.
typedef bool (*CuteQKeyEventTransitionCall0)(const void *, QEvent *, int *);
typedef void (*CuteQKeyEventTransitionCall1)(const void *, QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQKeyEventTransitionCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQKeyEventTransitionCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeyEventTransitionCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeyEventTransitionCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeyEventTransitionCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeyEventTransitionCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeyEventTransitionCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQKeyEventTransition : public QKeyEventTransition {
public:
  using QKeyEventTransition::QKeyEventTransition;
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

  //  bool QKeyEventTransition::eventTest(QEvent *event)
  bool eventTest(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQKeyEventTransitionCall0 call = reinterpret_cast<CuteQKeyEventTransitionCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QKeyEventTransition::eventTest(event);
  }

  //  void QKeyEventTransition::onTransition(QEvent *event)
  void onTransition(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQKeyEventTransitionCall1 call = reinterpret_cast<CuteQKeyEventTransitionCall1>(taken[1]);
      call(this, event, &handled);
      if (handled) return;
    }
    QKeyEventTransition::onTransition(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QEventTransition::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int handled = 0;
      CuteQKeyEventTransitionCall2 call = reinterpret_cast<CuteQKeyEventTransitionCall2>(taken[2]);
      bool given = call(this, e, &handled);
      if (handled) return given;
    }
    return QEventTransition::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQKeyEventTransitionCall3 call = reinterpret_cast<CuteQKeyEventTransitionCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQKeyEventTransitionCall4 call = reinterpret_cast<CuteQKeyEventTransitionCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQKeyEventTransitionCall5 call = reinterpret_cast<CuteQKeyEventTransitionCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQKeyEventTransitionCall6 call = reinterpret_cast<CuteQKeyEventTransitionCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQKeyEventTransitionCall7 call = reinterpret_cast<CuteQKeyEventTransitionCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQKeyEventTransitionCall8 call = reinterpret_cast<CuteQKeyEventTransitionCall8>(taken[8]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QKeyEventTransition::metaObject();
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
    return QKeyEventTransition::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QKeyEventTransition::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QKeyEventTransition10metaObjectEv(
    const QKeyEventTransition *self) {
  return self->metaObject();
}

//  QString QKeyEventTransition::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QKeyEventTransition2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QKeyEventTransition::tr(s, c, n));
}

//  QKeyEventTransition::QKeyEventTransition(QState *sourceState)
extern "C" Q_DECL_EXPORT
QKeyEventTransition *ritual_ZN19QKeyEventTransitionC1EP6QState(
    QState *sourceState) {
  return new CuteQKeyEventTransition(sourceState);
}

//  QKeyEventTransition::QKeyEventTransition(QObject *object, QEvent::Type
//      type, int key, QState *sourceState)
extern "C" Q_DECL_EXPORT
QKeyEventTransition *ritual_ZN19QKeyEventTransitionC1EP7QObjectN6QEvent4TypeEiP6QState(
    QObject *object,
    QEvent::Type type,
    int key,
    QState *sourceState) {
  return new CuteQKeyEventTransition(object, type, key, sourceState);
}

//  QKeyEventTransition::~QKeyEventTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QKeyEventTransitionD1Ev(QKeyEventTransition *self) {
  delete self;
}

//  int QKeyEventTransition::key() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QKeyEventTransition3keyEv(const QKeyEventTransition *self) {
  return self->key();
}

//  void QKeyEventTransition::setKey(int key)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QKeyEventTransition6setKeyEi(
    QKeyEventTransition *self,
    int key) {
  self->setKey(key);
}

//  Qt::KeyboardModifiers QKeyEventTransition::modifierMask() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QKeyEventTransition12modifierMaskEv(
    const QKeyEventTransition *self) {
  return static_cast<int>(self->modifierMask().toInt());
}

//  void QKeyEventTransition::setModifierMask(Qt::KeyboardModifiers
//      modifiers)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QKeyEventTransition15setModifierMaskE6QFlagsIN2Qt16KeyboardModifierEE(
    QKeyEventTransition *self,
    int modifiers) {
  self->setModifierMask(
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  bool QKeyEventTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QKeyEventTransition9eventTestEP6QEvent(
    QKeyEventTransition *self,
    QEvent *event) {
  return self->eventTest(event);
}

//  void QKeyEventTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QKeyEventTransition12onTransitionEP6QEvent(
    QKeyEventTransition *self,
    QEvent *event) {
  self->onTransition(event);
}

//  a Python function taken by a CuteQKeyEventTransition, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QKeyEventTransition(
    QKeyEventTransition *self,
    const char *key,
    void *call) {
  return static_cast<CuteQKeyEventTransition *>(self)->take(key, call);
}

//  the method list moc wrote for QKeyEventTransition, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QKeyEventTransition() {
  return &QKeyEventTransition::staticMetaObject;
}

//  bool QKeyEventTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QKeyEventTransition9eventTestEP6QEvent(
    QKeyEventTransition *self,
    QEvent *event) {
  return static_cast<OwnQKeyEventTransition *>(self)->OwnQKeyEventTransition::eventTest(
      event);
}

//  void QKeyEventTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QKeyEventTransition12onTransitionEP6QEvent(
    QKeyEventTransition *self,
    QEvent *event) {
  static_cast<OwnQKeyEventTransition *>(self)->OwnQKeyEventTransition::onTransition(
      event);
}

#endif  // QT_CONFIG(qeventtransition)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qeventtransition)

//  void *QKeyEventTransition::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QKeyEventTransition11qt_metacastEPKc(
    QKeyEventTransition *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QKeyEventTransition::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QKeyEventTransition11qt_metacallEN11QMetaObject4CallEiPPv(
    QKeyEventTransition *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QBindable<int> QKeyEventTransition::bindableKey()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN19QKeyEventTransition11bindableKeyEv(
    QKeyEventTransition *self) {
  return new QBindable<int>(self->bindableKey());
}

//  QBindable<Qt::KeyboardModifiers>
//      QKeyEventTransition::bindableModifierMask()
extern "C" Q_DECL_EXPORT
QBindable<Qt::KeyboardModifiers> *ritual_ZN19QKeyEventTransition20bindableModifierMaskEv(
    QKeyEventTransition *self) {
  return new QBindable<Qt::KeyboardModifiers>(self->bindableModifierMask());
}



//  a QBindable<int> a ritual of QKeyEventTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QKeyEventTransition__QBindable_int(QBindable<int> *self) {
  delete self;
}

//  a QBindable<Qt::KeyboardModifiers> a ritual of QKeyEventTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QKeyEventTransition__QBindable_Qt_KeyboardModifiers(
    QBindable<Qt::KeyboardModifiers> *self) {
  delete self;
}

#endif  // QT_CONFIG(qeventtransition)
