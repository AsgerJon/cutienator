//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qgenericinputdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/6.12.0/Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/6.12.0/Qt3DInput/private/qgenericinputdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A Qt3DInput::QGenericInputDevice that Python can take functions over in. Every Qt3DInput::QGenericInputDevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQt3DInput_QGenericInputDeviceCall0)(const void *, int *);
typedef int (*CuteQt3DInput_QGenericInputDeviceCall1)(const void *, int *);
typedef const QList<QString> * (*CuteQt3DInput_QGenericInputDeviceCall2)(const void *, int *);
typedef const QList<QString> * (*CuteQt3DInput_QGenericInputDeviceCall3)(const void *, int *);
typedef int (*CuteQt3DInput_QGenericInputDeviceCall4)(const void *, const QString *, int *);
typedef int (*CuteQt3DInput_QGenericInputDeviceCall5)(const void *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DInput_QGenericInputDeviceCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DInput_QGenericInputDeviceCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QGenericInputDeviceCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QGenericInputDeviceCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QGenericInputDeviceCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QGenericInputDeviceCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QGenericInputDeviceCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DInput_QGenericInputDevice : public Qt3DInput::QGenericInputDevice {
public:
  using Qt3DInput::QGenericInputDevice::QGenericInputDevice;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK9Qt3DInput23QAbstractPhysicalDevice9axisCountEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9Qt3DInput23QAbstractPhysicalDevice11buttonCountEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9Qt3DInput23QAbstractPhysicalDevice9axisNamesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9Qt3DInput23QAbstractPhysicalDevice11buttonNamesEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9Qt3DInput23QAbstractPhysicalDevice14axisIdentifierERK7QString")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9Qt3DInput23QAbstractPhysicalDevice16buttonIdentifierERK7QString")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  int Qt3DInput::QAbstractPhysicalDevice::axisCount() const
  int axisCount() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall0 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Qt3DInput::QAbstractPhysicalDevice::axisCount();
  }

  //  int Qt3DInput::QAbstractPhysicalDevice::buttonCount() const
  int buttonCount() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall1 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Qt3DInput::QAbstractPhysicalDevice::buttonCount();
  }

  //  QStringList Qt3DInput::QAbstractPhysicalDevice::axisNames() const
  QStringList axisNames() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall2 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall2>(taken[2]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DInput::QAbstractPhysicalDevice::axisNames();
  }

  //  QStringList Qt3DInput::QAbstractPhysicalDevice::buttonNames() const
  QStringList buttonNames() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall3 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall3>(taken[3]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DInput::QAbstractPhysicalDevice::buttonNames();
  }

  //  int Qt3DInput::QAbstractPhysicalDevice::axisIdentifier(const QString
  //      &name) const
  int axisIdentifier(const QString &name) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall4 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Qt3DInput::QAbstractPhysicalDevice::axisIdentifier(name);
  }

  //  int Qt3DInput::QAbstractPhysicalDevice::buttonIdentifier(const
  //      QString &name) const
  int buttonIdentifier(const QString &name) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall5 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Qt3DInput::QAbstractPhysicalDevice::buttonIdentifier(name);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall6 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall7 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall8 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall9 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall10 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall11 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQt3DInput_QGenericInputDeviceCall12 cuteCall = reinterpret_cast<CuteQt3DInput_QGenericInputDeviceCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DInput::QGenericInputDevice::metaObject();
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
    return Qt3DInput::QGenericInputDevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DInput::QGenericInputDevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9Qt3DInput19QGenericInputDevice10metaObjectEv(
    const Qt3DInput::QGenericInputDevice *self) {
  return self->metaObject();
}

//  void *Qt3DInput::QGenericInputDevice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9Qt3DInput19QGenericInputDevice11qt_metacastEPKc(
    Qt3DInput::QGenericInputDevice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DInput::QGenericInputDevice::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9Qt3DInput19QGenericInputDevice11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DInput::QGenericInputDevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DInput::QGenericInputDevice::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9Qt3DInput19QGenericInputDevice2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DInput::QGenericInputDevice::tr(s, c, n));
}

//  Qt3DInput::QGenericInputDevice::QGenericInputDevice(Qt3DCore::QNode
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DInput::QGenericInputDevice *ritual_ZN9Qt3DInput19QGenericInputDeviceC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DInput_QGenericInputDevice(parent);
}

//  QVariantMap Qt3DInput::QGenericInputDevice::axesMap() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK9Qt3DInput19QGenericInputDevice7axesMapEv(
    const Qt3DInput::QGenericInputDevice *self) {
  return new QMap<QString, QVariant>(self->axesMap());
}

//  void Qt3DInput::QGenericInputDevice::setAxesMap(const QVariantMap
//      &axesMap)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput19QGenericInputDevice10setAxesMapERK4QMapI7QString8QVariantE(
    Qt3DInput::QGenericInputDevice *self,
    const QMap<QString, QVariant> *axesMap) {
  self->setAxesMap(*axesMap);
}

//  QVariantMap Qt3DInput::QGenericInputDevice::buttonsMap() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK9Qt3DInput19QGenericInputDevice10buttonsMapEv(
    const Qt3DInput::QGenericInputDevice *self) {
  return new QMap<QString, QVariant>(self->buttonsMap());
}

//  void Qt3DInput::QGenericInputDevice::setButtonsMap(const QVariantMap
//      &buttonsMap)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput19QGenericInputDevice13setButtonsMapERK4QMapI7QString8QVariantE(
    Qt3DInput::QGenericInputDevice *self,
    const QMap<QString, QVariant> *buttonsMap) {
  self->setButtonsMap(*buttonsMap);
}

//  void Qt3DInput::QGenericInputDevice::axesMapChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput19QGenericInputDevice14axesMapChangedEv(
    Qt3DInput::QGenericInputDevice *self) {
  self->axesMapChanged();
}

//  void Qt3DInput::QGenericInputDevice::buttonsMapChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput19QGenericInputDevice17buttonsMapChangedEv(
    Qt3DInput::QGenericInputDevice *self) {
  self->buttonsMapChanged();
}

//  a Python function taken by a CuteQt3DInput_QGenericInputDevice, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QGenericInputDevice(
    Qt3DInput::QGenericInputDevice *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QGenericInputDevice *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DInput::QGenericInputDevice, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DInput_QGenericInputDevice() {
  return &Qt3DInput::QGenericInputDevice::staticMetaObject;
}
