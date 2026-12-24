//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qparallelanimationgroup.h, Qt 6.12.0. Changes made here are lost,
//  save 'CuteQParallelAnimationGroup', 'CutePlacedQParallelAnimationGroup',
//  'ritual_cute_placed_size_QParallelAnimationGroup',
//  'ritual_cute_place_QParallelAnimationGroup', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qparallelanimationgroup.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QParallelAnimationGroup may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQParallelAnimationGroup : QParallelAnimationGroup {
  using QParallelAnimationGroup::event;
  using QParallelAnimationGroup::updateCurrentTime;
  using QParallelAnimationGroup::updateState;
  using QParallelAnimationGroup::updateDirection;
};

//  A QParallelAnimationGroup that Python can take functions over in. Every QParallelAnimationGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef int (*CuteQParallelAnimationGroupCall0)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CuteQParallelAnimationGroupCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQParallelAnimationGroupCall2)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQParallelAnimationGroupCall3)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQParallelAnimationGroupCall4)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQParallelAnimationGroupCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQParallelAnimationGroupCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQParallelAnimationGroupCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQParallelAnimationGroupCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQParallelAnimationGroupCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQParallelAnimationGroupCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQParallelAnimationGroup : public QParallelAnimationGroup {
public:
  using QParallelAnimationGroup::QParallelAnimationGroup;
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
  //  int QParallelAnimationGroup::duration() const
  int duration() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQParallelAnimationGroupCall0 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QParallelAnimationGroup::duration();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  bool QParallelAnimationGroup::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQParallelAnimationGroupCall1 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QParallelAnimationGroup::event(event);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QParallelAnimationGroup::updateCurrentTime(int currentTime)
  void updateCurrentTime(int currentTime) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQParallelAnimationGroupCall2 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall2>(taken[2]);
      cuteCall(this, currentTime, &cuteHandled);
      if (cuteHandled) return;
    }
    QParallelAnimationGroup::updateCurrentTime(currentTime);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QParallelAnimationGroup::updateState(QAbstractAnimation::State
  //      newState, QAbstractAnimation::State oldState)
  void updateState(
      QAbstractAnimation::State newState,
      QAbstractAnimation::State oldState) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQParallelAnimationGroupCall3 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall3>(taken[3]);
      cuteCall(this, static_cast<int>(newState), static_cast<int>(oldState), &cuteHandled);
      if (cuteHandled) return;
    }
    QParallelAnimationGroup::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QParallelAnimationGroup::updateDirection(QAbstractAnimation::Dir
  //      ection direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQParallelAnimationGroupCall4 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall4>(taken[4]);
      cuteCall(this, static_cast<int>(direction), &cuteHandled);
      if (cuteHandled) return;
    }
    QParallelAnimationGroup::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQParallelAnimationGroupCall5 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall5>(taken[5]);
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
      CuteQParallelAnimationGroupCall6 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall6>(taken[6]);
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
      CuteQParallelAnimationGroupCall7 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall7>(taken[7]);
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
      CuteQParallelAnimationGroupCall8 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall8>(taken[8]);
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
      CuteQParallelAnimationGroupCall9 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall9>(taken[9]);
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
      CuteQParallelAnimationGroupCall10 cuteCall = reinterpret_cast<CuteQParallelAnimationGroupCall10>(taken[10]);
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
    return QParallelAnimationGroup::metaObject();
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
    return QParallelAnimationGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QParallelAnimationGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QParallelAnimationGroup10metaObjectEv(
    const QParallelAnimationGroup *self) {
  return self->metaObject();
}

//  void *QParallelAnimationGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QParallelAnimationGroup11qt_metacastEPKc(
    QParallelAnimationGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QParallelAnimationGroup::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QParallelAnimationGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QParallelAnimationGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QParallelAnimationGroup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QParallelAnimationGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QParallelAnimationGroup::tr(s, c, n));
}

