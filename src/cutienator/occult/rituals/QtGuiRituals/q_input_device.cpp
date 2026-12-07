//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qinputdevice.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_list_make_const_QInputDevice_ptr,
//  ritual_cute_list_add_const_QInputDevice_ptr,
//  ritual_cute_list_size_const_QInputDevice_ptr,
//  ritual_cute_list_at_const_QInputDevice_ptr,
//  ritual_cute_list_meta_type_const_QInputDevice_ptr and
//  ritual_cute_list_meta_sequence_const_QInputDevice_ptr, written by hand
//  on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qinputdevice.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>
#include <QtGui/QInputDevice>

//  A QInputDevice that Python can take functions over in. Every QInputDevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQInputDeviceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQInputDeviceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInputDeviceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInputDeviceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInputDeviceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInputDeviceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInputDeviceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQInputDevice : public QInputDevice {
public:
  using QInputDevice::QInputDevice;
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
      CuteQInputDeviceCall0 call = reinterpret_cast<CuteQInputDeviceCall0>(taken[0]);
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
      CuteQInputDeviceCall1 call = reinterpret_cast<CuteQInputDeviceCall1>(taken[1]);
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
      CuteQInputDeviceCall2 call = reinterpret_cast<CuteQInputDeviceCall2>(taken[2]);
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
      CuteQInputDeviceCall3 call = reinterpret_cast<CuteQInputDeviceCall3>(taken[3]);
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
      CuteQInputDeviceCall4 call = reinterpret_cast<CuteQInputDeviceCall4>(taken[4]);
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
      CuteQInputDeviceCall5 call = reinterpret_cast<CuteQInputDeviceCall5>(taken[5]);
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
      CuteQInputDeviceCall6 call = reinterpret_cast<CuteQInputDeviceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QInputDevice::metaObject();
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
    return QInputDevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QInputDevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QInputDevice10metaObjectEv(
    const QInputDevice *self) {
  return self->metaObject();
}

//  void *QInputDevice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QInputDevice11qt_metacastEPKc(
    QInputDevice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QInputDevice::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QInputDevice11qt_metacallEN11QMetaObject4CallEiPPv(
    QInputDevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QInputDevice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QInputDevice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QInputDevice::tr(s, c, n));
}

//  QInputDevicePrivate *QInputDevice::d_func()
extern "C" Q_DECL_EXPORT
QInputDevicePrivate *ritual_ZN12QInputDevice6d_funcEv(QInputDevice *self) {
  return self->d_func();
}

//  const QInputDevicePrivate *QInputDevice::d_func() const
extern "C" Q_DECL_EXPORT
const QInputDevicePrivate *ritual_ZNK12QInputDevice6d_funcEv(
    const QInputDevice *self) {
  return self->d_func();
}

//  QInputDevice::QInputDevice(QObject *parent)
extern "C" Q_DECL_EXPORT
QInputDevice *ritual_ZN12QInputDeviceC1EP7QObject(QObject *parent) {
  return new CuteQInputDevice(parent);
}

//  QInputDevice::~QInputDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QInputDeviceD1Ev(QInputDevice *self) {
  delete self;
}

//  QInputDevice::QInputDevice(const QString &name, qint64 systemId,
//      DeviceType type, const QString &seatName, QObject *parent)
extern "C" Q_DECL_EXPORT
QInputDevice *ritual_ZN12QInputDeviceC1ERK7QStringxNS_10DeviceTypeES2_P7QObject(
    const QString *name,
    qint64 systemId,
    QInputDevice::DeviceType type,
    const QString *seatName,
    QObject *parent) {
  return new CuteQInputDevice(*name, systemId, type, *seatName, parent);
}

//  QString QInputDevice::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QInputDevice4nameEv(const QInputDevice *self) {
  return new QString(self->name());
}

//  DeviceType QInputDevice::type() const
extern "C" Q_DECL_EXPORT
QInputDevice::DeviceType ritual_ZNK12QInputDevice4typeEv(
    const QInputDevice *self) {
  return self->type();
}

//  Capabilities QInputDevice::capabilities() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QInputDevice12capabilitiesEv(const QInputDevice *self) {
  return static_cast<int>(self->capabilities().toInt());
}

//  bool QInputDevice::hasCapability(Capability cap) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QInputDevice13hasCapabilityENS_10CapabilityE(
    const QInputDevice *self,
    QInputDevice::Capability cap) {
  return self->hasCapability(cap);
}

//  qint64 QInputDevice::systemId() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QInputDevice8systemIdEv(const QInputDevice *self) {
  return self->systemId();
}

