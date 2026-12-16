//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtimer.h, Qt 6.12.0. Edited by hand on 2026-12-16 (the ledger's
//  P128): the Cute++ class answers for the properties of a class of Python
//  and for what QML adds to one object, and 'ritual_cute_placed_size_QTimer'
//  and 'ritual_cute_place_QTimer' added, for a class of Python that is a
//  type of QML. Kept as it is when RitualGenerator writes the file again.
#include <QtCore/qglobal.h>
#include <new>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qtimer.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/Qt>

//  Only a class built on QTimer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTimer : QTimer {
  using QTimer::timerEvent;
};

//  A QTimer that Python can take functions over in. Every QTimer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTimerCall0)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTimerCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTimerCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTimerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTimerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTimerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTimerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTimer : public QTimer {
public:
  using QTimer::QTimer;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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
  //  void QTimer::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTimerCall0 cuteCall = reinterpret_cast<CuteQTimerCall0>(taken[0]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QTimer::timerEvent(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTimerCall1 cuteCall = reinterpret_cast<CuteQTimerCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTimerCall2 cuteCall = reinterpret_cast<CuteQTimerCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTimerCall3 cuteCall = reinterpret_cast<CuteQTimerCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTimerCall4 cuteCall = reinterpret_cast<CuteQTimerCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTimerCall5 cuteCall = reinterpret_cast<CuteQTimerCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTimerCall6 cuteCall = reinterpret_cast<CuteQTimerCall6>(taken[6]);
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

  //  By hand on 2026-12-16: what QML adds to one object, as the
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QTimer::metaObject();
  }
  //  The function reading and writing the properties of the list
  //  (cuteMetaProperty of cute_slot_object), handed over by
  //  ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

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
    //  By hand on 2026-12-16: the function of the properties, and each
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
    return QTimer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTimer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK6QTimer10metaObjectEv(const QTimer *self) {
  return self->metaObject();
}

//  void *QTimer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QTimer11qt_metacastEPKc(QTimer *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTimer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QTimer11qt_metacallEN11QMetaObject4CallEiPPv(
    QTimer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTimer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QTimer2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QTimer::tr(s, c, n));
}

//  QTimer::QTimer(QObject *parent)
extern "C" Q_DECL_EXPORT
QTimer *ritual_ZN6QTimerC1EP7QObject(QObject *parent) {
  return new CuteQTimer(parent);
}

//  By hand on 2026-12-16 (the ledger's P128): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQTimer final : public CuteQTimer {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQTimer(CuteEnd end)
      : CuteQTimer(nullptr), cuteEnd(end) {}
  ~CutePlacedQTimer() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QTimer(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQTimer));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QTimer *ritual_cute_place_QTimer(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQTimer(
      reinterpret_cast<CutePlacedQTimer::CuteEnd>(end));
}

//  QTimer::~QTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimerD1Ev(QTimer *self) {
  delete self;
}

//  bool QTimer::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QTimer8isActiveEv(const QTimer *self) {
  return self->isActive();
}

//  QBindable<bool> QTimer::bindableActive()
extern "C" Q_DECL_EXPORT
QBindable<bool> *ritual_ZN6QTimer14bindableActiveEv(QTimer *self) {
  return new QBindable<bool>(self->bindableActive());
}

//  int QTimer::timerId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QTimer7timerIdEv(const QTimer *self) {
  return self->timerId();
}

//  Qt::TimerId QTimer::id() const
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_ZNK6QTimer2idEv(const QTimer *self) {
  return self->id();
}

//  void QTimer::setInterval(int msec)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer11setIntervalEi(QTimer *self, int msec) {
  self->setInterval(msec);
}

//  int QTimer::interval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QTimer8intervalEv(const QTimer *self) {
  return self->interval();
}

//  QBindable<int> QTimer::bindableInterval()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN6QTimer16bindableIntervalEv(QTimer *self) {
  return new QBindable<int>(self->bindableInterval());
}

//  int QTimer::remainingTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QTimer13remainingTimeEv(const QTimer *self) {
  return self->remainingTime();
}

//  void QTimer::setTimerType(Qt::TimerType atype)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer12setTimerTypeEN2Qt9TimerTypeE(
    QTimer *self,
    Qt::TimerType atype) {
  self->setTimerType(atype);
}

//  Qt::TimerType QTimer::timerType() const
extern "C" Q_DECL_EXPORT
Qt::TimerType ritual_ZNK6QTimer9timerTypeEv(const QTimer *self) {
  return self->timerType();
}

