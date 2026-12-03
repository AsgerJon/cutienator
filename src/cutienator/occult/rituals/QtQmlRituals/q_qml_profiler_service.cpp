//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugserviceinterfaces_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmldebugserviceinterfaces_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlProfilerService that Python can take functions over in. Every QQmlProfilerService
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlProfilerServiceCall0)(const void *, QQmlAbstractProfilerAdapter *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlProfilerServiceCall1)(const void *, QQmlAbstractProfilerAdapter *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlProfilerServiceCall2)(const void *, QJSEngine *, quint64, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlProfilerServiceCall3)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlProfilerServiceCall4)(const void *, QQmlAbstractProfilerAdapter *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall5)(const void *, int, int *);
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall6)(const void *, int, int *);
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall7)(const void *, const QByteArray *, int *);
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall8)(const void *, QJSEngine *, int *);
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall9)(const void *, QJSEngine *, int *);
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall10)(const void *, QJSEngine *, int *);
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
typedef void (*CuteQQmlProfilerServiceCall11)(const void *, QJSEngine *, int *);
#endif  // QT_CONFIG(qml_debug)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlProfilerServiceCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlProfilerServiceCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerServiceCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerServiceCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerServiceCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerServiceCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlProfilerServiceCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlProfilerService : public QQmlProfilerService {
public:
  using QQmlProfilerService::QQmlProfilerService;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN19QQmlProfilerService17addGlobalProfilerEP27QQmlAbstractProfilerAdapter")) {
      taken[0] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN19QQmlProfilerService20removeGlobalProfilerEP27QQmlAbstractProfilerAdapter")) {
      taken[1] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN19QQmlProfilerService14startProfilingEP9QJSEnginey")) {
      taken[2] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN19QQmlProfilerService13stopProfilingEP9QJSEngine")) {
      taken[3] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN19QQmlProfilerService9dataReadyEP27QQmlAbstractProfilerAdapter")) {
      taken[4] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService21stateAboutToBeChangedENS_5StateE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService12stateChangedENS_5StateE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService15messageReceivedERK10QByteArray")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService20engineAboutToBeAddedEP9QJSEngine")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService22engineAboutToBeRemovedEP9QJSEngine")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService11engineAddedEP9QJSEngine")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
    if (!std::strcmp(key, "_ZN16QQmlDebugService13engineRemovedEP9QJSEngine")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_debug)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !(!QT_CONFIG(qml_debug))
  //  void
  //      QQmlProfilerService::addGlobalProfiler(QQmlAbstractProfilerAdapte
  //      r *profiler)
  void addGlobalProfiler(QQmlAbstractProfilerAdapter *profiler) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall0 call = reinterpret_cast<CuteQQmlProfilerServiceCall0>(taken[0]);
      call(this, profiler, &handled);
      if (handled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void
  //      QQmlProfilerService::removeGlobalProfiler(QQmlAbstractProfilerAda
  //      pter *profiler)
  void removeGlobalProfiler(QQmlAbstractProfilerAdapter *profiler) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall1 call = reinterpret_cast<CuteQQmlProfilerServiceCall1>(taken[1]);
      call(this, profiler, &handled);
      if (handled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlProfilerService::startProfiling(QJSEngine *engine, quint64
  //      features)
  void startProfiling(QJSEngine *engine, quint64 features) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall2 call = reinterpret_cast<CuteQQmlProfilerServiceCall2>(taken[2]);
      call(this, engine, features, &handled);
      if (handled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlProfilerService::stopProfiling(QJSEngine *engine)
  void stopProfiling(QJSEngine *engine) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall3 call = reinterpret_cast<CuteQQmlProfilerServiceCall3>(taken[3]);
      call(this, engine, &handled);
      if (handled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlProfilerService::dataReady(QQmlAbstractProfilerAdapter
  //      *profiler)
  void dataReady(QQmlAbstractProfilerAdapter *profiler) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall4 call = reinterpret_cast<CuteQQmlProfilerServiceCall4>(taken[4]);
      call(this, profiler, &handled);
      if (handled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::stateAboutToBeChanged(State a0)
  void stateAboutToBeChanged(QQmlDebugService::State a0) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall5 call = reinterpret_cast<CuteQQmlProfilerServiceCall5>(taken[5]);
      call(this, static_cast<int>(a0), &handled);
      if (handled) return;
    }
    QQmlDebugService::stateAboutToBeChanged(a0);
  }
#endif  // QT_CONFIG(qml_debug)

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::stateChanged(State a0)
  void stateChanged(QQmlDebugService::State a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall6 call = reinterpret_cast<CuteQQmlProfilerServiceCall6>(taken[6]);
      call(this, static_cast<int>(a0), &handled);
      if (handled) return;
    }
    QQmlDebugService::stateChanged(a0);
  }
#endif  // QT_CONFIG(qml_debug)

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::messageReceived(const QByteArray &a0)
  void messageReceived(const QByteArray &a0) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall7 call = reinterpret_cast<CuteQQmlProfilerServiceCall7>(taken[7]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QQmlDebugService::messageReceived(a0);
  }
#endif  // QT_CONFIG(qml_debug)

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::engineAboutToBeAdded(QJSEngine *engine)
  void engineAboutToBeAdded(QJSEngine *engine) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall8 call = reinterpret_cast<CuteQQmlProfilerServiceCall8>(taken[8]);
      call(this, engine, &handled);
      if (handled) return;
    }
    QQmlDebugService::engineAboutToBeAdded(engine);
  }
#endif  // QT_CONFIG(qml_debug)

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::engineAboutToBeRemoved(QJSEngine *engine)
  void engineAboutToBeRemoved(QJSEngine *engine) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall9 call = reinterpret_cast<CuteQQmlProfilerServiceCall9>(taken[9]);
      call(this, engine, &handled);
      if (handled) return;
    }
    QQmlDebugService::engineAboutToBeRemoved(engine);
  }
