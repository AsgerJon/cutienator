//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qpermissions_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qpermissions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>
#endif
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPermissionPlugin that Python can take functions over in. Every QPermissionPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(permissions)
typedef int (*CuteQPermissionPluginCall0)(const void *, const QPermission *, int *);
#endif  // QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
typedef void (*CuteQPermissionPluginCall1)(const void *, const QPermission *, const QPermissions::Private::PermissionCallback *, int *);
#endif  // QT_CONFIG(permissions)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPermissionPluginCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPermissionPluginCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPermissionPluginCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPermissionPluginCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPermissionPluginCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPermissionPluginCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPermissionPluginCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPermissionPlugin : public QPermissionPlugin {
public:
  using QPermissionPlugin::QPermissionPlugin;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(permissions)
    if (!std::strcmp(key, "_ZN17QPermissionPlugin15checkPermissionERK11QPermission")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
    if (!std::strcmp(key, "_ZN17QPermissionPlugin17requestPermissionERK11QPermissionRKSt8functionIFvN2Qt16PermissionStatusEEE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(permissions)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(permissions)
  //  Qt::PermissionStatus QPermissionPlugin::checkPermission(const
  //      QPermission &permission)
  Qt::PermissionStatus checkPermission(
      const QPermission &permission) override {
    if (taken[0]) {
      int handled = 0;
      CuteQPermissionPluginCall0 call = reinterpret_cast<CuteQPermissionPluginCall0>(taken[0]);
      int given = call(this, &permission, &handled);
      if (handled) return static_cast<Qt::PermissionStatus>(given);
    }
    return Qt::PermissionStatus();
  }
#endif  // QT_CONFIG(permissions)

#if QT_CONFIG(permissions)
  //  void QPermissionPlugin::requestPermission(const QPermission
  //      &permission, const QPermissions::Private::PermissionCallback
  //      &callback)
  void requestPermission(
      const QPermission &permission,
      const QPermissions::Private::PermissionCallback &callback) override {
    if (taken[1]) {
      int handled = 0;
      CuteQPermissionPluginCall1 call = reinterpret_cast<CuteQPermissionPluginCall1>(taken[1]);
      call(this, &permission, &callback, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(permissions)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQPermissionPluginCall2 call = reinterpret_cast<CuteQPermissionPluginCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQPermissionPluginCall3 call = reinterpret_cast<CuteQPermissionPluginCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQPermissionPluginCall4 call = reinterpret_cast<CuteQPermissionPluginCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQPermissionPluginCall5 call = reinterpret_cast<CuteQPermissionPluginCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQPermissionPluginCall6 call = reinterpret_cast<CuteQPermissionPluginCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQPermissionPluginCall7 call = reinterpret_cast<CuteQPermissionPluginCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQPermissionPluginCall8 call = reinterpret_cast<CuteQPermissionPluginCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QPermissionPlugin::metaObject();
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
    return QPermissionPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QPermissionPlugin::~QPermissionPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPermissionPluginD1Ev(QPermissionPlugin *self) {
  delete self;
}

//  Qt::PermissionStatus QPermissionPlugin::checkPermission(const QPermission
//      &permission)
extern "C" Q_DECL_EXPORT
Qt::PermissionStatus ritual_ZN17QPermissionPlugin15checkPermissionERK11QPermission(
    QPermissionPlugin *self,
    const QPermission *permission) {
  return self->checkPermission(*permission);
}

//  void QPermissionPlugin::requestPermission(const QPermission &permission,
//      const QPermissions::Private::PermissionCallback &callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPermissionPlugin17requestPermissionERK11QPermissionRKSt8functionIFvN2Qt16PermissionStatusEEE(
    QPermissionPlugin *self,
    const QPermission *permission,
    const QPermissions::Private::PermissionCallback *callback) {
  self->requestPermission(*permission, *callback);
}

//  a Python function taken by a CuteQPermissionPlugin, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPermissionPlugin(
    QPermissionPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPermissionPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QPermissionPlugin, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPermissionPlugin() {
  return &QPermissionPlugin::staticMetaObject;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QPermissionPlugin::QPermissionPlugin()
extern "C" Q_DECL_EXPORT
QPermissionPlugin *ritual_ZN17QPermissionPluginC1Ev() {
  return new CuteQPermissionPlugin();
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
