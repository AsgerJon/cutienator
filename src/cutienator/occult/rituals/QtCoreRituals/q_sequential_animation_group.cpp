//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsequentialanimationgroup.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qsequentialanimationgroup.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/QAbstractAnimation>

//  Only a class built on QSequentialAnimationGroup may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSequentialAnimationGroup : QSequentialAnimationGroup {
  using QSequentialAnimationGroup::event;
  using QSequentialAnimationGroup::updateCurrentTime;
  using QSequentialAnimationGroup::updateState;
  using QSequentialAnimationGroup::updateDirection;
};

//  A QSequentialAnimationGroup that Python can take functions over in. Every QSequentialAnimationGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef int (*CuteQSequentialAnimationGroupCall0)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CuteQSequentialAnimationGroupCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQSequentialAnimationGroupCall2)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQSequentialAnimationGroupCall3)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQSequentialAnimationGroupCall4)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSequentialAnimationGroupCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSequentialAnimationGroupCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSequentialAnimationGroupCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSequentialAnimationGroupCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSequentialAnimationGroupCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSequentialAnimationGroupCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSequentialAnimationGroup : public QSequentialAnimationGroup {
public:
  using QSequentialAnimationGroup::QSequentialAnimationGroup;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK18QAbstractAnimation8durationEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation17updateCurrentTimeEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation11updateStateENS_5StateES0_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(animation)
  //  int QSequentialAnimationGroup::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall0 call = reinterpret_cast<CuteQSequentialAnimationGroupCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QSequentialAnimationGroup::duration();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  bool QSequentialAnimationGroup::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall1 call = reinterpret_cast<CuteQSequentialAnimationGroupCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QSequentialAnimationGroup::event(event);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QSequentialAnimationGroup::updateCurrentTime(int a0)
  void updateCurrentTime(int a0) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall2 call = reinterpret_cast<CuteQSequentialAnimationGroupCall2>(taken[2]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QSequentialAnimationGroup::updateCurrentTime(a0);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QSequentialAnimationGroup::updateState(QAbstractAnimation::State
  //      newState, QAbstractAnimation::State oldState)
  void updateState(
      QAbstractAnimation::State newState,
      QAbstractAnimation::State oldState) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall3 call = reinterpret_cast<CuteQSequentialAnimationGroupCall3>(taken[3]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QSequentialAnimationGroup::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QSequentialAnimationGroup::updateDirection(QAbstractAnimation::D
  //      irection direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall4 call = reinterpret_cast<CuteQSequentialAnimationGroupCall4>(taken[4]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QSequentialAnimationGroup::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall5 call = reinterpret_cast<CuteQSequentialAnimationGroupCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall6 call = reinterpret_cast<CuteQSequentialAnimationGroupCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall7 call = reinterpret_cast<CuteQSequentialAnimationGroupCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall8 call = reinterpret_cast<CuteQSequentialAnimationGroupCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall9 call = reinterpret_cast<CuteQSequentialAnimationGroupCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQSequentialAnimationGroupCall10 call = reinterpret_cast<CuteQSequentialAnimationGroupCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QSequentialAnimationGroup::metaObject();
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
    return QSequentialAnimationGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSequentialAnimationGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QSequentialAnimationGroup10metaObjectEv(
    const QSequentialAnimationGroup *self) {
  return self->metaObject();
}

//  void *QSequentialAnimationGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QSequentialAnimationGroup11qt_metacastEPKc(
    QSequentialAnimationGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSequentialAnimationGroup::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QSequentialAnimationGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QSequentialAnimationGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSequentialAnimationGroup::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QSequentialAnimationGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSequentialAnimationGroup::tr(s, c, n));
}

//  QSequentialAnimationGroup::QSequentialAnimationGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
QSequentialAnimationGroup *ritual_ZN25QSequentialAnimationGroupC1EP7QObject(
    QObject *parent) {
  return new CuteQSequentialAnimationGroup(parent);
}

//  QSequentialAnimationGroup::~QSequentialAnimationGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSequentialAnimationGroupD1Ev(
    QSequentialAnimationGroup *self) {
  delete self;
}

//  QPauseAnimation *QSequentialAnimationGroup::addPause(int msecs)
extern "C" Q_DECL_EXPORT
QPauseAnimation *ritual_ZN25QSequentialAnimationGroup8addPauseEi(
    QSequentialAnimationGroup *self,
    int msecs) {
  return self->addPause(msecs);
}

//  QPauseAnimation *QSequentialAnimationGroup::insertPause(int index, int
//      msecs)
extern "C" Q_DECL_EXPORT
QPauseAnimation *ritual_ZN25QSequentialAnimationGroup11insertPauseEii(
    QSequentialAnimationGroup *self,
    int index,
    int msecs) {
  return self->insertPause(index, msecs);
}

//  QAbstractAnimation *QSequentialAnimationGroup::currentAnimation() const
extern "C" Q_DECL_EXPORT
QAbstractAnimation *ritual_ZNK25QSequentialAnimationGroup16currentAnimationEv(
    const QSequentialAnimationGroup *self) {
  return self->currentAnimation();
}

//  QBindable<QAbstractAnimation *>
//      QSequentialAnimationGroup::bindableCurrentAnimation() const
extern "C" Q_DECL_EXPORT
QBindable<QAbstractAnimation *> *ritual_ZNK25QSequentialAnimationGroup24bindableCurrentAnimationEv(
    const QSequentialAnimationGroup *self) {
  return new QBindable<QAbstractAnimation *>(
      self->bindableCurrentAnimation());
}

//  int QSequentialAnimationGroup::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QSequentialAnimationGroup8durationEv(
    const QSequentialAnimationGroup *self) {
  return self->duration();
}

