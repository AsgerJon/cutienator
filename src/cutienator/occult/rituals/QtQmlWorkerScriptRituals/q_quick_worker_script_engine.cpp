//  Written by dev_tooling.RitualGenerator from the records of QtQmlWorkerScr
//  ipt/6.12.0/QtQmlWorkerScript/private/qquickworkerscript_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qtqmlworkerscriptglobal_p.h>
#include <QtQmlWorkerScript/QtQmlWorkerScript>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qquickworkerscript_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickWorkerScriptEngine that Python can take functions over in. Every QQuickWorkerScriptEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickWorkerScriptEngineCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWorkerScriptEngineCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWorkerScriptEngineCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickWorkerScriptEngine : public QQuickWorkerScriptEngine {
public:
  using QQuickWorkerScriptEngine::QQuickWorkerScriptEngine;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QThread3runEv")) {
      taken[0] = call;
      return true;
    }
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

  //  void QQuickWorkerScriptEngine::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall0 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickWorkerScriptEngine::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QThread::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall1 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QThread::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall2 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall2>(taken[2]);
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
      CuteQQuickWorkerScriptEngineCall3 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall3>(taken[3]);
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
      CuteQQuickWorkerScriptEngineCall4 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall4>(taken[4]);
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
      CuteQQuickWorkerScriptEngineCall5 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall5>(taken[5]);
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
      CuteQQuickWorkerScriptEngineCall6 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall6>(taken[6]);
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
      CuteQQuickWorkerScriptEngineCall7 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)
};

//  const QMetaObject *QQuickWorkerScriptEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuickWorkerScriptEngine10metaObjectEv(
    const QQuickWorkerScriptEngine *self) {
  return self->metaObject();
}

//  void *QQuickWorkerScriptEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuickWorkerScriptEngine11qt_metacastEPKc(
    QQuickWorkerScriptEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickWorkerScriptEngine::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuickWorkerScriptEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWorkerScriptEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickWorkerScriptEngine::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickWorkerScriptEngine3runEv(
    QQuickWorkerScriptEngine *self) {
  self->run();
}

//  a Python function taken by a CuteQQuickWorkerScriptEngine, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWorkerScriptEngine(
    QQuickWorkerScriptEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWorkerScriptEngine *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickWorkerScriptEnginePrivate *
//      QQuickWorkerScriptEngine::d
extern "C" Q_DECL_EXPORT
QQuickWorkerScriptEnginePrivate *ritual_get_24QQuickWorkerScriptEngine1d(
    QQuickWorkerScriptEngine *self) {
  return self->d;
}

//  writes the data member QQuickWorkerScriptEnginePrivate *
//      QQuickWorkerScriptEngine::d
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickWorkerScriptEngine1d(
    QQuickWorkerScriptEngine *self,
    QQuickWorkerScriptEnginePrivate *value) {
  self->d = value;
}
