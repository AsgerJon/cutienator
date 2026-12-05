//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktimeline_p_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25:
//  took out the ritual of QQuickTimeLine::sync(), which
//  Qt declares but its library does not offer (undefined
//  reference when linking), and its row.
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-05: the ritual of QQuickTimeLine::sync()
//  came back at the end of the file on 2026-12-02 and stays there as
//  a known gap. Qt declares sync() and defines it nowhere (its body is
//  commented out in qquicktimeline.cpp), so every system leaves this
//  ritual out and the cute function raises NotImplementedError.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicktimeline_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qeasingcurve.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickTimeLine may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickTimeLine : QQuickTimeLine {
  using QQuickTimeLine::updateCurrentTime;
  using QQuickTimeLine::debugAnimation;
};

//  A QQuickTimeLine that Python can take functions over in. Every QQuickTimeLine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef int (*CuteQQuickTimeLineCall0)(const void *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickTimeLineCall1)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickTimeLineCall2)(const void *, const QDebug *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickTimeLineCall3)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickTimeLineCall4)(const void *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickTimeLineCall5)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickTimeLineCall6)(const void *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTimeLineCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTimeLineCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimeLineCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimeLineCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimeLineCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimeLineCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimeLineCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickTimeLine : public QQuickTimeLine {
public:
  using QQuickTimeLine::QQuickTimeLine;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZNK21QAbstractAnimationJob8durationEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob17updateCurrentTimeEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZNK21QAbstractAnimationJob14debugAnimationE6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob15updateLoopCountEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob11updateStateENS_5StateES0_")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob15updateDirectionENS_9DirectionE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob28topLevelAnimationLoopChangedEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(qml_animation)
  //  int QQuickTimeLine::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickTimeLineCall0 call = reinterpret_cast<CuteQQuickTimeLineCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickTimeLine::duration();
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickTimeLine::updateCurrentTime(int a0)
  void updateCurrentTime(int a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickTimeLineCall1 call = reinterpret_cast<CuteQQuickTimeLineCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickTimeLine::updateCurrentTime(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickTimeLine::debugAnimation(QDebug d) const
  void debugAnimation(QDebug d) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickTimeLineCall2 call = reinterpret_cast<CuteQQuickTimeLineCall2>(taken[2]);
      call(this, &d, &handled);
      if (handled) return;
    }
    QQuickTimeLine::debugAnimation(d);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateLoopCount(int a0)
  void updateLoopCount(int a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickTimeLineCall3 call = reinterpret_cast<CuteQQuickTimeLineCall3>(taken[3]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateLoopCount(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateState(QAbstractAnimationJob::State
  //      newState, QAbstractAnimationJob::State oldState)
  void updateState(
      QAbstractAnimationJob::State newState,
      QAbstractAnimationJob::State oldState) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickTimeLineCall4 call = reinterpret_cast<CuteQQuickTimeLineCall4>(taken[4]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateDirection(QAbstractAnimationJob::Di
  //      rection direction)
  void updateDirection(QAbstractAnimationJob::Direction direction) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickTimeLineCall5 call = reinterpret_cast<CuteQQuickTimeLineCall5>(taken[5]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateDirection(direction);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::topLevelAnimationLoopChanged()
  void topLevelAnimationLoopChanged() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickTimeLineCall6 call = reinterpret_cast<CuteQQuickTimeLineCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::topLevelAnimationLoopChanged();
  }
#endif  // QT_CONFIG(qml_animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickTimeLineCall7 call = reinterpret_cast<CuteQQuickTimeLineCall7>(taken[7]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickTimeLineCall8 call = reinterpret_cast<CuteQQuickTimeLineCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickTimeLineCall9 call = reinterpret_cast<CuteQQuickTimeLineCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickTimeLineCall10 call = reinterpret_cast<CuteQQuickTimeLineCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickTimeLineCall11 call = reinterpret_cast<CuteQQuickTimeLineCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickTimeLineCall12 call = reinterpret_cast<CuteQQuickTimeLineCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickTimeLineCall13 call = reinterpret_cast<CuteQQuickTimeLineCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickTimeLine::metaObject();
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
    return QQuickTimeLine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickTimeLine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQuickTimeLine10metaObjectEv(
    const QQuickTimeLine *self) {
  return self->metaObject();
}

//  void *QQuickTimeLine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQuickTimeLine11qt_metacastEPKc(
    QQuickTimeLine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QQuickTimeLine::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQuickTimeLine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTimeLine::tr(s, c, n));
}

//  QQuickTimeLine::QQuickTimeLine(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickTimeLine *ritual_ZN14QQuickTimeLineC1EP7QObject(QObject *parent) {
  return new CuteQQuickTimeLine(parent);
}

//  QQuickTimeLine::~QQuickTimeLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLineD1Ev(QQuickTimeLine *self) {
  delete self;
}

//  SyncMode QQuickTimeLine::syncMode() const
extern "C" Q_DECL_EXPORT
QQuickTimeLine::SyncMode ritual_ZNK14QQuickTimeLine8syncModeEv(
    const QQuickTimeLine *self) {
  return self->syncMode();
}

//  void QQuickTimeLine::setSyncMode(SyncMode a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine11setSyncModeENS_8SyncModeE(
    QQuickTimeLine *self,
    QQuickTimeLine::SyncMode a0) {
  self->setSyncMode(a0);
}

//  void QQuickTimeLine::pause(QQuickTimeLineObject &a0, int a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine5pauseER20QQuickTimeLineObjecti(
    QQuickTimeLine *self,
    QQuickTimeLineObject *a0,
    int a1) {
  self->pause(*a0, a1);
}

//  void QQuickTimeLine::callback(const QQuickTimeLineCallback &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine8callbackERK22QQuickTimeLineCallback(
    QQuickTimeLine *self,
    const QQuickTimeLineCallback *a0) {
  self->callback(*a0);
}

