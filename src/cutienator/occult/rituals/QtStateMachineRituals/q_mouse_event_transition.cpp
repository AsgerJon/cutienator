//  Written by hand on 2026-11-25 from QtStateMachine/qmouseeventtransition.h,
//  Qt 6.12.0, the same text on every system. Kept as it is when the
//  generator runs again. Not written: the 'bindable...' functions,
//  which give a template, a 'QBindable'.
#include <QtStateMachine/qstatemachineglobal.h>
#include <QtStateMachine/private/qstatemachineglobal_p.h>
#if QT_CONFIG(qeventtransition)
#include <QtStateMachine/qmouseeventtransition.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <cstring>

//  Only a class built on QMouseEventTransition may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQMouseEventTransition : QMouseEventTransition {
  using QMouseEventTransition::eventTest;
  using QMouseEventTransition::onTransition;
};

//  A QMouseEventTransition that Python can take functions over in. Every
//  QMouseEventTransition Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without
//  one.
typedef bool (*CuteQMouseEventTransitionCall0)(const void *, QEvent *, int *);
typedef void (*CuteQMouseEventTransitionCall1)(const void *, QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMouseEventTransitionCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMouseEventTransitionCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMouseEventTransitionCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMouseEventTransitionCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMouseEventTransitionCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMouseEventTransitionCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMouseEventTransitionCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMouseEventTransition : public QMouseEventTransition {
public:
  using QMouseEventTransition::QMouseEventTransition;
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

  //  bool QMouseEventTransition::eventTest(QEvent *event)
  bool eventTest(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQMouseEventTransitionCall0 call = reinterpret_cast<CuteQMouseEventTransitionCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QMouseEventTransition::eventTest(event);
  }

  //  void QMouseEventTransition::onTransition(QEvent *event)
  void onTransition(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQMouseEventTransitionCall1 call = reinterpret_cast<CuteQMouseEventTransitionCall1>(taken[1]);
      call(this, event, &handled);
      if (handled) return;
    }
    QMouseEventTransition::onTransition(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QEventTransition::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int handled = 0;
      CuteQMouseEventTransitionCall2 call = reinterpret_cast<CuteQMouseEventTransitionCall2>(taken[2]);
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
      CuteQMouseEventTransitionCall3 call = reinterpret_cast<CuteQMouseEventTransitionCall3>(taken[3]);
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
      CuteQMouseEventTransitionCall4 call = reinterpret_cast<CuteQMouseEventTransitionCall4>(taken[4]);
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
      CuteQMouseEventTransitionCall5 call = reinterpret_cast<CuteQMouseEventTransitionCall5>(taken[5]);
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
      CuteQMouseEventTransitionCall6 call = reinterpret_cast<CuteQMouseEventTransitionCall6>(taken[6]);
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
      CuteQMouseEventTransitionCall7 call = reinterpret_cast<CuteQMouseEventTransitionCall7>(taken[7]);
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
      CuteQMouseEventTransitionCall8 call = reinterpret_cast<CuteQMouseEventTransitionCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QMouseEventTransition::metaObject();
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
    return QMouseEventTransition::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMouseEventTransition::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QMouseEventTransition10metaObjectEv(
    const QMouseEventTransition *self) {
  return self->metaObject();
}

//  QString QMouseEventTransition::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QMouseEventTransition2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMouseEventTransition::tr(s, c, n));
}

//  QMouseEventTransition::QMouseEventTransition(QState *sourceState)
extern "C" Q_DECL_EXPORT
QMouseEventTransition *ritual_ZN21QMouseEventTransitionC1EP6QState(
    QState *sourceState) {
  return new CuteQMouseEventTransition(sourceState);
}

//  QMouseEventTransition::QMouseEventTransition(QObject *object,
//      QEvent::Type type, Qt::MouseButton button, QState *sourceState)
extern "C" Q_DECL_EXPORT
QMouseEventTransition *ritual_ZN21QMouseEventTransitionC1EP7QObjectN6QEvent4TypeEN2Qt11MouseButtonEP6QState(
    QObject *object,
    QEvent::Type type,
    Qt::MouseButton button,
    QState *sourceState) {
  return new CuteQMouseEventTransition(object, type, button, sourceState);
}

//  QMouseEventTransition::~QMouseEventTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMouseEventTransitionD1Ev(QMouseEventTransition *self) {
  delete self;
}

//  Qt::MouseButton QMouseEventTransition::button() const
extern "C" Q_DECL_EXPORT
Qt::MouseButton ritual_ZNK21QMouseEventTransition6buttonEv(
    const QMouseEventTransition *self) {
  return self->button();
}

//  void QMouseEventTransition::setButton(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMouseEventTransition9setButtonEN2Qt11MouseButtonE(
    QMouseEventTransition *self,
    Qt::MouseButton button) {
  self->setButton(button);
}

