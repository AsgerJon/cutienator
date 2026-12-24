//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractanimation.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQAbstractAnimation', 'CutePlacedQAbstractAnimation',
//  'ritual_cute_placed_size_QAbstractAnimation',
//  'ritual_cute_place_QAbstractAnimation', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qabstractanimation.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/QAbstractAnimation>

//  Only a class built on QAbstractAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractAnimation : QAbstractAnimation {
  using QAbstractAnimation::event;
  using QAbstractAnimation::updateState;
  using QAbstractAnimation::updateDirection;
};

//  A QAbstractAnimation that Python can take functions over in. Every QAbstractAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef int (*CuteQAbstractAnimationCall0)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CuteQAbstractAnimationCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQAbstractAnimationCall2)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQAbstractAnimationCall3)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQAbstractAnimationCall4)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractAnimationCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractAnimation : public QAbstractAnimation {
public:
  using QAbstractAnimation::QAbstractAnimation;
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
  //  int QAbstractAnimation::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractAnimationCall0 call = reinterpret_cast<CuteQAbstractAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  bool QAbstractAnimation::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractAnimationCall1 call = reinterpret_cast<CuteQAbstractAnimationCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QAbstractAnimation::event(event);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QAbstractAnimation::updateCurrentTime(int currentTime)
  void updateCurrentTime(int currentTime) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractAnimationCall2 call = reinterpret_cast<CuteQAbstractAnimationCall2>(taken[2]);
      call(this, currentTime, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAbstractAnimation::updateState(QAbstractAnimation::State
  //      newState, QAbstractAnimation::State oldState)
  void updateState(
      QAbstractAnimation::State newState,
      QAbstractAnimation::State oldState) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractAnimationCall3 call = reinterpret_cast<CuteQAbstractAnimationCall3>(taken[3]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QAbstractAnimation::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void
  //      QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
  //      direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstractAnimationCall4 call = reinterpret_cast<CuteQAbstractAnimationCall4>(taken[4]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QAbstractAnimation::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstractAnimationCall5 call = reinterpret_cast<CuteQAbstractAnimationCall5>(taken[5]);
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
      CuteQAbstractAnimationCall6 call = reinterpret_cast<CuteQAbstractAnimationCall6>(taken[6]);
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
      CuteQAbstractAnimationCall7 call = reinterpret_cast<CuteQAbstractAnimationCall7>(taken[7]);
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
      CuteQAbstractAnimationCall8 call = reinterpret_cast<CuteQAbstractAnimationCall8>(taken[8]);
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
      CuteQAbstractAnimationCall9 call = reinterpret_cast<CuteQAbstractAnimationCall9>(taken[9]);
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
      CuteQAbstractAnimationCall10 call = reinterpret_cast<CuteQAbstractAnimationCall10>(taken[10]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QAbstractAnimation::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return QAbstractAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QAbstractAnimation10metaObjectEv(
    const QAbstractAnimation *self) {
  return self->metaObject();
}

//  void *QAbstractAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QAbstractAnimation11qt_metacastEPKc(
    QAbstractAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QAbstractAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QAbstractAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractAnimation::tr(s, c, n));
}

//  QAbstractAnimation::QAbstractAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractAnimation *ritual_ZN18QAbstractAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractAnimation(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQAbstractAnimation final : public CuteQAbstractAnimation {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQAbstractAnimation(CuteEnd end)
      : CuteQAbstractAnimation(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQAbstractAnimation() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QAbstractAnimation(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQAbstractAnimation));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QAbstractAnimation *ritual_cute_place_QAbstractAnimation(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQAbstractAnimation(
      reinterpret_cast<CutePlacedQAbstractAnimation::CuteEnd>(end));
}

//  QAbstractAnimation::~QAbstractAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimationD1Ev(QAbstractAnimation *self) {
  delete self;
}

//  State QAbstractAnimation::state() const
extern "C" Q_DECL_EXPORT
QAbstractAnimation::State ritual_ZNK18QAbstractAnimation5stateEv(
    const QAbstractAnimation *self) {
  return self->state();
}

//  QBindable<QAbstractAnimation::State> QAbstractAnimation::bindableState()
//      const
extern "C" Q_DECL_EXPORT
QBindable<QAbstractAnimation::State> *ritual_ZNK18QAbstractAnimation13bindableStateEv(
    const QAbstractAnimation *self) {
  return new QBindable<QAbstractAnimation::State>(self->bindableState());
}

//  QAnimationGroup *QAbstractAnimation::group() const
extern "C" Q_DECL_EXPORT
QAnimationGroup *ritual_ZNK18QAbstractAnimation5groupEv(
    const QAbstractAnimation *self) {
  return self->group();
}

//  Direction QAbstractAnimation::direction() const
extern "C" Q_DECL_EXPORT
QAbstractAnimation::Direction ritual_ZNK18QAbstractAnimation9directionEv(
    const QAbstractAnimation *self) {
  return self->direction();
}

//  void QAbstractAnimation::setDirection(Direction direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation12setDirectionENS_9DirectionE(
    QAbstractAnimation *self,
    QAbstractAnimation::Direction direction) {
  self->setDirection(direction);
}

