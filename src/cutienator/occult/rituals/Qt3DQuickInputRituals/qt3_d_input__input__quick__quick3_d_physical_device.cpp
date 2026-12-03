//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickInput/6.12.0/Qt3DQuickInput/private/quick3dphysicaldevice_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <Qt3DQuickInput/6.12.0/Qt3DQuickInput/private/qt3dquickinput_global_p.h>
#include <Qt3DQuickInput/Qt3DQuickInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickInput/6.12.0/Qt3DQuickInput/private/quick3dphysicaldevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <Qt3DInput/Qt3DInput>

//  A Qt3DInput::Input::Quick::Quick3DPhysicalDevice that Python can take functions over in. Every Qt3DInput::Input::Quick::Quick3DPhysicalDevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DInput_Input_Quick_Quick3DPhysicalDevice : public Qt3DInput::Input::Quick::Quick3DPhysicalDevice {
public:
  using Qt3DInput::Input::Quick::Quick3DPhysicalDevice::Quick3DPhysicalDevice;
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall0 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall0>(taken[0]);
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall1 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall1>(taken[1]);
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall2 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall2>(taken[2]);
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall3 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall3>(taken[3]);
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall4 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall4>(taken[4]);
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall5 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall5>(taken[5]);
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
      CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall6 call = reinterpret_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDeviceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DInput::Input::Quick::Quick3DPhysicalDevice::metaObject();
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
    return Qt3DInput::Input::Quick::Quick3DPhysicalDevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *Qt3DInput::Input::Quick::Quick3DPhysicalDevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9Qt3DInput5Input5Quick21Quick3DPhysicalDevice10metaObjectEv(
    const Qt3DInput::Input::Quick::Quick3DPhysicalDevice *self) {
  return self->metaObject();
}

//  void *Qt3DInput::Input::Quick::Quick3DPhysicalDevice::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9Qt3DInput5Input5Quick21Quick3DPhysicalDevice11qt_metacastEPKc(
    Qt3DInput::Input::Quick::Quick3DPhysicalDevice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DInput::Input::Quick::Quick3DPhysicalDevice::qt_metacall(QMetaObje
//      ct::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9Qt3DInput5Input5Quick21Quick3DPhysicalDevice11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DInput::Input::Quick::Quick3DPhysicalDevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DInput::Input::Quick::Quick3DPhysicalDevice::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9Qt3DInput5Input5Quick21Quick3DPhysicalDevice2trEPKcS4_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      Qt3DInput::Input::Quick::Quick3DPhysicalDevice::tr(
          s,
          c,
          n));
}

//  Qt3DInput::Input::Quick::Quick3DPhysicalDevice::Quick3DPhysicalDevice(QOb
//      ject *parent)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::Quick::Quick3DPhysicalDevice *ritual_ZN9Qt3DInput5Input5Quick21Quick3DPhysicalDeviceC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DInput_Input_Quick_Quick3DPhysicalDevice(parent);
}

//  QAbstractPhysicalDevice
//      *Qt3DInput::Input::Quick::Quick3DPhysicalDevice::parentPhysicalDevice
//      () const
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevice *ritual_ZNK9Qt3DInput5Input5Quick21Quick3DPhysicalDevice20parentPhysicalDeviceEv(
    const Qt3DInput::Input::Quick::Quick3DPhysicalDevice *self) {
  return self->parentPhysicalDevice();
}

//  QQmlListProperty<Qt3DInput::QAxisSetting>
//      Qt3DInput::Input::Quick::Quick3DPhysicalDevice::axisSettings()
extern "C" Q_DECL_EXPORT
QQmlListProperty<Qt3DInput::QAxisSetting> *ritual_ZN9Qt3DInput5Input5Quick21Quick3DPhysicalDevice12axisSettingsEv(
    Qt3DInput::Input::Quick::Quick3DPhysicalDevice *self) {
  return new QQmlListProperty<Qt3DInput::QAxisSetting>(self->axisSettings());
}

//  a Python function taken by a
//      CuteQt3DInput_Input_Quick_Quick3DPhysicalDevice, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_Input_Quick_Quick3DPhysicalDevice(
    Qt3DInput::Input::Quick::Quick3DPhysicalDevice *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_Input_Quick_Quick3DPhysicalDevice *>(self)->take(key, call);
}

//  the method list moc wrote for
//      Qt3DInput::Input::Quick::Quick3DPhysicalDevice, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DInput_Input_Quick_Quick3DPhysicalDevice() {
  return &Qt3DInput::Input::Quick::Quick3DPhysicalDevice::staticMetaObject;
}

//  a QQmlListProperty<Qt3DInput::QAxisSetting> a ritual of
//      Qt3DInput::Input::Quick::Quick3DPhysicalDevice gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DInput_Input_Quick_Quick3DPhysicalDevice__QQmlListProperty_Qt3DInput_QAxisSetting(
    QQmlListProperty<Qt3DInput::QAxisSetting> *self) {
  delete self;
}