//  void QQuickTimeLine::set(QQuickTimeLineValue &a0, qreal a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine3setER19QQuickTimeLineValued(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal a1) {
  self->set(*a0, a1);
}

//  int QQuickTimeLine::accel(QQuickTimeLineValue &a0, qreal velocity, qreal
//      accel)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickTimeLine5accelER19QQuickTimeLineValuedd(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal velocity,
    qreal accel) {
  return self->accel(*a0, velocity, accel);
}

//  int QQuickTimeLine::accel(QQuickTimeLineValue &a0, qreal velocity, qreal
//      accel, qreal maxDistance)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickTimeLine5accelER19QQuickTimeLineValueddd(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal velocity,
    qreal accel,
    qreal maxDistance) {
  return self->accel(*a0, velocity, accel, maxDistance);
}

//  int QQuickTimeLine::accelDistance(QQuickTimeLineValue &a0, qreal
//      velocity, qreal distance)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickTimeLine13accelDistanceER19QQuickTimeLineValuedd(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal velocity,
    qreal distance) {
  return self->accelDistance(*a0, velocity, distance);
}

//  void QQuickTimeLine::move(QQuickTimeLineValue &a0, qreal destination, int
//      time)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine4moveER19QQuickTimeLineValuedi(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal destination,
    int time) {
  self->move(*a0, destination, time);
}

//  void QQuickTimeLine::move(QQuickTimeLineValue &a0, qreal destination,
//      const QEasingCurve &a2, int time)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine4moveER19QQuickTimeLineValuedRK12QEasingCurvei(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal destination,
    const QEasingCurve *a2,
    int time) {
  self->move(*a0, destination, *a2, time);
}

//  void QQuickTimeLine::moveBy(QQuickTimeLineValue &a0, qreal change, int
//      time)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine6moveByER19QQuickTimeLineValuedi(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal change,
    int time) {
  self->moveBy(*a0, change, time);
}

//  void QQuickTimeLine::moveBy(QQuickTimeLineValue &a0, qreal change, const
//      QEasingCurve &a2, int time)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine6moveByER19QQuickTimeLineValuedRK12QEasingCurvei(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    qreal change,
    const QEasingCurve *a2,
    int time) {
  self->moveBy(*a0, change, *a2, time);
}

//  void QQuickTimeLine::setSyncPoint(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine12setSyncPointEi(
    QQuickTimeLine *self,
    int a0) {
  self->setSyncPoint(a0);
}

