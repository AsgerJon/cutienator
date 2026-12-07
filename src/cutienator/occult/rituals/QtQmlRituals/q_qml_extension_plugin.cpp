//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlextensionplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlextensionplugin.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlExtensionPlugin that Python can take functions over in. Every QQmlExtensionPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlExtensionPluginCall0)(const void *, const char *, int *);
typedef void (*CuteQQmlExtensionPluginCall1)(const void *, int *);
typedef void (*CuteQQmlExtensionPluginCall2)(const void *, QQmlEngine *, const char *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlExtensionPluginCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlExtensionPluginCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlExtensionPluginCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlExtensionPluginCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlExtensionPluginCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlExtensionPluginCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlExtensionPluginCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlExtensionPlugin : public QQmlExtensionPlugin {
public:
  using QQmlExtensionPlugin::QQmlExtensionPlugin;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQmlTypesExtensionInterface13registerTypesEPKc")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQmlExtensionPlugin15unregisterTypesEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQmlExtensionInterface16initializeEngineEP10QQmlEnginePKc")) {
      taken[2] = call;
      return true;
    }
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

  //  void QQmlExtensionPlugin::registerTypes(const char *uri)
  void registerTypes(const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall0 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall0>(taken[0]);
      cuteCall(this, uri, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQmlExtensionPlugin::unregisterTypes()
  void unregisterTypes() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall1 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlExtensionPlugin::unregisterTypes();
  }

  //  void QQmlExtensionPlugin::initializeEngine(QQmlEngine *engine, const
  //      char *uri)
  void initializeEngine(QQmlEngine *engine, const char *uri) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall2 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall2>(taken[2]);
      cuteCall(this, engine, uri, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlExtensionPlugin::initializeEngine(engine, uri);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall3 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall4 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall5 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall6 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall7 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall8 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginCall9 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginCall9>(taken[9]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQmlExtensionPlugin::metaObject();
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
    return QQmlExtensionPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlExtensionPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQmlExtensionPlugin10metaObjectEv(
    const QQmlExtensionPlugin *self) {
  return self->metaObject();
}

//  void *QQmlExtensionPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQmlExtensionPlugin11qt_metacastEPKc(
    QQmlExtensionPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlExtensionPlugin::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQmlExtensionPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlExtensionPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlExtensionPlugin::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQmlExtensionPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlExtensionPlugin::tr(s, c, n));
}

//  QQmlExtensionPluginPrivate *QQmlExtensionPlugin::d_func()
extern "C" Q_DECL_EXPORT
QQmlExtensionPluginPrivate *ritual_ZN19QQmlExtensionPlugin6d_funcEv(
    QQmlExtensionPlugin *self) {
  return self->d_func();
}

//  const QQmlExtensionPluginPrivate *QQmlExtensionPlugin::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlExtensionPluginPrivate *ritual_ZNK19QQmlExtensionPlugin6d_funcEv(
    const QQmlExtensionPlugin *self) {
  return self->d_func();
}

//  QQmlExtensionPlugin::~QQmlExtensionPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlExtensionPluginD1Ev(QQmlExtensionPlugin *self) {
  delete self;
}

#if QT_DEPRECATED_SINCE(6, 3)
//  QUrl QQmlExtensionPlugin::baseUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK19QQmlExtensionPlugin7baseUrlEv(
    const QQmlExtensionPlugin *self) {
  return new QUrl(self->baseUrl());
}
#endif  // QT_DEPRECATED_SINCE(6, 3)

//  void QQmlExtensionPlugin::registerTypes(const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlExtensionPlugin13registerTypesEPKc(
    QQmlExtensionPlugin *self,
    const char *uri) {
  self->registerTypes(uri);
}

//  void QQmlExtensionPlugin::unregisterTypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlExtensionPlugin15unregisterTypesEv(
    QQmlExtensionPlugin *self) {
  self->unregisterTypes();
}

//  void QQmlExtensionPlugin::initializeEngine(QQmlEngine *engine, const char
//      *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlExtensionPlugin16initializeEngineEP10QQmlEnginePKc(
    QQmlExtensionPlugin *self,
    QQmlEngine *engine,
    const char *uri) {
  self->initializeEngine(engine, uri);
}

//  QQmlExtensionPlugin as the QQmlExtensionInterface it is built on
extern "C" Q_DECL_EXPORT
QQmlExtensionInterface *ritual_cast_QQmlExtensionPlugin_QQmlExtensionInterface(
    QQmlExtensionPlugin *self) {
  return static_cast<QQmlExtensionInterface *>(self);
}

//  a Python function taken by a CuteQQmlExtensionPlugin, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlExtensionPlugin(
    QQmlExtensionPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlExtensionPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlExtensionPlugin, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlExtensionPlugin() {
  return &QQmlExtensionPlugin::staticMetaObject;
}

//  void QQmlExtensionPlugin::unregisterTypes()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQmlExtensionPlugin15unregisterTypesEv(
    QQmlExtensionPlugin *self) {
  self->QQmlExtensionPlugin::unregisterTypes();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlExtensionPlugin::QQmlExtensionPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlExtensionPlugin *ritual_ZN19QQmlExtensionPluginC1EP7QObject(
    QObject *parent) {
  return new CuteQQmlExtensionPlugin(parent);
}

//  void QQmlExtensionPlugin::initializeEngine(QQmlEngine *engine, const char
//      *uri)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQmlExtensionPlugin16initializeEngineEP10QQmlEnginePKc(
    QQmlExtensionPlugin *self,
    QQmlEngine *engine,
    const char *uri) {
  self->QQmlExtensionPlugin::initializeEngine(engine, uri);
}