//  QBindable<Qt::TimerType> QTimer::bindableTimerType()
extern "C" Q_DECL_EXPORT
QBindable<Qt::TimerType> *ritual_ZN6QTimer17bindableTimerTypeEv(
    QTimer *self) {
  return new QBindable<Qt::TimerType>(self->bindableTimerType());
}

//  void QTimer::setSingleShot(bool singleShot)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer13setSingleShotEb(QTimer *self, bool singleShot) {
  self->setSingleShot(singleShot);
}

//  bool QTimer::isSingleShot() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QTimer12isSingleShotEv(const QTimer *self) {
  return self->isSingleShot();
}

//  QBindable<bool> QTimer::bindableSingleShot()
extern "C" Q_DECL_EXPORT
QBindable<bool> *ritual_ZN6QTimer18bindableSingleShotEv(QTimer *self) {
  return new QBindable<bool>(self->bindableSingleShot());
}

//  void QTimer::singleShot(int msec, const QObject *receiver, const char
//      *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer10singleShotEiPK7QObjectPKc(
    int msec,
    const QObject *receiver,
    const char *member) {
  QTimer::singleShot(msec, receiver, member);
}

//  void QTimer::singleShot(int msec, Qt::TimerType timerType, const QObject
//      *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer10singleShotEiN2Qt9TimerTypeEPK7QObjectPKc(
    int msec,
    Qt::TimerType timerType,
    const QObject *receiver,
    const char *member) {
  QTimer::singleShot(msec, timerType, receiver, member);
}

//  void QTimer::start(int msec)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer5startEi(QTimer *self, int msec) {
  self->start(msec);
}

//  void QTimer::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer5startEv(QTimer *self) {
  self->start();
}

//  void QTimer::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer4stopEv(QTimer *self) {
  self->stop();
}

//  void QTimer::setInterval(std::chrono::milliseconds value)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer11setIntervalENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QTimer *self,
    long long value) {
  self->setInterval(std::chrono::milliseconds(value));
}

//  std::chrono::milliseconds QTimer::intervalAsDuration() const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK6QTimer18intervalAsDurationEv(const QTimer *self) {
  return static_cast<long long>(self->intervalAsDuration().count());
}

//  std::chrono::milliseconds QTimer::remainingTimeAsDuration() const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK6QTimer23remainingTimeAsDurationEv(const QTimer *self) {
  return static_cast<long long>(self->remainingTimeAsDuration().count());
}

//  void QTimer::singleShot(std::chrono::nanoseconds value, const QObject
//      *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer10singleShotENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEPK7QObjectPKc(
    long long value,
    const QObject *receiver,
    const char *member) {
  QTimer::singleShot(std::chrono::nanoseconds(value), receiver, member);
}

//  void QTimer::singleShot(std::chrono::nanoseconds interval, Qt::TimerType
//      timerType, const QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer10singleShotENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEN2Qt9TimerTypeEPK7QObjectPKc(
    long long interval,
    Qt::TimerType timerType,
    const QObject *receiver,
    const char *member) {
  QTimer::singleShot(
      std::chrono::nanoseconds(interval),
      timerType,
      receiver,
      member);
}

//  void QTimer::start(std::chrono::milliseconds value)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer5startENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QTimer *self,
    long long value) {
  self->start(std::chrono::milliseconds(value));
}

//  void QTimer::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QTimer10timerEventEP11QTimerEvent(
    QTimer *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

//  a Python function taken by a CuteQTimer, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTimer(QTimer *self, const char *key, void *call) {
  return static_cast<CuteQTimer *>(self)->take(key, call);
}

//  the method list moc wrote for QTimer, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTimer() {
  return &QTimer::staticMetaObject;
}

//  void QTimer::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QTimer10timerEventEP11QTimerEvent(
    QTimer *self,
    QTimerEvent *a0) {
  static_cast<OwnQTimer *>(self)->OwnQTimer::timerEvent(a0);
}

//  a QBindable<bool> a ritual of QTimer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTimer__QBindable_bool(QBindable<bool> *self) {
  delete self;
}

//  a QBindable<int> a ritual of QTimer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTimer__QBindable_int(QBindable<int> *self) {
  delete self;
}

//  a QBindable<Qt::TimerType> a ritual of QTimer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTimer__QBindable_Qt_TimerType(
    QBindable<Qt::TimerType> *self) {
  delete self;
}

#endif  // !defined(QT_NO_QOBJECT)
