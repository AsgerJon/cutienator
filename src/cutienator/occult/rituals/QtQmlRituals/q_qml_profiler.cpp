//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 5. Kept
//  as it is when the generator runs again.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QQmlProfiler that Python can take functions over in. Every QQmlProfiler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlProfilerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlProfilerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlProfiler : public QQmlProfiler {
public:
  using QQmlProfiler::QQmlProfiler;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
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
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlProfilerCall0 call = reinterpret_cast<CuteQQmlProfilerCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlProfilerCall1 call = reinterpret_cast<CuteQQmlProfilerCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlProfilerCall2 call = reinterpret_cast<CuteQQmlProfilerCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlProfilerCall3 call = reinterpret_cast<CuteQQmlProfilerCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlProfilerCall4 call = reinterpret_cast<CuteQQmlProfilerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlProfilerCall5 call = reinterpret_cast<CuteQQmlProfilerCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlProfilerCall6 call = reinterpret_cast<CuteQQmlProfilerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlProfiler::metaObject();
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
    return QQmlProfiler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlProfiler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QQmlProfiler10metaObjectEv(
    const QQmlProfiler *self) {
  return self->metaObject();
}

//  void *QQmlProfiler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QQmlProfiler11qt_metacastEPKc(
    QQmlProfiler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlProfiler::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QQmlProfiler11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlProfiler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlProfiler::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QQmlProfiler2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlProfiler::tr(s, c, n));
}

//  void QQmlProfiler::startBinding(QV4::Function *function)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler12startBindingEPN3QV48FunctionE(
    QQmlProfiler *self,
    QV4::Function *function) {
  self->startBinding(function);
}

//  void QQmlProfiler::startCompiling(QQmlDataBlob *blob)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler14startCompilingEP12QQmlDataBlob(
    QQmlProfiler *self,
    QQmlDataBlob *blob) {
  self->startCompiling(blob);
}

//  void QQmlProfiler::startHandlingSignal(QQmlBoundSignalExpression
//      *expression)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler19startHandlingSignalEP25QQmlBoundSignalExpression(
    QQmlProfiler *self,
    QQmlBoundSignalExpression *expression) {
  self->startHandlingSignal(expression);
}

//  void QQmlProfiler::startCreating(const QV4::CompiledData::Object *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler13startCreatingEPKN3QV412CompiledData6ObjectE(
    QQmlProfiler *self,
    const QV4::CompiledData::Object *obj) {
  self->startCreating(obj);
}

//  void QQmlProfiler::updateCreating(const QV4::CompiledData::Object *obj,
//      QV4::ExecutableCompilationUnit *ref, const QUrl &url, const QString
//      &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler14updateCreatingEPKN3QV412CompiledData6ObjectEPNS0_25ExecutableCompilationUnitERK4QUrlRK7QString(
    QQmlProfiler *self,
    const QV4::CompiledData::Object *obj,
    QV4::ExecutableCompilationUnit *ref,
    const QUrl *url,
    const QString *type) {
  self->updateCreating(obj, ref, *url, *type);
}

//  QQmlProfiler::QQmlProfiler()
extern "C" Q_DECL_EXPORT
QQmlProfiler *ritual_ZN12QQmlProfilerC1Ev() {
  return new CuteQQmlProfiler();
}

//  void QQmlProfiler::startProfiling(quint64 features)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler14startProfilingEy(
    QQmlProfiler *self,
    quint64 features) {
  self->startProfiling(features);
}

//  void QQmlProfiler::stopProfiling()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler13stopProfilingEv(QQmlProfiler *self) {
  self->stopProfiling();
}

//  void QQmlProfiler::reportData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler10reportDataEv(QQmlProfiler *self) {
  self->reportData();
}

//  void QQmlProfiler::setTimer(const QElapsedTimer &timer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler8setTimerERK13QElapsedTimer(
    QQmlProfiler *self,
    const QElapsedTimer *timer) {
  self->setTimer(*timer);
}

