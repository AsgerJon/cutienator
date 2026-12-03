//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qleadvertiser_bluezdbus_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
#if QT_CONFIG(bluez)
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/qleadvertiser_bluezdbus_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QLeDBusAdvertiser that Python can take functions over in. Every QLeDBusAdvertiser
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLeDBusAdvertiserCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLeDBusAdvertiserCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLeDBusAdvertiserCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLeDBusAdvertiserCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLeDBusAdvertiserCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLeDBusAdvertiserCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLeDBusAdvertiserCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLeDBusAdvertiser : public QLeDBusAdvertiser {
public:
  using QLeDBusAdvertiser::QLeDBusAdvertiser;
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
      CuteQLeDBusAdvertiserCall0 call = reinterpret_cast<CuteQLeDBusAdvertiserCall0>(taken[0]);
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
      CuteQLeDBusAdvertiserCall1 call = reinterpret_cast<CuteQLeDBusAdvertiserCall1>(taken[1]);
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
      CuteQLeDBusAdvertiserCall2 call = reinterpret_cast<CuteQLeDBusAdvertiserCall2>(taken[2]);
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
      CuteQLeDBusAdvertiserCall3 call = reinterpret_cast<CuteQLeDBusAdvertiserCall3>(taken[3]);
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
      CuteQLeDBusAdvertiserCall4 call = reinterpret_cast<CuteQLeDBusAdvertiserCall4>(taken[4]);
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
      CuteQLeDBusAdvertiserCall5 call = reinterpret_cast<CuteQLeDBusAdvertiserCall5>(taken[5]);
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
      CuteQLeDBusAdvertiserCall6 call = reinterpret_cast<CuteQLeDBusAdvertiserCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QLeDBusAdvertiser::metaObject();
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
    return QLeDBusAdvertiser::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLeDBusAdvertiser::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QLeDBusAdvertiser10metaObjectEv(
    const QLeDBusAdvertiser *self) {
  return self->metaObject();
}

//  void *QLeDBusAdvertiser::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QLeDBusAdvertiser11qt_metacastEPKc(
    QLeDBusAdvertiser *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLeDBusAdvertiser::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QLeDBusAdvertiser11qt_metacallEN11QMetaObject4CallEiPPv(
    QLeDBusAdvertiser *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QLeDBusAdvertiser::~QLeDBusAdvertiser()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QLeDBusAdvertiserD1Ev(QLeDBusAdvertiser *self) {
  delete self;
}

//  void QLeDBusAdvertiser::Release()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QLeDBusAdvertiser7ReleaseEv(QLeDBusAdvertiser *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QLeDBusAdvertiser")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "Release()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "Release()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QLeDBusAdvertiser::errorOccurred()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QLeDBusAdvertiser13errorOccurredEv(QLeDBusAdvertiser *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QLeDBusAdvertiser")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "errorOccurred()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "errorOccurred()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQLeDBusAdvertiser, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLeDBusAdvertiser(
    QLeDBusAdvertiser *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLeDBusAdvertiser *>(self)->take(key, call);
}

//  the method list moc wrote for QLeDBusAdvertiser, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLeDBusAdvertiser() {
  return &QLeDBusAdvertiser::staticMetaObject;
}

#endif  // QT_CONFIG(bluez)
#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
#if QT_CONFIG(bluez)
#include <QtBluetooth/qlowenergyadvertisingparameters.h>
#include <QtBluetooth/qlowenergyadvertisingdata.h>
#include <QtCore/qstring.h>

//  reads the data member const QLowEnergyAdvertisingParameters
//      QLeDBusAdvertiser::m_advParams
extern "C" Q_DECL_EXPORT
QLowEnergyAdvertisingParameters *ritual_get_17QLeDBusAdvertiser11m_advParams(
    QLeDBusAdvertiser *self) {
  return new QLowEnergyAdvertisingParameters(self->m_advParams);
}

//  reads the data member QLowEnergyAdvertisingData
//      QLeDBusAdvertiser::m_advData
extern "C" Q_DECL_EXPORT
QLowEnergyAdvertisingData *ritual_get_17QLeDBusAdvertiser9m_advData(
    QLeDBusAdvertiser *self) {
  return &self->m_advData;
}

//  writes the data member QLowEnergyAdvertisingData
//      QLeDBusAdvertiser::m_advData
extern "C" Q_DECL_EXPORT
void ritual_set_17QLeDBusAdvertiser9m_advData(
    QLeDBusAdvertiser *self,
    const QLowEnergyAdvertisingData *value) {
  self->m_advData = *value;
}

//  reads the data member const QString QLeDBusAdvertiser::m_advObjectPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QLeDBusAdvertiser15m_advObjectPath(
    QLeDBusAdvertiser *self) {
  return new QString(self->m_advObjectPath);
}

//  reads the data member QtBluetoothPrivate::OrgBluezLEAdvertisement1Adaptor
//      *const QLeDBusAdvertiser::m_advDataDBus
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezLEAdvertisement1Adaptor *ritual_get_17QLeDBusAdvertiser13m_advDataDBus(
    QLeDBusAdvertiser *self) {
  return self->m_advDataDBus;
}

//  reads the data member
//      QtBluetoothPrivate::OrgBluezLEAdvertisingManager1Interface *const
//      QLeDBusAdvertiser::m_advManager
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezLEAdvertisingManager1Interface *ritual_get_17QLeDBusAdvertiser12m_advManager(
    QLeDBusAdvertiser *self) {
  return self->m_advManager;
}

//  reads the data member bool QLeDBusAdvertiser::m_advertising
extern "C" Q_DECL_EXPORT
bool ritual_get_17QLeDBusAdvertiser13m_advertising(QLeDBusAdvertiser *self) {
  return self->m_advertising;
}

//  writes the data member bool QLeDBusAdvertiser::m_advertising
extern "C" Q_DECL_EXPORT
void ritual_set_17QLeDBusAdvertiser13m_advertising(
    QLeDBusAdvertiser *self,
    bool value) {
  self->m_advertising = value;
}

#endif  // QT_CONFIG(bluez)
#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
