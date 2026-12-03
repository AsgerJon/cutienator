//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwlhardwarelayerintegrationplugi
//  n_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwlhardwarelayerintegrationplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QtWayland::HardwareLayerIntegrationPlugin that Python can take functions over in. Every QtWayland::HardwareLayerIntegrationPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQtWayland_HardwareLayerIntegrationPluginCall0)(const void *, const QString *, const QList<QString> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtWayland_HardwareLayerIntegrationPluginCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtWayland_HardwareLayerIntegrationPluginCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWayland_HardwareLayerIntegrationPluginCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWayland_HardwareLayerIntegrationPluginCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWayland_HardwareLayerIntegrationPluginCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWayland_HardwareLayerIntegrationPluginCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWayland_HardwareLayerIntegrationPluginCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtWayland_HardwareLayerIntegrationPlugin : public QtWayland::HardwareLayerIntegrationPlugin {
public:
  using QtWayland::HardwareLayerIntegrationPlugin::HardwareLayerIntegrationPlugin;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QtWayland30HardwareLayerIntegrationPlugin6createERK7QStringRK5QListIS1_E")) {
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

  //  HardwareLayerIntegration
  //      *QtWayland::HardwareLayerIntegrationPlugin::create(const QString
  //      &key, const QStringList &paramList)
  QtWayland::HardwareLayerIntegration *create(
      const QString &key,
      const QStringList &paramList) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtWayland_HardwareLayerIntegrationPluginCall0 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &key, &paramList, &cuteHandled);
      if (cuteHandled) return static_cast<QtWayland::HardwareLayerIntegration *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQtWayland_HardwareLayerIntegrationPluginCall1 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall1>(taken[1]);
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
      CuteQtWayland_HardwareLayerIntegrationPluginCall2 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall2>(taken[2]);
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
      CuteQtWayland_HardwareLayerIntegrationPluginCall3 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall3>(taken[3]);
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
      CuteQtWayland_HardwareLayerIntegrationPluginCall4 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall4>(taken[4]);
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
      CuteQtWayland_HardwareLayerIntegrationPluginCall5 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall5>(taken[5]);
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
      CuteQtWayland_HardwareLayerIntegrationPluginCall6 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall6>(taken[6]);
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
      CuteQtWayland_HardwareLayerIntegrationPluginCall7 cuteCall = reinterpret_cast<CuteQtWayland_HardwareLayerIntegrationPluginCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QtWayland::HardwareLayerIntegrationPlugin::metaObject();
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
    return QtWayland::HardwareLayerIntegrationPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *QtWayland::HardwareLayerIntegrationPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QtWayland30HardwareLayerIntegrationPlugin10metaObjectEv(
    const QtWayland::HardwareLayerIntegrationPlugin *self) {
  return self->metaObject();
}

//  void *QtWayland::HardwareLayerIntegrationPlugin::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QtWayland30HardwareLayerIntegrationPlugin11qt_metacastEPKc(
    QtWayland::HardwareLayerIntegrationPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QtWayland::HardwareLayerIntegrationPlugin::qt_metacall(QMetaObject::C
//      all a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QtWayland30HardwareLayerIntegrationPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QtWayland::HardwareLayerIntegrationPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtWayland::HardwareLayerIntegrationPlugin::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QtWayland30HardwareLayerIntegrationPlugin2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtWayland::HardwareLayerIntegrationPlugin::tr(s, c, n));
}

//  QtWayland::HardwareLayerIntegrationPlugin::~HardwareLayerIntegrationPlugi
//      n()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtWayland30HardwareLayerIntegrationPluginD1Ev(
    QtWayland::HardwareLayerIntegrationPlugin *self) {
  delete self;
}

//  HardwareLayerIntegration
//      *QtWayland::HardwareLayerIntegrationPlugin::create(const QString
//      &key, const QStringList &paramList)
extern "C" Q_DECL_EXPORT
QtWayland::HardwareLayerIntegration *ritual_ZN9QtWayland30HardwareLayerIntegrationPlugin6createERK7QStringRK5QListIS1_E(
    QtWayland::HardwareLayerIntegrationPlugin *self,
    const QString *key,
    const QList<QString> *paramList) {
  return self->create(*key, *paramList);
}

//  a Python function taken by a
//      CuteQtWayland_HardwareLayerIntegrationPlugin, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtWayland_HardwareLayerIntegrationPlugin(
    QtWayland::HardwareLayerIntegrationPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtWayland_HardwareLayerIntegrationPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QtWayland::HardwareLayerIntegrationPlugin,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtWayland_HardwareLayerIntegrationPlugin() {
  return &QtWayland::HardwareLayerIntegrationPlugin::staticMetaObject;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  QtWayland::HardwareLayerIntegrationPlugin::HardwareLayerIntegrationPlugin
//      (QObject *parent)
extern "C" Q_DECL_EXPORT
QtWayland::HardwareLayerIntegrationPlugin *ritual_ZN9QtWayland30HardwareLayerIntegrationPluginC1EP7QObject(
    QObject *parent) {
  return new CuteQtWayland_HardwareLayerIntegrationPlugin(parent);
}

#endif  // QT_CONFIG(opengl)