//  QString QInputDevice::seatName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QInputDevice8seatNameEv(const QInputDevice *self) {
  return new QString(self->seatName());
}

//  QRect QInputDevice::availableVirtualGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK12QInputDevice24availableVirtualGeometryEv(
    const QInputDevice *self) {
  return new QRect(self->availableVirtualGeometry());
}

//  QStringList QInputDevice::seatNames()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN12QInputDevice9seatNamesEv() {
  return new QList<QString>(QInputDevice::seatNames());
}

//  QList<const QInputDevice *> QInputDevice::devices()
extern "C" Q_DECL_EXPORT
QList<const QInputDevice *> *ritual_ZN12QInputDevice7devicesEv() {
  return new QList<const QInputDevice *>(QInputDevice::devices());
}

//  const QInputDevice *QInputDevice::primaryKeyboard(const QString
//      &seatName)
extern "C" Q_DECL_EXPORT
const QInputDevice *ritual_ZN12QInputDevice15primaryKeyboardERK7QString(
    const QString *seatName) {
  return QInputDevice::primaryKeyboard(*seatName);
}

//  bool QInputDevice::operator==(const QInputDevice &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QInputDeviceeqERKS_(
    const QInputDevice *self,
    const QInputDevice *other) {
  return self->operator==(*other);
}

//  void QInputDevice::availableVirtualGeometryChanged(QRect area)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QInputDevice31availableVirtualGeometryChangedE5QRect(
    QInputDevice *self,
    const QRect *area) {
  self->availableVirtualGeometryChanged(*area);
}

//  void QInputDevice::capabilitiesChanged(Capabilities capabilities)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QInputDevice19capabilitiesChangedE6QFlagsINS_10CapabilityEE(
    QInputDevice *self,
    int capabilities) {
  self->capabilitiesChanged(
      QFlags<QInputDevice::Capability>::fromInt(capabilities));
}

//  QInputDevice::QInputDevice(QInputDevicePrivate &d, QObject *parent)
extern "C" Q_DECL_EXPORT
QInputDevice *ritual_ZN12QInputDeviceC1ER19QInputDevicePrivateP7QObject(
    QInputDevicePrivate *d,
    QObject *parent) {
  return new CuteQInputDevice(*d, parent);
}

//  a Python function taken by a CuteQInputDevice, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QInputDevice(
    QInputDevice *self,
    const char *key,
    void *call) {
  return static_cast<CuteQInputDevice *>(self)->take(key, call);
}

//  the method list moc wrote for QInputDevice, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QInputDevice() {
  return &QInputDevice::staticMetaObject;
}

//  a QList<const QInputDevice *> a ritual of QInputDevice gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QInputDevice__QList_const_QInputDevice(
    QList<const QInputDevice *> *self) {
  delete self;
}

//  Written by hand on 2026-12-07: the rituals of Qt's QList<const
//  QInputDevice *>, the list 'QInputDevice::devices()' gives, for the
//  cute 'QList[QInputDevice]'. RitualGenerator's ListExpert writes none
//  for a list of addresses of objects Qt hands out as const. An element
//  crosses as the address of the device, which stays Qt's; the list is
//  removed by ritual_drop_QInputDevice__QList_const_QInputDevice above.
#include <QtCore/qmetatype.h>

//  QList<const QInputDevice *>::QList()
extern "C" Q_DECL_EXPORT
QList<const QInputDevice *> *ritual_cute_list_make_const_QInputDevice_ptr() {
  return new QList<const QInputDevice *>();
}

//  void QList<const QInputDevice *>::append(const QInputDevice *const
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_list_add_const_QInputDevice_ptr(
    QList<const QInputDevice *> *self,
    const QInputDevice *element) {
  self->append(element);
}

//  qsizetype QList<const QInputDevice *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_list_size_const_QInputDevice_ptr(
    const QList<const QInputDevice *> *self) {
  return self->size();
}

//  const QInputDevice *const &QList<const QInputDevice *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
const QInputDevice *ritual_cute_list_at_const_QInputDevice_ptr(
    const QList<const QInputDevice *> *self,
    long long index) {
  return self->at(index);
}

//  the QMetaType of QList<const QInputDevice *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_list_meta_type_const_QInputDevice_ptr() {
  return new QMetaType(
      QMetaType::fromType<QList<const QInputDevice *>>());
}

//  the QMetaSequence of QList<const QInputDevice *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_list_meta_sequence_const_QInputDevice_ptr() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<const QInputDevice *>>());
}