//  void QQmlProfiler::dataReady(const QList<QQmlProfilerData> &a0, const
//      QQmlProfiler::LocationHash &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler9dataReadyERK5QListI16QQmlProfilerDataERK5QHashIyNS_8LocationEE(
    QQmlProfiler *self,
    const QList<QQmlProfilerData> *a0,
    const QQmlProfiler::LocationHash *a1) {
  self->dataReady(*a0, *a1);
}

//  QQmlProfiler as the QQmlProfilerDefinitions it is built on
extern "C" Q_DECL_EXPORT
QQmlProfilerDefinitions *ritual_cast_QQmlProfiler_QQmlProfilerDefinitions(
    QQmlProfiler *self) {
  return static_cast<QQmlProfilerDefinitions *>(self);
}

//  a Python function taken by a CuteQQmlProfiler, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlProfiler(
    QQmlProfiler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlProfiler *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlProfiler, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlProfiler() {
  return &QQmlProfiler::staticMetaObject;
}

//  void QQmlProfiler::endRange<QQmlProfilerDefinitions::Compiling>()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler8endRangeILN23QQmlProfilerDefinitions9RangeTypeE1EEEvv(
    QQmlProfiler *self) {
  self->endRange<QQmlProfilerDefinitions::Compiling>();
}

//  void QQmlProfiler::endRange<QQmlProfilerDefinitions::Creating>()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler8endRangeILN23QQmlProfilerDefinitions9RangeTypeE2EEEvv(
    QQmlProfiler *self) {
  self->endRange<QQmlProfilerDefinitions::Creating>();
}

//  void QQmlProfiler::endRange<QQmlProfilerDefinitions::Binding>()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler8endRangeILN23QQmlProfilerDefinitions9RangeTypeE3EEEvv(
    QQmlProfiler *self) {
  self->endRange<QQmlProfilerDefinitions::Binding>();
}

//  void QQmlProfiler::endRange<QQmlProfilerDefinitions::HandlingSignal>()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler8endRangeILN23QQmlProfilerDefinitions9RangeTypeE4EEEvv(
    QQmlProfiler *self) {
  self->endRange<QQmlProfilerDefinitions::HandlingSignal>();
}

//  static quintptr QQmlProfiler::id<QObject>(const QObject *pointer)
extern "C" Q_DECL_EXPORT
long long ritual_ZN12QQmlProfiler2idI7QObjectEEyPKT_(
    const QObject *pointer) {
  return static_cast<long long>(QQmlProfiler::id<QObject>(pointer));
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  reads the data member quint64 QQmlProfiler::featuresEnabled
extern "C" Q_DECL_EXPORT
quint64 ritual_get_12QQmlProfiler15featuresEnabled(QQmlProfiler *self) {
  return self->featuresEnabled;
}

//  writes the data member quint64 QQmlProfiler::featuresEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlProfiler15featuresEnabled(
    QQmlProfiler *self,
    quint64 value) {
  self->featuresEnabled = value;
}

//  reads the data member QElapsedTimer QQmlProfiler::m_timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_12QQmlProfiler7m_timer(QQmlProfiler *self) {
  return &self->m_timer;
}

//  writes the data member QElapsedTimer QQmlProfiler::m_timer
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlProfiler7m_timer(
    QQmlProfiler *self,
    const QElapsedTimer *value) {
  self->m_timer = *value;
}

//  reads the data member QList<QQmlProfilerData> QQmlProfiler::m_data
extern "C" Q_DECL_EXPORT
QList<QQmlProfilerData> *ritual_get_12QQmlProfiler6m_data(
    QQmlProfiler *self) {
  return &self->m_data;
}

//  writes the data member QList<QQmlProfilerData> QQmlProfiler::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlProfiler6m_data(
    QQmlProfiler *self,
    const QList<QQmlProfilerData> *value) {
  self->m_data = *value;
}

#endif  // !(!QT_CONFIG(qml_debug))
