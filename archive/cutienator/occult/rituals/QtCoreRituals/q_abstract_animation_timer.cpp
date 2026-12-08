//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QAbstractAnimationTimer that Python can take functions over in. Every QAbstractAnimationTimer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef void (*CuteQAbstractAnimationTimerCall0)(const void *, qint64, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQAbstractAnimationTimerCall1)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef qsizetype (*CuteQAbstractAnimationTimerCall2)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractAnimationTimerCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractAnimationTimerCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationTimerCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationTimerCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationTimerCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationTimerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAnimationTimerCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractAnimationTimer : public QAbstractAnimationTimer {
public:
  using QAbstractAnimationTimer::QAbstractAnimationTimer;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN23QAbstractAnimationTimer20updateAnimationsTimeEx")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN23QAbstractAnimationTimer21restartAnimationTimerEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK23QAbstractAnimationTimer21runningAnimationCountEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(animation)
  //  void QAbstractAnimationTimer::updateAnimationsTime(qint64 delta)
  void updateAnimationsTime(qint64 delta) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall0 call = reinterpret_cast<CuteQAbstractAnimationTimerCall0>(taken[0]);
      call(this, delta, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAbstractAnimationTimer::restartAnimationTimer()
  void restartAnimationTimer() override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall1 call = reinterpret_cast<CuteQAbstractAnimationTimerCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  qsizetype QAbstractAnimationTimer::runningAnimationCount() const
  qsizetype runningAnimationCount() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall2 call = reinterpret_cast<CuteQAbstractAnimationTimerCall2>(taken[2]);
      qsizetype given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall3 call = reinterpret_cast<CuteQAbstractAnimationTimerCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall4 call = reinterpret_cast<CuteQAbstractAnimationTimerCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall5 call = reinterpret_cast<CuteQAbstractAnimationTimerCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall6 call = reinterpret_cast<CuteQAbstractAnimationTimerCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall7 call = reinterpret_cast<CuteQAbstractAnimationTimerCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall8 call = reinterpret_cast<CuteQAbstractAnimationTimerCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQAbstractAnimationTimerCall9 call = reinterpret_cast<CuteQAbstractAnimationTimerCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractAnimationTimer::metaObject();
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
    return QAbstractAnimationTimer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractAnimationTimer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QAbstractAnimationTimer10metaObjectEv(
    const QAbstractAnimationTimer *self) {
  return self->metaObject();
}

//  void *QAbstractAnimationTimer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QAbstractAnimationTimer11qt_metacastEPKc(
    QAbstractAnimationTimer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractAnimationTimer::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QAbstractAnimationTimer11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractAnimationTimer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractAnimationTimer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QAbstractAnimationTimer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractAnimationTimer::tr(s, c, n));
}

//  QAbstractAnimationTimer::QAbstractAnimationTimer()
extern "C" Q_DECL_EXPORT
QAbstractAnimationTimer *ritual_ZN23QAbstractAnimationTimerC1Ev() {
  return new CuteQAbstractAnimationTimer();
}

//  QAbstractAnimationTimer::~QAbstractAnimationTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractAnimationTimerD1Ev(QAbstractAnimationTimer *self) {
  delete self;
}

//  void QAbstractAnimationTimer::updateAnimationsTime(qint64 delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractAnimationTimer20updateAnimationsTimeEx(
    QAbstractAnimationTimer *self,
    qint64 delta) {
  self->updateAnimationsTime(delta);
}

//  void QAbstractAnimationTimer::restartAnimationTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractAnimationTimer21restartAnimationTimerEv(
    QAbstractAnimationTimer *self) {
  self->restartAnimationTimer();
}

//  qsizetype QAbstractAnimationTimer::runningAnimationCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK23QAbstractAnimationTimer21runningAnimationCountEv(
    const QAbstractAnimationTimer *self) {
  return self->runningAnimationCount();
}

//  a Python function taken by a CuteQAbstractAnimationTimer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractAnimationTimer(
    QAbstractAnimationTimer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractAnimationTimer *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractAnimationTimer, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractAnimationTimer() {
  return &QAbstractAnimationTimer::staticMetaObject;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qlist.h>

//  reads the data member bool QAbstractAnimationTimer::isRegistered
extern "C" Q_DECL_EXPORT
bool ritual_get_23QAbstractAnimationTimer12isRegistered(
    QAbstractAnimationTimer *self) {
  return self->isRegistered;
}

//  writes the data member bool QAbstractAnimationTimer::isRegistered
extern "C" Q_DECL_EXPORT
void ritual_set_23QAbstractAnimationTimer12isRegistered(
    QAbstractAnimationTimer *self,
    bool value) {
  self->isRegistered = value;
}

//  reads the data member bool QAbstractAnimationTimer::isPaused
extern "C" Q_DECL_EXPORT
bool ritual_get_23QAbstractAnimationTimer8isPaused(
    QAbstractAnimationTimer *self) {
  return self->isPaused;
}

//  writes the data member bool QAbstractAnimationTimer::isPaused
extern "C" Q_DECL_EXPORT
void ritual_set_23QAbstractAnimationTimer8isPaused(
    QAbstractAnimationTimer *self,
    bool value) {
  self->isPaused = value;
}

//  reads the data member int QAbstractAnimationTimer::pauseDuration
extern "C" Q_DECL_EXPORT
int ritual_get_23QAbstractAnimationTimer13pauseDuration(
    QAbstractAnimationTimer *self) {
  return self->pauseDuration;
}

//  writes the data member int QAbstractAnimationTimer::pauseDuration
extern "C" Q_DECL_EXPORT
void ritual_set_23QAbstractAnimationTimer13pauseDuration(
    QAbstractAnimationTimer *self,
    int value) {
  self->pauseDuration = value;
}

//  QList<QAbstractAnimationTimer *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractAnimationTimer *> *ritual_list_make_QAbstractAnimationTimer_ptr() {
  return new QList<QAbstractAnimationTimer *>();
}

//  void QList<QAbstractAnimationTimer *>::append(const
//      QAbstractAnimationTimer * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractAnimationTimer_ptr(
    QList<QAbstractAnimationTimer *> *self,
    QAbstractAnimationTimer *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractAnimationTimer *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractAnimationTimer_ptr(
    const QList<QAbstractAnimationTimer *> *self) {
  return self->size();
}

//  const QAbstractAnimationTimer * &QList<QAbstractAnimationTimer
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractAnimationTimer *ritual_list_at_QAbstractAnimationTimer_ptr(
    const QList<QAbstractAnimationTimer *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractAnimationTimer *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractAnimationTimer_ptr(
    QList<QAbstractAnimationTimer *> *self) {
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

//  the QMetaType of QList<QAbstractAnimationTimer *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractAnimationTimer_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractAnimationTimer *>>());
}

//  the QMetaSequence of QList<QAbstractAnimationTimer *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractAnimationTimer_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractAnimationTimer *>>());
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