//  QBindable<Direction> QAbstractAnimation::bindableDirection()
extern "C" Q_DECL_EXPORT
QBindable<QAbstractAnimation::Direction> *ritual_ZN18QAbstractAnimation17bindableDirectionEv(
    QAbstractAnimation *self) {
  return new QBindable<QAbstractAnimation::Direction>(
      self->bindableDirection());
}

//  int QAbstractAnimation::currentTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractAnimation11currentTimeEv(
    const QAbstractAnimation *self) {
  return self->currentTime();
}

//  QBindable<int> QAbstractAnimation::bindableCurrentTime()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN18QAbstractAnimation19bindableCurrentTimeEv(
    QAbstractAnimation *self) {
  return new QBindable<int>(self->bindableCurrentTime());
}

//  int QAbstractAnimation::currentLoopTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractAnimation15currentLoopTimeEv(
    const QAbstractAnimation *self) {
  return self->currentLoopTime();
}

//  int QAbstractAnimation::loopCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractAnimation9loopCountEv(
    const QAbstractAnimation *self) {
  return self->loopCount();
}

//  void QAbstractAnimation::setLoopCount(int loopCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation12setLoopCountEi(
    QAbstractAnimation *self,
    int loopCount) {
  self->setLoopCount(loopCount);
}

//  QBindable<int> QAbstractAnimation::bindableLoopCount()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN18QAbstractAnimation17bindableLoopCountEv(
    QAbstractAnimation *self) {
  return new QBindable<int>(self->bindableLoopCount());
}

//  int QAbstractAnimation::currentLoop() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractAnimation11currentLoopEv(
    const QAbstractAnimation *self) {
  return self->currentLoop();
}

//  QBindable<int> QAbstractAnimation::bindableCurrentLoop() const
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZNK18QAbstractAnimation19bindableCurrentLoopEv(
    const QAbstractAnimation *self) {
  return new QBindable<int>(self->bindableCurrentLoop());
}

//  int QAbstractAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractAnimation8durationEv(
    const QAbstractAnimation *self) {
  return self->duration();
}

//  int QAbstractAnimation::totalDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractAnimation13totalDurationEv(
    const QAbstractAnimation *self) {
  return self->totalDuration();
}

//  void QAbstractAnimation::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation8finishedEv(QAbstractAnimation *self) {
  self->finished();
}

//  void QAbstractAnimation::stateChanged(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation12stateChangedENS_5StateES0_(
    QAbstractAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  self->stateChanged(newState, oldState);
}

//  void QAbstractAnimation::currentLoopChanged(int currentLoop)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation18currentLoopChangedEi(
    QAbstractAnimation *self,
    int currentLoop) {
  self->currentLoopChanged(currentLoop);
}

//  void QAbstractAnimation::directionChanged(QAbstractAnimation::Direction
//      a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation16directionChangedENS_9DirectionE(
    QAbstractAnimation *self,
    QAbstractAnimation::Direction a0) {
  self->directionChanged(a0);
}

//  void QAbstractAnimation::start(QAbstractAnimation::DeletionPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation5startENS_14DeletionPolicyE(
    QAbstractAnimation *self,
    QAbstractAnimation::DeletionPolicy policy) {
  self->start(policy);
}

//  void QAbstractAnimation::pause()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation5pauseEv(QAbstractAnimation *self) {
  self->pause();
}

//  void QAbstractAnimation::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation6resumeEv(QAbstractAnimation *self) {
  self->resume();
}

//  void QAbstractAnimation::setPaused(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation9setPausedEb(
    QAbstractAnimation *self,
    bool a0) {
  self->setPaused(a0);
}

//  void QAbstractAnimation::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation4stopEv(QAbstractAnimation *self) {
  self->stop();
}

//  void QAbstractAnimation::setCurrentTime(int msecs)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation14setCurrentTimeEi(
    QAbstractAnimation *self,
    int msecs) {
  self->setCurrentTime(msecs);
}


//  bool QAbstractAnimation::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractAnimation5eventEP6QEvent(
    QAbstractAnimation *self,
    QEvent *event) {
  return self->event(event);
}

//  void QAbstractAnimation::updateCurrentTime(int currentTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation17updateCurrentTimeEi(
    QAbstractAnimation *self,
    int currentTime) {
  self->updateCurrentTime(currentTime);
}

//  void QAbstractAnimation::updateState(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation11updateStateENS_5StateES0_(
    QAbstractAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  self->updateState(newState, oldState);
}