#endif  // QT_CONFIG(qml_debug)

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::engineAdded(QJSEngine *a0)
  void engineAdded(QJSEngine *a0) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall10 call = reinterpret_cast<CuteQQmlProfilerServiceCall10>(taken[10]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQmlDebugService::engineAdded(a0);
  }
#endif  // QT_CONFIG(qml_debug)

#if QT_CONFIG(qml_debug)
  //  void QQmlDebugService::engineRemoved(QJSEngine *a0)
  void engineRemoved(QJSEngine *a0) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall11 call = reinterpret_cast<CuteQQmlProfilerServiceCall11>(taken[11]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQmlDebugService::engineRemoved(a0);
  }
#endif  // QT_CONFIG(qml_debug)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall12 call = reinterpret_cast<CuteQQmlProfilerServiceCall12>(taken[12]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall13 call = reinterpret_cast<CuteQQmlProfilerServiceCall13>(taken[13]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall14 call = reinterpret_cast<CuteQQmlProfilerServiceCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall15 call = reinterpret_cast<CuteQQmlProfilerServiceCall15>(taken[15]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall16 call = reinterpret_cast<CuteQQmlProfilerServiceCall16>(taken[16]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall17 call = reinterpret_cast<CuteQQmlProfilerServiceCall17>(taken[17]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int handled = 0;
      CuteQQmlProfilerServiceCall18 call = reinterpret_cast<CuteQQmlProfilerServiceCall18>(taken[18]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlProfilerService::metaObject();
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
    return QQmlProfilerService::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlProfilerService::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQmlProfilerService10metaObjectEv(
    const QQmlProfilerService *self) {
  return self->metaObject();
}

//  void *QQmlProfilerService::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQmlProfilerService11qt_metacastEPKc(
    QQmlProfilerService *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlProfilerService::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQmlProfilerService11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlProfilerService *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlProfilerService::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQmlProfilerService2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlProfilerService::tr(s, c, n));
}

//  QQmlProfilerService::~QQmlProfilerService()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProfilerServiceD1Ev(QQmlProfilerService *self) {
  delete self;
}

//  void QQmlProfilerService::addGlobalProfiler(QQmlAbstractProfilerAdapter
//      *profiler)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProfilerService17addGlobalProfilerEP27QQmlAbstractProfilerAdapter(
    QQmlProfilerService *self,
    QQmlAbstractProfilerAdapter *profiler) {
  self->addGlobalProfiler(profiler);
}

//  void
//      QQmlProfilerService::removeGlobalProfiler(QQmlAbstractProfilerAdapter
//      *profiler)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProfilerService20removeGlobalProfilerEP27QQmlAbstractProfilerAdapter(
    QQmlProfilerService *self,
    QQmlAbstractProfilerAdapter *profiler) {
  self->removeGlobalProfiler(profiler);
}

//  void QQmlProfilerService::startProfiling(QJSEngine *engine, quint64
//      features)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProfilerService14startProfilingEP9QJSEnginey(
    QQmlProfilerService *self,
    QJSEngine *engine,
    quint64 features) {
  self->startProfiling(engine, features);
}

//  void QQmlProfilerService::stopProfiling(QJSEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProfilerService13stopProfilingEP9QJSEngine(
    QQmlProfilerService *self,
    QJSEngine *engine) {
  self->stopProfiling(engine);
}

//  void QQmlProfilerService::dataReady(QQmlAbstractProfilerAdapter
//      *profiler)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProfilerService9dataReadyEP27QQmlAbstractProfilerAdapter(
    QQmlProfilerService *self,
    QQmlAbstractProfilerAdapter *profiler) {
  self->dataReady(profiler);
}

//  QQmlProfilerService::QQmlProfilerService(float version, QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlProfilerService *ritual_ZN19QQmlProfilerServiceC1EfP7QObject(
    float version,
    QObject *parent) {
  return new CuteQQmlProfilerService(version, parent);
}

//  a Python function taken by a CuteQQmlProfilerService, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlProfilerService(
    QQmlProfilerService *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlProfilerService *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlProfilerService, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlProfilerService() {
  return &QQmlProfilerService::staticMetaObject;
}

#endif  // !(!QT_CONFIG(qml_debug))
