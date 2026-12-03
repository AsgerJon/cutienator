//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlabstractprofileradapter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlabstractprofileradapter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlAbstractProfilerAdapter that Python can take functions over in. Every QQmlAbstractProfilerAdapter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_debug)
typedef qint64 (*CuteQQmlAbstractProfilerAdapterCall0)(const void *, qint64, QList<QByteArray> *, int *);
#endif  // QT_CONFIG(qml_debug)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlAbstractProfilerAdapterCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlAbstractProfilerAdapterCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractProfilerAdapterCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractProfilerAdapterCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractProfilerAdapterCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractProfilerAdapterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractProfilerAdapterCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlAbstractProfilerAdapter : public QQmlAbstractProfilerAdapter {
public:
  using QQmlAbstractProfilerAdapter::QQmlAbstractProfilerAdapter;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN27QQmlAbstractProfilerAdapter12sendMessagesExR5QListI10QByteArrayE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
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
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(qml_debug)
  //  qint64 QQmlAbstractProfilerAdapter::sendMessages(qint64 until,
  //      QList<QByteArray> &messages)
  qint64 sendMessages(qint64 until, QList<QByteArray> &messages) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall0 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall0>(taken[0]);
      qint64 given = call(this, until, &messages, &handled);
      if (handled) return given;
    }
    return qint64();
  }
#endif  // QT_CONFIG(qml_debug)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall1 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall2 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall3 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall4 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall5 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall6 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlAbstractProfilerAdapterCall7 call = reinterpret_cast<CuteQQmlAbstractProfilerAdapterCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlAbstractProfilerAdapter::metaObject();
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
    return QQmlAbstractProfilerAdapter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlAbstractProfilerAdapter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QQmlAbstractProfilerAdapter10metaObjectEv(
    const QQmlAbstractProfilerAdapter *self) {
  return self->metaObject();
}

//  void *QQmlAbstractProfilerAdapter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QQmlAbstractProfilerAdapter11qt_metacastEPKc(
    QQmlAbstractProfilerAdapter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlAbstractProfilerAdapter::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QQmlAbstractProfilerAdapter11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlAbstractProfilerAdapter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlAbstractProfilerAdapter::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QQmlAbstractProfilerAdapter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlAbstractProfilerAdapter::tr(s, c, n));
}

//  QQmlAbstractProfilerAdapter::~QQmlAbstractProfilerAdapter()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapterD1Ev(
    QQmlAbstractProfilerAdapter *self) {
  delete self;
}

//  void QQmlAbstractProfilerAdapter::setService(QQmlProfilerService
//      *new_service)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter10setServiceEP19QQmlProfilerService(
    QQmlAbstractProfilerAdapter *self,
    QQmlProfilerService *new_service) {
  self->setService(new_service);
}

//  qint64 QQmlAbstractProfilerAdapter::sendMessages(qint64 until,
//      QList<QByteArray> &messages)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN27QQmlAbstractProfilerAdapter12sendMessagesExR5QListI10QByteArrayE(
    QQmlAbstractProfilerAdapter *self,
    qint64 until,
    QList<QByteArray> *messages) {
  return self->sendMessages(until, *messages);
}

//  void QQmlAbstractProfilerAdapter::startProfiling(quint64 features)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter14startProfilingEy(
    QQmlAbstractProfilerAdapter *self,
    quint64 features) {
  self->startProfiling(features);
}

//  void QQmlAbstractProfilerAdapter::stopProfiling()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter13stopProfilingEv(
    QQmlAbstractProfilerAdapter *self) {
  self->stopProfiling();
}

//  void QQmlAbstractProfilerAdapter::reportData()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter10reportDataEv(
    QQmlAbstractProfilerAdapter *self) {
  self->reportData();
}

//  void QQmlAbstractProfilerAdapter::stopWaiting()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter11stopWaitingEv(
    QQmlAbstractProfilerAdapter *self) {
  self->stopWaiting();
}

//  void QQmlAbstractProfilerAdapter::startWaiting()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter12startWaitingEv(
    QQmlAbstractProfilerAdapter *self) {
  self->startWaiting();
}

//  bool QQmlAbstractProfilerAdapter::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlAbstractProfilerAdapter9isRunningEv(
    const QQmlAbstractProfilerAdapter *self) {
  return self->isRunning();
}

//  quint64 QQmlAbstractProfilerAdapter::features() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK27QQmlAbstractProfilerAdapter8featuresEv(
    const QQmlAbstractProfilerAdapter *self) {
  return self->features();
}

//  void QQmlAbstractProfilerAdapter::synchronize(const QElapsedTimer &t)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter11synchronizeERK13QElapsedTimer(
    QQmlAbstractProfilerAdapter *self,
    const QElapsedTimer *t) {
  self->synchronize(*t);
}

