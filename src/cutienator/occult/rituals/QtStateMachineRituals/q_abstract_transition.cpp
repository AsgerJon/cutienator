//  Written by dev_tooling.RitualGenerator from the records of
//  QtStateMachine/qabstracttransition.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qglobal.h>
#include <QtStateMachine/qabstracttransition.h>
#include <QtCore/qstring.h>
#include <QtStateMachine/qabstractstate.h>
#if QT_CONFIG(animation)
#include <QtCore/qabstractanimation.h>
#endif
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtStateMachine/QAbstractTransition>

//  Only a class built on QAbstractTransition may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractTransition : QAbstractTransition {
  using QAbstractTransition::event;
};

//  A QAbstractTransition that Python can take functions over in. Every QAbstractTransition
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQAbstractTransitionCall0)(const void *, QEvent *, int *);
typedef void (*CuteQAbstractTransitionCall1)(const void *, QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractTransitionCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractTransitionCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractTransitionCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractTransitionCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractTransitionCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractTransitionCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractTransitionCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractTransition : public QAbstractTransition {
public:
  using QAbstractTransition::QAbstractTransition;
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

  //  bool QAbstractTransition::eventTest(QEvent *event)
  bool eventTest(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractTransitionCall0 call = reinterpret_cast<CuteQAbstractTransitionCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void QAbstractTransition::onTransition(QEvent *event)
  void onTransition(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractTransitionCall1 call = reinterpret_cast<CuteQAbstractTransitionCall1>(taken[1]);
      call(this, event, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QAbstractTransition::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractTransitionCall2 call = reinterpret_cast<CuteQAbstractTransitionCall2>(taken[2]);
      bool given = call(this, e, &handled);
      if (handled) return given;
    }
    return QAbstractTransition::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractTransitionCall3 call = reinterpret_cast<CuteQAbstractTransitionCall3>(taken[3]);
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
      CuteQAbstractTransitionCall4 call = reinterpret_cast<CuteQAbstractTransitionCall4>(taken[4]);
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
      CuteQAbstractTransitionCall5 call = reinterpret_cast<CuteQAbstractTransitionCall5>(taken[5]);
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
      CuteQAbstractTransitionCall6 call = reinterpret_cast<CuteQAbstractTransitionCall6>(taken[6]);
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
      CuteQAbstractTransitionCall7 call = reinterpret_cast<CuteQAbstractTransitionCall7>(taken[7]);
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
      CuteQAbstractTransitionCall8 call = reinterpret_cast<CuteQAbstractTransitionCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractTransition::metaObject();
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
    return QAbstractTransition::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractTransition::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QAbstractTransition10metaObjectEv(
    const QAbstractTransition *self) {
  return self->metaObject();
}

//  void *QAbstractTransition::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QAbstractTransition11qt_metacastEPKc(
    QAbstractTransition *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractTransition::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QAbstractTransition11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractTransition *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractTransition::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QAbstractTransition2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractTransition::tr(s, c, n));
}

//  QAbstractTransition::QAbstractTransition(QState *sourceState)
extern "C" Q_DECL_EXPORT
QAbstractTransition *ritual_ZN19QAbstractTransitionC1EP6QState(
    QState *sourceState) {
  return new CuteQAbstractTransition(sourceState);
}

//  QAbstractTransition::~QAbstractTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransitionD1Ev(QAbstractTransition *self) {
  delete self;
}

//  QState *QAbstractTransition::sourceState() const
extern "C" Q_DECL_EXPORT
QState *ritual_ZNK19QAbstractTransition11sourceStateEv(
    const QAbstractTransition *self) {
  return self->sourceState();
}

//  QAbstractState *QAbstractTransition::targetState() const
extern "C" Q_DECL_EXPORT
QAbstractState *ritual_ZNK19QAbstractTransition11targetStateEv(
    const QAbstractTransition *self) {
  return self->targetState();
}

//  void QAbstractTransition::setTargetState(QAbstractState *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition14setTargetStateEP14QAbstractState(
    QAbstractTransition *self,
    QAbstractState *target) {
  self->setTargetState(target);
}

//  QList<QAbstractState *> QAbstractTransition::targetStates() const
extern "C" Q_DECL_EXPORT
QList<QAbstractState *> *ritual_ZNK19QAbstractTransition12targetStatesEv(
    const QAbstractTransition *self) {
  return new QList<QAbstractState *>(self->targetStates());
}

//  void QAbstractTransition::setTargetStates(const QList<QAbstractState *>
//      &targets)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition15setTargetStatesERK5QListIP14QAbstractStateE(
    QAbstractTransition *self,
    const QList<QAbstractState *> *targets) {
  self->setTargetStates(*targets);
}

//  TransitionType QAbstractTransition::transitionType() const
extern "C" Q_DECL_EXPORT
QAbstractTransition::TransitionType ritual_ZNK19QAbstractTransition14transitionTypeEv(
    const QAbstractTransition *self) {
  return self->transitionType();
}

//  void QAbstractTransition::setTransitionType(TransitionType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition17setTransitionTypeENS_14TransitionTypeE(
    QAbstractTransition *self,
    QAbstractTransition::TransitionType type) {
  self->setTransitionType(type);
}