//  void
//      QSequentialAnimationGroup::currentAnimationChanged(QAbstractAnimation
//      *current)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSequentialAnimationGroup23currentAnimationChangedEP18QAbstractAnimation(
    QSequentialAnimationGroup *self,
    QAbstractAnimation *current) {
  self->currentAnimationChanged(current);
}

//  QSequentialAnimationGroup::QSequentialAnimationGroup(QSequentialAnimation
//      GroupPrivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QSequentialAnimationGroup *ritual_ZN25QSequentialAnimationGroupC1ER32QSequentialAnimationGroupPrivateP7QObject(
    QSequentialAnimationGroupPrivate *dd,
    QObject *parent) {
  return new CuteQSequentialAnimationGroup(*dd, parent);
}

//  bool QSequentialAnimationGroup::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QSequentialAnimationGroup5eventEP6QEvent(
    QSequentialAnimationGroup *self,
    QEvent *event) {
  return self->event(event);
}

//  void QSequentialAnimationGroup::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSequentialAnimationGroup17updateCurrentTimeEi(
    QSequentialAnimationGroup *self,
    int a0) {
  self->updateCurrentTime(a0);
}

//  void QSequentialAnimationGroup::updateState(QAbstractAnimation::State
//      newState, QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSequentialAnimationGroup11updateStateEN18QAbstractAnimation5StateES1_(
    QSequentialAnimationGroup *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  self->updateState(newState, oldState);
}

//  void
//      QSequentialAnimationGroup::updateDirection(QAbstractAnimation::Direct
//      ion direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSequentialAnimationGroup15updateDirectionEN18QAbstractAnimation9DirectionE(
    QSequentialAnimationGroup *self,
    QAbstractAnimation::Direction direction) {
  self->updateDirection(direction);
}

//  QSequentialAnimationGroupPrivate *QSequentialAnimationGroup::d_func()
extern "C" Q_DECL_EXPORT
QSequentialAnimationGroupPrivate *ritual_ZN25QSequentialAnimationGroup6d_funcEv(
    QSequentialAnimationGroup *self) {
  return self->d_func();
}

//  const QSequentialAnimationGroupPrivate
//      *QSequentialAnimationGroup::d_func() const
extern "C" Q_DECL_EXPORT
const QSequentialAnimationGroupPrivate *ritual_ZNK25QSequentialAnimationGroup6d_funcEv(
    const QSequentialAnimationGroup *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQSequentialAnimationGroup, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSequentialAnimationGroup(
    QSequentialAnimationGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSequentialAnimationGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QSequentialAnimationGroup, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSequentialAnimationGroup() {
  return &QSequentialAnimationGroup::staticMetaObject;
}

//  int QSequentialAnimationGroup::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK25QSequentialAnimationGroup8durationEv(
    const QSequentialAnimationGroup *self) {
  return self->QSequentialAnimationGroup::duration();
}

//  bool QSequentialAnimationGroup::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN25QSequentialAnimationGroup5eventEP6QEvent(
    QSequentialAnimationGroup *self,
    QEvent *event) {
  return static_cast<OwnQSequentialAnimationGroup *>(self)->OwnQSequentialAnimationGroup::event(
      event);
}

//  void QSequentialAnimationGroup::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QSequentialAnimationGroup17updateCurrentTimeEi(
    QSequentialAnimationGroup *self,
    int a0) {
  static_cast<OwnQSequentialAnimationGroup *>(self)->OwnQSequentialAnimationGroup::updateCurrentTime(
      a0);
}

//  void QSequentialAnimationGroup::updateState(QAbstractAnimation::State
//      newState, QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QSequentialAnimationGroup11updateStateEN18QAbstractAnimation5StateES1_(
    QSequentialAnimationGroup *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  static_cast<OwnQSequentialAnimationGroup *>(self)->OwnQSequentialAnimationGroup::updateState(
      newState,
      oldState);
}

//  void
//      QSequentialAnimationGroup::updateDirection(QAbstractAnimation::Direct
//      ion direction)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QSequentialAnimationGroup15updateDirectionEN18QAbstractAnimation9DirectionE(
    QSequentialAnimationGroup *self,
    QAbstractAnimation::Direction direction) {
  static_cast<OwnQSequentialAnimationGroup *>(self)->OwnQSequentialAnimationGroup::updateDirection(
      direction);
}

//  a QBindable<QAbstractAnimation *> a ritual of QSequentialAnimationGroup
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSequentialAnimationGroup__QBindable_QAbstractAnimation(
    QBindable<QAbstractAnimation *> *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