//  void QQmlAbstractProfilerAdapter::profilingEnabled(quint64 features)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter16profilingEnabledEy(
    QQmlAbstractProfilerAdapter *self,
    quint64 features) {
  self->profilingEnabled(features);
}

//  void QQmlAbstractProfilerAdapter::profilingEnabledWhileWaiting(quint64
//      features)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter28profilingEnabledWhileWaitingEy(
    QQmlAbstractProfilerAdapter *self,
    quint64 features) {
  self->profilingEnabledWhileWaiting(features);
}

//  void QQmlAbstractProfilerAdapter::profilingDisabled()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter17profilingDisabledEv(
    QQmlAbstractProfilerAdapter *self) {
  self->profilingDisabled();
}

//  void QQmlAbstractProfilerAdapter::profilingDisabledWhileWaiting()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter29profilingDisabledWhileWaitingEv(
    QQmlAbstractProfilerAdapter *self) {
  self->profilingDisabledWhileWaiting();
}

//  void QQmlAbstractProfilerAdapter::dataRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter13dataRequestedEv(
    QQmlAbstractProfilerAdapter *self) {
  self->dataRequested();
}

//  void QQmlAbstractProfilerAdapter::referenceTimeKnown(const QElapsedTimer
//      &timer)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlAbstractProfilerAdapter18referenceTimeKnownERK13QElapsedTimer(
    QQmlAbstractProfilerAdapter *self,
    const QElapsedTimer *timer) {
  self->referenceTimeKnown(*timer);
}

//  QQmlAbstractProfilerAdapter as the QQmlProfilerDefinitions it is built on
extern "C" Q_DECL_EXPORT
QQmlProfilerDefinitions *ritual_cast_QQmlAbstractProfilerAdapter_QQmlProfilerDefinitions(
    QQmlAbstractProfilerAdapter *self) {
  return static_cast<QQmlProfilerDefinitions *>(self);
}

//  a Python function taken by a CuteQQmlAbstractProfilerAdapter, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlAbstractProfilerAdapter(
    QQmlAbstractProfilerAdapter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlAbstractProfilerAdapter *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlAbstractProfilerAdapter, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlAbstractProfilerAdapter() {
  return &QQmlAbstractProfilerAdapter::staticMetaObject;
}

#endif  // QT_CONFIG(qml_debug)
#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)

//  reads the data member QQmlProfilerService *
//      QQmlAbstractProfilerAdapter::service
extern "C" Q_DECL_EXPORT
QQmlProfilerService *ritual_get_27QQmlAbstractProfilerAdapter7service(
    QQmlAbstractProfilerAdapter *self) {
  return self->service;
}

//  writes the data member QQmlProfilerService *
//      QQmlAbstractProfilerAdapter::service
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlAbstractProfilerAdapter7service(
    QQmlAbstractProfilerAdapter *self,
    QQmlProfilerService *value) {
  self->service = value;
}

//  reads the data member quint64
//      QQmlAbstractProfilerAdapter::featuresEnabled
extern "C" Q_DECL_EXPORT
quint64 ritual_get_27QQmlAbstractProfilerAdapter15featuresEnabled(
    QQmlAbstractProfilerAdapter *self) {
  return self->featuresEnabled;
}

//  writes the data member quint64
//      QQmlAbstractProfilerAdapter::featuresEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlAbstractProfilerAdapter15featuresEnabled(
    QQmlAbstractProfilerAdapter *self,
    quint64 value) {
  self->featuresEnabled = value;
}

//  reads the data member bool QQmlAbstractProfilerAdapter::waiting
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQmlAbstractProfilerAdapter7waiting(
    QQmlAbstractProfilerAdapter *self) {
  return self->waiting;
}

//  writes the data member bool QQmlAbstractProfilerAdapter::waiting
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlAbstractProfilerAdapter7waiting(
    QQmlAbstractProfilerAdapter *self,
    bool value) {
  self->waiting = value;
}

//  reads the data member bool QQmlAbstractProfilerAdapter::running
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQmlAbstractProfilerAdapter7running(
    QQmlAbstractProfilerAdapter *self) {
  return self->running;
}

//  writes the data member bool QQmlAbstractProfilerAdapter::running
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlAbstractProfilerAdapter7running(
    QQmlAbstractProfilerAdapter *self,
    bool value) {
  self->running = value;
}

#endif  // QT_CONFIG(qml_debug)
#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)

//  QQmlAbstractProfilerAdapter::QQmlAbstractProfilerAdapter(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlAbstractProfilerAdapter *ritual_ZN27QQmlAbstractProfilerAdapterC1EP7QObject(
    QObject *parent) {
  return new CuteQQmlAbstractProfilerAdapter(parent);
}

#endif  // QT_CONFIG(qml_debug)
#endif  // QT_CONFIG(qml_debug)