//  void QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
//      direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE(
    QAbstractAnimation *self,
    QAbstractAnimation::Direction direction) {
  self->updateDirection(direction);
}



//  a Python function taken by a CuteQAbstractAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractAnimation(
    QAbstractAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractAnimation() {
  return &QAbstractAnimation::staticMetaObject;
}

//  bool QAbstractAnimation::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractAnimation5eventEP6QEvent(
    QAbstractAnimation *self,
    QEvent *event) {
  return static_cast<OwnQAbstractAnimation *>(self)->OwnQAbstractAnimation::event(
      event);
}

//  void QAbstractAnimation::updateState(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QAbstractAnimation11updateStateENS_5StateES0_(
    QAbstractAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  static_cast<OwnQAbstractAnimation *>(self)->OwnQAbstractAnimation::updateState(
      newState,
      oldState);
}

//  void QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
//      direction)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE(
    QAbstractAnimation *self,
    QAbstractAnimation::Direction direction) {
  static_cast<OwnQAbstractAnimation *>(self)->OwnQAbstractAnimation::updateDirection(
      direction);
}

//  QList<QAbstractAnimation *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractAnimation *> *ritual_list_make_QAbstractAnimation_ptr() {
  return new QList<QAbstractAnimation *>();
}

//  void QList<QAbstractAnimation *>::append(const QAbstractAnimation *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractAnimation_ptr(
    QList<QAbstractAnimation *> *self,
    QAbstractAnimation *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractAnimation *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractAnimation_ptr(
    const QList<QAbstractAnimation *> *self) {
  return self->size();
}

//  const QAbstractAnimation * &QList<QAbstractAnimation *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QAbstractAnimation *ritual_list_at_QAbstractAnimation_ptr(
    const QList<QAbstractAnimation *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractAnimation *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractAnimation_ptr(
    QList<QAbstractAnimation *> *self) {
  delete self;
}

//  a QBindable<QAbstractAnimation::State> a ritual of QAbstractAnimation
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractAnimation__QBindable_QAbstractAnimation_State(
    QBindable<QAbstractAnimation::State> *self) {
  delete self;
}

//  a QBindable<QAbstractAnimation::Direction> a ritual of QAbstractAnimation
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractAnimation__QBindable_QAbstractAnimation_Direction(
    QBindable<QAbstractAnimation::Direction> *self) {
  delete self;
}

//  a QBindable<int> a ritual of QAbstractAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractAnimation__QBindable_int(QBindable<int> *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  QHash<QAbstractAnimation *, int>: QHash<QAbstractAnimation *, int>()
extern "C" Q_DECL_EXPORT
QHash<QAbstractAnimation *, int> *ritual_map_make_QHash_QAbstractAnimation_ptr_int() {
  return new QHash<QAbstractAnimation *, int>();
}

//  QHash<QAbstractAnimation *, int>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QAbstractAnimation_ptr_int(
    QHash<QAbstractAnimation *, int> *self,
    QAbstractAnimation *key,
    int value) {
  self->insert(key, value);
}

//  QHash<QAbstractAnimation *, int>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QAbstractAnimation_ptr_int(
    const QHash<QAbstractAnimation *, int> *self) {
  return self->size();
}

//  QHash<QAbstractAnimation *, int>: the key at a place
extern "C" Q_DECL_EXPORT
QAbstractAnimation *ritual_map_key_QHash_QAbstractAnimation_ptr_int(
    const QHash<QAbstractAnimation *, int> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QAbstractAnimation *, int>: the value at a place
extern "C" Q_DECL_EXPORT
int ritual_map_value_QHash_QAbstractAnimation_ptr_int(
    const QHash<QAbstractAnimation *, int> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QAbstractAnimation *, int>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QAbstractAnimation_ptr_int(
    const QHash<QAbstractAnimation *, int> *self,
    QAbstractAnimation *key) {
  return self->contains(key);
}

//  QHash<QAbstractAnimation *, int>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
int ritual_map_get_QHash_QAbstractAnimation_ptr_int(
    const QHash<QAbstractAnimation *, int> *self,
    QAbstractAnimation *key) {
  return self->value(key);
}

//  QHash<QAbstractAnimation *, int>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QAbstractAnimation_ptr_int(
    QHash<QAbstractAnimation *, int> *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  the QMetaType of QList<QAbstractAnimation *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractAnimation_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractAnimation *>>());
}

//  the QMetaSequence of QList<QAbstractAnimation *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractAnimation_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractAnimation *>>());
}

//  the QMetaType of QHash<QAbstractAnimation *, int>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QAbstractAnimation_ptr_int() {
  return new QMetaType(QMetaType::fromType<QHash<QAbstractAnimation *, int>>());
}

//  the QMetaAssociation of QHash<QAbstractAnimation *, int>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QAbstractAnimation_ptr_int() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QAbstractAnimation *, int>>());
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
