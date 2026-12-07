//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlextensionplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlextensionplugin.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlEngineExtensionPlugin that Python can take functions over in. Every QQmlEngineExtensionPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlEngineExtensionPluginCall0)(const void *, QQmlEngine *, const char *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlEngineExtensionPluginCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlEngineExtensionPluginCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlEngineExtensionPluginCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlEngineExtensionPluginCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlEngineExtensionPluginCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlEngineExtensionPluginCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlEngineExtensionPluginCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlEngineExtensionPlugin : public QQmlEngineExtensionPlugin {
public:
  using QQmlEngineExtensionPlugin::QQmlEngineExtensionPlugin;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN28QQmlEngineExtensionInterface16initializeEngineEP10QQmlEnginePKc")) {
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

  //  void QQmlEngineExtensionPlugin::initializeEngine(QQmlEngine *engine,
  //      const char *uri)
  void initializeEngine(QQmlEngine *engine, const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall0 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall0>(taken[0]);
      cuteCall(this, engine, uri, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlEngineExtensionPlugin::initializeEngine(engine, uri);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall1 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall1>(taken[1]);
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
      CuteQQmlEngineExtensionPluginCall2 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall3 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall4 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall5 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall6 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionPluginCall7 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionPluginCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlEngineExtensionPlugin::metaObject();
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
    return QQmlEngineExtensionPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlEngineExtensionPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQmlEngineExtensionPlugin10metaObjectEv(
    const QQmlEngineExtensionPlugin *self) {
  return self->metaObject();
}

//  void *QQmlEngineExtensionPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQmlEngineExtensionPlugin11qt_metacastEPKc(
    QQmlEngineExtensionPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlEngineExtensionPlugin::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQmlEngineExtensionPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlEngineExtensionPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlEngineExtensionPlugin::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QQmlEngineExtensionPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlEngineExtensionPlugin::tr(s, c, n));
}

//  QQmlEngineExtensionPlugin::QQmlEngineExtensionPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlEngineExtensionPlugin *ritual_ZN25QQmlEngineExtensionPluginC1EP7QObject(
    QObject *parent) {
  return new CuteQQmlEngineExtensionPlugin(parent);
}

//  QQmlEngineExtensionPlugin::~QQmlEngineExtensionPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlEngineExtensionPluginD1Ev(
    QQmlEngineExtensionPlugin *self) {
  delete self;
}

//  void QQmlEngineExtensionPlugin::initializeEngine(QQmlEngine *engine,
//      const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlEngineExtensionPlugin16initializeEngineEP10QQmlEnginePKc(
    QQmlEngineExtensionPlugin *self,
    QQmlEngine *engine,
    const char *uri) {
  self->initializeEngine(engine, uri);
}

//  QQmlEngineExtensionPlugin as the QQmlEngineExtensionInterface it is built
//      on
extern "C" Q_DECL_EXPORT
QQmlEngineExtensionInterface *ritual_cast_QQmlEngineExtensionPlugin_QQmlEngineExtensionInterface(
    QQmlEngineExtensionPlugin *self) {
  return static_cast<QQmlEngineExtensionInterface *>(self);
}

//  a Python function taken by a CuteQQmlEngineExtensionPlugin, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlEngineExtensionPlugin(
    QQmlEngineExtensionPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlEngineExtensionPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlEngineExtensionPlugin, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlEngineExtensionPlugin() {
  return &QQmlEngineExtensionPlugin::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQmlEngineExtensionPlugin::initializeEngine(QQmlEngine *engine,
//      const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QQmlEngineExtensionPlugin16initializeEngineEP10QQmlEnginePKc(
    QQmlEngineExtensionPlugin *self,
    QQmlEngine *engine,
    const char *uri) {
  self->QQmlEngineExtensionPlugin::initializeEngine(engine, uri);
}
