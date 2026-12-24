//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsequentialanimationgroup.h, Qt 6.12.0. Changes made here are
//  lost, save 'CuteQSequentialAnimationGroup',
//  'CutePlacedQSequentialAnimationGroup',
//  'ritual_cute_placed_size_QSequentialAnimationGroup',
//  'ritual_cute_place_QSequentialAnimationGroup', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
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
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall0 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSequentialAnimationGroup::duration();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  bool QSequentialAnimationGroup::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall1 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSequentialAnimationGroup::event(event);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QSequentialAnimationGroup::updateCurrentTime(int a0)
  void updateCurrentTime(int a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall2 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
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
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall3 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall3>(taken[3]);
      cuteCall(this, static_cast<int>(newState), static_cast<int>(oldState), &cuteHandled);
      if (cuteHandled) return;
    }
    QSequentialAnimationGroup::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QSequentialAnimationGroup::updateDirection(QAbstractAnimation::D
  //      irection direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall4 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall4>(taken[4]);
      cuteCall(this, static_cast<int>(direction), &cuteHandled);
      if (cuteHandled) return;
    }
    QSequentialAnimationGroup::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall5 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall6 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall7 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall8 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall9 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall9>(taken[9]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSequentialAnimationGroupCall10 cuteCall = reinterpret_cast<CuteQSequentialAnimationGroupCall10>(taken[10]);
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
    return QSequentialAnimationGroup::metaObject();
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

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSequentialAnimationGroup final : public CuteQSequentialAnimationGroup {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSequentialAnimationGroup(CuteEnd end)
      : CuteQSequentialAnimationGroup(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSequentialAnimationGroup() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSequentialAnimationGroup(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSequentialAnimationGroup));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSequentialAnimationGroup *ritual_cute_place_QSequentialAnimationGroup(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSequentialAnimationGroup(
      reinterpret_cast<CutePlacedQSequentialAnimationGroup::CuteEnd>(end));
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
