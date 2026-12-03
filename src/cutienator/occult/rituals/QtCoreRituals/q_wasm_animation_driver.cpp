//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qwasmanimationdriver_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_WASM)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qwasmanimationdriver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QWasmAnimationDriver may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWasmAnimationDriver : QWasmAnimationDriver {
  using QWasmAnimationDriver::start;
  using QWasmAnimationDriver::stop;
};

//  A QWasmAnimationDriver that Python can take functions over in. Every QWasmAnimationDriver
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef qint64 (*CuteQWasmAnimationDriverCall0)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQWasmAnimationDriverCall1)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQWasmAnimationDriverCall2)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQWasmAnimationDriverCall3)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWasmAnimationDriverCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWasmAnimationDriverCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWasmAnimationDriverCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWasmAnimationDriverCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWasmAnimationDriverCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWasmAnimationDriverCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWasmAnimationDriverCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWasmAnimationDriver : public QWasmAnimationDriver {
public:
  using QWasmAnimationDriver::QWasmAnimationDriver;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK16QAnimationDriver7elapsedEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver5startEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver4stopEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver7advanceEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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
  //  qint64 QWasmAnimationDriver::elapsed() const
  qint64 elapsed() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQWasmAnimationDriverCall0 call = reinterpret_cast<CuteQWasmAnimationDriverCall0>(taken[0]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QWasmAnimationDriver::elapsed();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QWasmAnimationDriver::start()
  void start() override {
    if (taken[1]) {
      int handled = 0;
      CuteQWasmAnimationDriverCall1 call = reinterpret_cast<CuteQWasmAnimationDriverCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QWasmAnimationDriver::start();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QWasmAnimationDriver::stop()
  void stop() override {
    if (taken[2]) {
      int handled = 0;
      CuteQWasmAnimationDriverCall2 call = reinterpret_cast<CuteQWasmAnimationDriverCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QWasmAnimationDriver::stop();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAnimationDriver::advance()
  void advance() override {
    if (taken[3]) {
      int handled = 0;
      CuteQWasmAnimationDriverCall3 call = reinterpret_cast<CuteQWasmAnimationDriverCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::advance();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWasmAnimationDriverCall4 call = reinterpret_cast<CuteQWasmAnimationDriverCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWasmAnimationDriverCall5 call = reinterpret_cast<CuteQWasmAnimationDriverCall5>(taken[5]);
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
      CuteQWasmAnimationDriverCall6 call = reinterpret_cast<CuteQWasmAnimationDriverCall6>(taken[6]);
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
      CuteQWasmAnimationDriverCall7 call = reinterpret_cast<CuteQWasmAnimationDriverCall7>(taken[7]);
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
      CuteQWasmAnimationDriverCall8 call = reinterpret_cast<CuteQWasmAnimationDriverCall8>(taken[8]);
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
      CuteQWasmAnimationDriverCall9 call = reinterpret_cast<CuteQWasmAnimationDriverCall9>(taken[9]);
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
      CuteQWasmAnimationDriverCall10 call = reinterpret_cast<CuteQWasmAnimationDriverCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QWasmAnimationDriver::metaObject();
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
    return QWasmAnimationDriver::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWasmAnimationDriver::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QWasmAnimationDriver10metaObjectEv(
    const QWasmAnimationDriver *self) {
  return self->metaObject();
}

//  void *QWasmAnimationDriver::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QWasmAnimationDriver11qt_metacastEPKc(
    QWasmAnimationDriver *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWasmAnimationDriver::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QWasmAnimationDriver11qt_metacallEN11QMetaObject4CallEiPPv(
    QWasmAnimationDriver *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWasmAnimationDriver::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QWasmAnimationDriver2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWasmAnimationDriver::tr(s, c, n));
}

//  QWasmAnimationDriver::QWasmAnimationDriver(QUnifiedTimer *unifiedTimer)
extern "C" Q_DECL_EXPORT
QWasmAnimationDriver *ritual_ZN20QWasmAnimationDriverC1EP13QUnifiedTimer(
    QUnifiedTimer *unifiedTimer) {
  return new CuteQWasmAnimationDriver(unifiedTimer);
}

//  QWasmAnimationDriver::~QWasmAnimationDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QWasmAnimationDriverD1Ev(QWasmAnimationDriver *self) {
  delete self;
}

//  qint64 QWasmAnimationDriver::elapsed() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK20QWasmAnimationDriver7elapsedEv(
    const QWasmAnimationDriver *self) {
  return self->elapsed();
}

//  void QWasmAnimationDriver::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QWasmAnimationDriver5startEv(QWasmAnimationDriver *self) {
  self->start();
}

//  void QWasmAnimationDriver::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QWasmAnimationDriver4stopEv(QWasmAnimationDriver *self) {
  self->stop();
}

//  void QWasmAnimationDriver::handleAnimationFrame(double timestamp)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QWasmAnimationDriver20handleAnimationFrameEd(
    QWasmAnimationDriver *self,
    double timestamp) {
  self->handleAnimationFrame(timestamp);
}

//  void QWasmAnimationDriver::handleFallbackTimeout()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QWasmAnimationDriver21handleFallbackTimeoutEv(
    QWasmAnimationDriver *self) {
  self->handleFallbackTimeout();
}

//  double QWasmAnimationDriver::getCurrentTimeFromTimeline() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK20QWasmAnimationDriver26getCurrentTimeFromTimelineEv(
    const QWasmAnimationDriver *self) {
  return self->getCurrentTimeFromTimeline();
}