//  QBindable<QAbstractTransition::TransitionType>
//      QAbstractTransition::bindableTransitionType()
extern "C" Q_DECL_EXPORT
QBindable<QAbstractTransition::TransitionType> *ritual_ZN19QAbstractTransition22bindableTransitionTypeEv(
    QAbstractTransition *self) {
  return new QBindable<QAbstractTransition::TransitionType>(
      self->bindableTransitionType());
}

//  QStateMachine *QAbstractTransition::machine() const
extern "C" Q_DECL_EXPORT
QStateMachine *ritual_ZNK19QAbstractTransition7machineEv(
    const QAbstractTransition *self) {
  return self->machine();
}

#if QT_CONFIG(animation)
//  void QAbstractTransition::addAnimation(QAbstractAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition12addAnimationEP18QAbstractAnimation(
    QAbstractTransition *self,
    QAbstractAnimation *animation) {
  self->addAnimation(animation);
}
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
//  void QAbstractTransition::removeAnimation(QAbstractAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition15removeAnimationEP18QAbstractAnimation(
    QAbstractTransition *self,
    QAbstractAnimation *animation) {
  self->removeAnimation(animation);
}
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
//  QList<QAbstractAnimation *> QAbstractTransition::animations() const
extern "C" Q_DECL_EXPORT
QList<QAbstractAnimation *> *ritual_ZNK19QAbstractTransition10animationsEv(
    const QAbstractTransition *self) {
  return new QList<QAbstractAnimation *>(self->animations());
}
#endif  // QT_CONFIG(animation)

//  void QAbstractTransition::triggered(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition9triggeredENS_14QPrivateSignalE(
    QAbstractTransition *self) {
  self->triggered(QAbstractTransition::QPrivateSignal());
}

//  void QAbstractTransition::targetStateChanged(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition18targetStateChangedENS_14QPrivateSignalE(
    QAbstractTransition *self) {
  self->targetStateChanged(QAbstractTransition::QPrivateSignal());
}

//  void QAbstractTransition::targetStatesChanged(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition19targetStatesChangedENS_14QPrivateSignalE(
    QAbstractTransition *self) {
  self->targetStatesChanged(QAbstractTransition::QPrivateSignal());
}

//  bool QAbstractTransition::eventTest(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractTransition9eventTestEP6QEvent(
    QAbstractTransition *self,
    QEvent *event) {
  return self->eventTest(event);
}

//  void QAbstractTransition::onTransition(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractTransition12onTransitionEP6QEvent(
    QAbstractTransition *self,
    QEvent *event) {
  self->onTransition(event);
}

//  bool QAbstractTransition::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractTransition5eventEP6QEvent(
    QAbstractTransition *self,
    QEvent *e) {
  return self->event(e);
}

//  QAbstractTransition::QAbstractTransition(QAbstractTransitionPrivate &dd,
//      QState *parent)
extern "C" Q_DECL_EXPORT
QAbstractTransition *ritual_ZN19QAbstractTransitionC1ER26QAbstractTransitionPrivateP6QState(
    QAbstractTransitionPrivate *dd,
    QState *parent) {
  return new CuteQAbstractTransition(*dd, parent);
}

//  QAbstractTransitionPrivate *QAbstractTransition::d_func()
extern "C" Q_DECL_EXPORT
QAbstractTransitionPrivate *ritual_ZN19QAbstractTransition6d_funcEv(
    QAbstractTransition *self) {
  return self->d_func();
}

//  const QAbstractTransitionPrivate *QAbstractTransition::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractTransitionPrivate *ritual_ZNK19QAbstractTransition6d_funcEv(
    const QAbstractTransition *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAbstractTransition, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractTransition(
    QAbstractTransition *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractTransition *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractTransition, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractTransition() {
  return &QAbstractTransition::staticMetaObject;
}

//  bool QAbstractTransition::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractTransition5eventEP6QEvent(
    QAbstractTransition *self,
    QEvent *e) {
  return static_cast<OwnQAbstractTransition *>(self)->OwnQAbstractTransition::event(
      e);
}

//  QList<QAbstractTransition *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractTransition *> *ritual_list_make_QAbstractTransition_ptr() {
  return new QList<QAbstractTransition *>();
}

//  void QList<QAbstractTransition *>::append(const QAbstractTransition *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractTransition_ptr(
    QList<QAbstractTransition *> *self,
    QAbstractTransition *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractTransition *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractTransition_ptr(
    const QList<QAbstractTransition *> *self) {
  return self->size();
}

//  const QAbstractTransition * &QList<QAbstractTransition *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QAbstractTransition *ritual_list_at_QAbstractTransition_ptr(
    const QList<QAbstractTransition *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractTransition *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractTransition_ptr(
    QList<QAbstractTransition *> *self) {
  delete self;
}

//  a QBindable<QAbstractTransition::TransitionType> a ritual of
//      QAbstractTransition gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractTransition__QBindable_QAbstractTransition_TransitionType(
    QBindable<QAbstractTransition::TransitionType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QAbstractTransition *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractTransition_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractTransition *>>());
}

//  the QMetaSequence of QList<QAbstractTransition *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractTransition_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractTransition *>>());
}