//  Qt::KeyboardModifiers QMouseEventTransition::modifierMask() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QMouseEventTransition12modifierMaskEv(
    const QMouseEventTransition *self) {
  return static_cast<int>(self->modifierMask().toInt());
}

//  void QMouseEventTransition::setModifierMask(Qt::KeyboardModifiers
//      modifiers)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMouseEventTransition15setModifierMaskE6QFlagsIN2Qt16KeyboardModifierEE(
    QMouseEventTransition *self,
    int modifiers) {
  self->setModifierMask(
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  QPainterPath QMouseEventTransition::hitTestPath() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK21QMouseEventTransition11hitTestPathEv(
    const QMouseEventTransition *self) {
  return new QPainterPath(self->hitTestPath());
}

//  void QMouseEventTransition::setHitTestPath(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMouseEventTransition14setHitTestPathERK12QPainterPath(
    QMouseEventTransition *self,
    const QPainterPath *path) {
  self->setHitTestPath(*path);
}

//  bool QMouseEventTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QMouseEventTransition9eventTestEP6QEvent(
    QMouseEventTransition *self,
    QEvent *event) {
  return self->eventTest(event);
}

//  void QMouseEventTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMouseEventTransition12onTransitionEP6QEvent(
    QMouseEventTransition *self,
    QEvent *event) {
  self->onTransition(event);
}

//  a Python function taken by a CuteQMouseEventTransition, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMouseEventTransition(
    QMouseEventTransition *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMouseEventTransition *>(self)->take(key, call);
}

//  the method list moc wrote for QMouseEventTransition, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMouseEventTransition() {
  return &QMouseEventTransition::staticMetaObject;
}

//  bool QMouseEventTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QMouseEventTransition9eventTestEP6QEvent(
    QMouseEventTransition *self,
    QEvent *event) {
  return static_cast<OwnQMouseEventTransition *>(self)->OwnQMouseEventTransition::eventTest(
      event);
}

//  void QMouseEventTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QMouseEventTransition12onTransitionEP6QEvent(
    QMouseEventTransition *self,
    QEvent *event) {
  static_cast<OwnQMouseEventTransition *>(self)->OwnQMouseEventTransition::onTransition(
      event);
}

#endif  // QT_CONFIG(qeventtransition)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qeventtransition)

//  void *QMouseEventTransition::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QMouseEventTransition11qt_metacastEPKc(
    QMouseEventTransition *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMouseEventTransition::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QMouseEventTransition11qt_metacallEN11QMetaObject4CallEiPPv(
    QMouseEventTransition *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QBindable<Qt::MouseButton> QMouseEventTransition::bindableButton()
extern "C" Q_DECL_EXPORT
QBindable<Qt::MouseButton> *ritual_ZN21QMouseEventTransition14bindableButtonEv(
    QMouseEventTransition *self) {
  return new QBindable<Qt::MouseButton>(self->bindableButton());
}

//  QBindable<Qt::KeyboardModifiers>
//      QMouseEventTransition::bindableModifierMask()
extern "C" Q_DECL_EXPORT
QBindable<Qt::KeyboardModifiers> *ritual_ZN21QMouseEventTransition20bindableModifierMaskEv(
    QMouseEventTransition *self) {
  return new QBindable<Qt::KeyboardModifiers>(self->bindableModifierMask());
}



//  a QBindable<Qt::MouseButton> a ritual of QMouseEventTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMouseEventTransition__QBindable_Qt_MouseButton(
    QBindable<Qt::MouseButton> *self) {
  delete self;
}

//  a QBindable<Qt::KeyboardModifiers> a ritual of QMouseEventTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMouseEventTransition__QBindable_Qt_KeyboardModifiers(
    QBindable<Qt::KeyboardModifiers> *self) {
  delete self;
}

#endif  // QT_CONFIG(qeventtransition)