//  a Python function taken by a CuteQWasmAnimationDriver, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWasmAnimationDriver(
    QWasmAnimationDriver *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWasmAnimationDriver *>(self)->take(key, call);
}

//  the method list moc wrote for QWasmAnimationDriver, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWasmAnimationDriver() {
  return &QWasmAnimationDriver::staticMetaObject;
}

//  qint64 QWasmAnimationDriver::elapsed() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK20QWasmAnimationDriver7elapsedEv(
    const QWasmAnimationDriver *self) {
  return self->QWasmAnimationDriver::elapsed();
}

//  void QWasmAnimationDriver::start()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QWasmAnimationDriver5startEv(
    QWasmAnimationDriver *self) {
  static_cast<OwnQWasmAnimationDriver *>(self)->OwnQWasmAnimationDriver::start();
}

//  void QWasmAnimationDriver::stop()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QWasmAnimationDriver4stopEv(QWasmAnimationDriver *self) {
  static_cast<OwnQWasmAnimationDriver *>(self)->OwnQWasmAnimationDriver::stop();
}

#endif  // defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_WASM)

//  reads the data member uint32_t
//      QWasmAnimationDriver::m_animateCallbackHandle
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QWasmAnimationDriver23m_animateCallbackHandle(
    QWasmAnimationDriver *self) {
  return self->m_animateCallbackHandle;
}

//  writes the data member uint32_t
//      QWasmAnimationDriver::m_animateCallbackHandle
extern "C" Q_DECL_EXPORT
void ritual_set_20QWasmAnimationDriver23m_animateCallbackHandle(
    QWasmAnimationDriver *self,
    uint32_t value) {
  self->m_animateCallbackHandle = value;
}

//  reads the data member double QWasmAnimationDriver::m_startTimestamp
extern "C" Q_DECL_EXPORT
double ritual_get_20QWasmAnimationDriver16m_startTimestamp(
    QWasmAnimationDriver *self) {
  return self->m_startTimestamp;
}

//  writes the data member double QWasmAnimationDriver::m_startTimestamp
extern "C" Q_DECL_EXPORT
void ritual_set_20QWasmAnimationDriver16m_startTimestamp(
    QWasmAnimationDriver *self,
    double value) {
  self->m_startTimestamp = value;
}

//  reads the data member double QWasmAnimationDriver::m_currentTimestamp
extern "C" Q_DECL_EXPORT
double ritual_get_20QWasmAnimationDriver18m_currentTimestamp(
    QWasmAnimationDriver *self) {
  return self->m_currentTimestamp;
}

//  writes the data member double QWasmAnimationDriver::m_currentTimestamp
extern "C" Q_DECL_EXPORT
void ritual_set_20QWasmAnimationDriver18m_currentTimestamp(
    QWasmAnimationDriver *self,
    double value) {
  self->m_currentTimestamp = value;
}

#endif  // defined(Q_OS_WASM)