//  QParallelAnimationGroup::QParallelAnimationGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
QParallelAnimationGroup *ritual_ZN23QParallelAnimationGroupC1EP7QObject(
    QObject *parent) {
  return new CuteQParallelAnimationGroup(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQParallelAnimationGroup final : public CuteQParallelAnimationGroup {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQParallelAnimationGroup(CuteEnd end)
      : CuteQParallelAnimationGroup(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQParallelAnimationGroup() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QParallelAnimationGroup(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQParallelAnimationGroup));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QParallelAnimationGroup *ritual_cute_place_QParallelAnimationGroup(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQParallelAnimationGroup(
      reinterpret_cast<CutePlacedQParallelAnimationGroup::CuteEnd>(end));
}

//  QParallelAnimationGroup::~QParallelAnimationGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QParallelAnimationGroupD1Ev(QParallelAnimationGroup *self) {
  delete self;
}

//  int QParallelAnimationGroup::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QParallelAnimationGroup8durationEv(
    const QParallelAnimationGroup *self) {
  return self->duration();
}

//  bool QParallelAnimationGroup::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QParallelAnimationGroup5eventEP6QEvent(
    QParallelAnimationGroup *self,
    QEvent *event) {
  return self->event(event);
}

//  void QParallelAnimationGroup::updateCurrentTime(int currentTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QParallelAnimationGroup17updateCurrentTimeEi(
    QParallelAnimationGroup *self,
    int currentTime) {
  self->updateCurrentTime(currentTime);
}

//  void QParallelAnimationGroup::updateState(QAbstractAnimation::State
//      newState, QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QParallelAnimationGroup11updateStateEN18QAbstractAnimation5StateES1_(
    QParallelAnimationGroup *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  self->updateState(newState, oldState);
}

//  void
//      QParallelAnimationGroup::updateDirection(QAbstractAnimation::Directio
//      n direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QParallelAnimationGroup15updateDirectionEN18QAbstractAnimation9DirectionE(
    QParallelAnimationGroup *self,
    QAbstractAnimation::Direction direction) {
  self->updateDirection(direction);
}

//  a Python function taken by a CuteQParallelAnimationGroup, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QParallelAnimationGroup(
    QParallelAnimationGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQParallelAnimationGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QParallelAnimationGroup, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QParallelAnimationGroup() {
  return &QParallelAnimationGroup::staticMetaObject;
}

//  int QParallelAnimationGroup::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QParallelAnimationGroup8durationEv(
    const QParallelAnimationGroup *self) {
  return self->QParallelAnimationGroup::duration();
}

//  bool QParallelAnimationGroup::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QParallelAnimationGroup5eventEP6QEvent(
    QParallelAnimationGroup *self,
    QEvent *event) {
  return static_cast<OwnQParallelAnimationGroup *>(self)->OwnQParallelAnimationGroup::event(
      event);
}

//  void QParallelAnimationGroup::updateCurrentTime(int currentTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QParallelAnimationGroup17updateCurrentTimeEi(
    QParallelAnimationGroup *self,
    int currentTime) {
  static_cast<OwnQParallelAnimationGroup *>(self)->OwnQParallelAnimationGroup::updateCurrentTime(
      currentTime);
}

//  void QParallelAnimationGroup::updateState(QAbstractAnimation::State
//      newState, QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QParallelAnimationGroup11updateStateEN18QAbstractAnimation5StateES1_(
    QParallelAnimationGroup *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  static_cast<OwnQParallelAnimationGroup *>(self)->OwnQParallelAnimationGroup::updateState(
      newState,
      oldState);
}

//  void
//      QParallelAnimationGroup::updateDirection(QAbstractAnimation::Directio
//      n direction)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QParallelAnimationGroup15updateDirectionEN18QAbstractAnimation9DirectionE(
    QParallelAnimationGroup *self,
    QAbstractAnimation::Direction direction) {
  static_cast<OwnQParallelAnimationGroup *>(self)->OwnQParallelAnimationGroup::updateDirection(
      direction);
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