//  int QQuickTimeLine::syncPoint() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQuickTimeLine9syncPointEv(const QQuickTimeLine *self) {
  return self->syncPoint();
}

//  void QQuickTimeLine::sync(QQuickTimeLineValue &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine4syncER19QQuickTimeLineValue(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0) {
  self->sync(*a0);
}

//  void QQuickTimeLine::sync(QQuickTimeLineValue &a0, QQuickTimeLineValue
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine4syncER19QQuickTimeLineValueS1_(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0,
    QQuickTimeLineValue *a1) {
  self->sync(*a0, *a1);
}

//  void QQuickTimeLine::reset(QQuickTimeLineValue &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine5resetER19QQuickTimeLineValue(
    QQuickTimeLine *self,
    QQuickTimeLineValue *a0) {
  self->reset(*a0);
}

//  void QQuickTimeLine::complete()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine8completeEv(QQuickTimeLine *self) {
  self->complete();
}

//  void QQuickTimeLine::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine5clearEv(QQuickTimeLine *self) {
  self->clear();
}

//  bool QQuickTimeLine::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQuickTimeLine8isActiveEv(const QQuickTimeLine *self) {
  return self->isActive();
}

//  int QQuickTimeLine::time() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQuickTimeLine4timeEv(const QQuickTimeLine *self) {
  return self->time();
}

//  int QQuickTimeLine::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQuickTimeLine8durationEv(const QQuickTimeLine *self) {
  return self->duration();
}

//  void QQuickTimeLine::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine7updatedEv(QQuickTimeLine *self) {
  self->updated();
}

//  void QQuickTimeLine::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine17updateCurrentTimeEi(
    QQuickTimeLine *self,
    int a0) {
  self->updateCurrentTime(a0);
}

//  void QQuickTimeLine::debugAnimation(QDebug d) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QQuickTimeLine14debugAnimationE6QDebug(
    const QQuickTimeLine *self,
    const QDebug *d) {
  self->debugAnimation(*d);
}

//  void QQuickTimeLine::remove(QQuickTimeLineObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine6removeEP20QQuickTimeLineObject(
    QQuickTimeLine *self,
    QQuickTimeLineObject *a0) {
  self->remove(a0);
}

//  QQuickTimeLine as the QAbstractAnimationJob it is built on
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_cast_QQuickTimeLine_QAbstractAnimationJob(
    QQuickTimeLine *self) {
  return static_cast<QAbstractAnimationJob *>(self);
}

//  a Python function taken by a CuteQQuickTimeLine, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTimeLine(
    QQuickTimeLine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTimeLine *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickTimeLine, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickTimeLine() {
  return &QQuickTimeLine::staticMetaObject;
}

//  int QQuickTimeLine::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QQuickTimeLine8durationEv(const QQuickTimeLine *self) {
  return self->QQuickTimeLine::duration();
}

//  void QQuickTimeLine::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QQuickTimeLine17updateCurrentTimeEi(
    QQuickTimeLine *self,
    int a0) {
  static_cast<OwnQQuickTimeLine *>(self)->OwnQQuickTimeLine::updateCurrentTime(
      a0);
}

//  void QQuickTimeLine::debugAnimation(QDebug d) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK14QQuickTimeLine14debugAnimationE6QDebug(
    const QQuickTimeLine *self,
    const QDebug *d) {
  static_cast<const OwnQQuickTimeLine *>(self)->OwnQQuickTimeLine::debugAnimation(
      *d);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickTimeLinePrivate * QQuickTimeLine::d
extern "C" Q_DECL_EXPORT
QQuickTimeLinePrivate *ritual_get_14QQuickTimeLine1d(QQuickTimeLine *self) {
  return self->d;
}

//  writes the data member QQuickTimeLinePrivate * QQuickTimeLine::d
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickTimeLine1d(
    QQuickTimeLine *self,
    QQuickTimeLinePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  void QQuickTimeLine::completed()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine9completedEv(QQuickTimeLine *self) {
  self->completed();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int QQuickTimeLine::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickTimeLine11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTimeLine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickTimeLine::sync()
//  Qt declares it and defines it nowhere, so no library of Qt offers
//  it and Summon leaves this ritual out on every system (by hand,
//  2026-12-05).
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeLine4syncEv(QQuickTimeLine *self) {
  self->sync();
}
