//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpointingdevice.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtGui/qpointingdevice.h>
#include <QtCore/qstring.h>
#include <QtGui/qeventpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  A QPointingDevice that Python can take functions over in. Every QPointingDevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPointingDeviceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPointingDeviceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPointingDeviceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPointingDeviceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPointingDeviceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPointingDeviceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPointingDeviceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPointingDevice : public QPointingDevice {
public:
  using QPointingDevice::QPointingDevice;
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
      int cuteHandled = 0;
      CuteQPointingDeviceCall0 cuteCall = reinterpret_cast<CuteQPointingDeviceCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPointingDeviceCall1 cuteCall = reinterpret_cast<CuteQPointingDeviceCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPointingDeviceCall2 cuteCall = reinterpret_cast<CuteQPointingDeviceCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPointingDeviceCall3 cuteCall = reinterpret_cast<CuteQPointingDeviceCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPointingDeviceCall4 cuteCall = reinterpret_cast<CuteQPointingDeviceCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPointingDeviceCall5 cuteCall = reinterpret_cast<CuteQPointingDeviceCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPointingDeviceCall6 cuteCall = reinterpret_cast<CuteQPointingDeviceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QPointingDevice::metaObject();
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
    return QPointingDevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPointingDevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QPointingDevice10metaObjectEv(
    const QPointingDevice *self) {
  return self->metaObject();
}

//  void *QPointingDevice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QPointingDevice11qt_metacastEPKc(
    QPointingDevice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPointingDevice::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QPointingDevice11qt_metacallEN11QMetaObject4CallEiPPv(
    QPointingDevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPointingDevice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QPointingDevice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPointingDevice::tr(s, c, n));
}

//  QPointingDevice::QPointingDevice(QObject *parent)
extern "C" Q_DECL_EXPORT
QPointingDevice *ritual_ZN15QPointingDeviceC1EP7QObject(QObject *parent) {
  return new CuteQPointingDevice(parent);
}

//  QPointingDevice::~QPointingDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPointingDeviceD1Ev(QPointingDevice *self) {
  delete self;
}

//  QPointingDevice::QPointingDevice(const QString &name, qint64 systemId,
//      QInputDevice::DeviceType devType, PointerType pType, Capabilities
//      caps, int maxPoints, int buttonCount, const QString &seatName,
//      QPointingDeviceUniqueId uniqueId, QObject *parent)
extern "C" Q_DECL_EXPORT
QPointingDevice *ritual_ZN15QPointingDeviceC1ERK7QStringxN12QInputDevice10DeviceTypeENS_11PointerTypeE6QFlagsINS3_10CapabilityEEiiS2_23QPointingDeviceUniqueIdP7QObject(
    const QString *name,
    qint64 systemId,
    QInputDevice::DeviceType devType,
    QPointingDevice::PointerType pType,
    int caps,
    int maxPoints,
    int buttonCount,
    const QString *seatName,
    const QPointingDeviceUniqueId *uniqueId,
    QObject *parent) {
  return new CuteQPointingDevice(
      *name,
      systemId,
      devType,
      pType,
      QFlags<QInputDevice::Capability>::fromInt(caps),
      maxPoints,
      buttonCount,
      *seatName,
      *uniqueId,
      parent);
}

#if QT_DEPRECATED_SINCE(6, 0)
//  void QPointingDevice::setType(DeviceType devType)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPointingDevice7setTypeEN12QInputDevice10DeviceTypeE(
    QPointingDevice *self,
    QInputDevice::DeviceType devType) {
  self->setType(devType);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  void QPointingDevice::setCapabilities(QInputDevice::Capabilities caps)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPointingDevice15setCapabilitiesE6QFlagsIN12QInputDevice10CapabilityEE(
    QPointingDevice *self,
    int caps) {
  self->setCapabilities(QFlags<QInputDevice::Capability>::fromInt(caps));
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  void QPointingDevice::setMaximumTouchPoints(int c)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPointingDevice21setMaximumTouchPointsEi(
    QPointingDevice *self,
    int c) {
  self->setMaximumTouchPoints(c);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  PointerType QPointingDevice::pointerType() const
extern "C" Q_DECL_EXPORT
QPointingDevice::PointerType ritual_ZNK15QPointingDevice11pointerTypeEv(
    const QPointingDevice *self) {
  return self->pointerType();
}

//  int QPointingDevice::maximumPoints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPointingDevice13maximumPointsEv(
    const QPointingDevice *self) {
  return self->maximumPoints();
}

//  int QPointingDevice::buttonCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPointingDevice11buttonCountEv(const QPointingDevice *self) {
  return self->buttonCount();
}

//  QPointingDeviceUniqueId QPointingDevice::uniqueId() const
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_ZNK15QPointingDevice8uniqueIdEv(
    const QPointingDevice *self) {
  return new QPointingDeviceUniqueId(self->uniqueId());
}

//  const QPointingDevice *QPointingDevice::primaryPointingDevice(const
//      QString &seatName)
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_ZN15QPointingDevice21primaryPointingDeviceERK7QString(
    const QString *seatName) {
  return QPointingDevice::primaryPointingDevice(*seatName);
}

//  bool QPointingDevice::operator==(const QPointingDevice &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QPointingDeviceeqERKS_(
    const QPointingDevice *self,
    const QPointingDevice *other) {
  return self->operator==(*other);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  void QPointingDevice::grabChanged(QObject *grabber, GrabTransition
//      transition, const QPointerEvent *event, const QEventPoint &point)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QPointingDevice11grabChangedEP7QObjectNS_14GrabTransitionEPK13QPointerEventRK11QEventPoint(
    const QPointingDevice *self,
    QObject *grabber,
    QPointingDevice::GrabTransition transition,
    const QPointerEvent *event,
    const QEventPoint *point) {
  self->grabChanged(grabber, transition, event, *point);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  a Python function taken by a CuteQPointingDevice, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPointingDevice(
    QPointingDevice *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPointingDevice *>(self)->take(key, call);
}

//  the method list moc wrote for QPointingDevice, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPointingDevice() {
  return &QPointingDevice::staticMetaObject;
}

//  An address of a QPointingDevice and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQPointingDevice {
  QPointingDevice *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQPointingDevice &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QPointingDevice() {
  return new QMetaType(QMetaType::fromType<CuteSaidQPointingDevice>());
}
