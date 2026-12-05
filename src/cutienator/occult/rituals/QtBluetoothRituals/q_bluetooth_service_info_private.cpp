//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothserviceinfo_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  '!defined(Q_OS_MACOS)': on macOS Qt's header includes
//  'darwin/btraii_p.h', a path of Qt's source tree that no installed Qt has,
//  so the header is broken on Qt's side there. Kept as it is when the
//  generator runs again.
//  Edited by hand on 2026-12-05: the rituals added on 2026-12-02
//  (qt_metacast, qt_metacall, attributes get and set) put under the
//  same '!defined(Q_OS_MACOS)' as the rest, for the same reason.
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if !defined(Q_OS_MACOS)
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothserviceinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothserviceinfo.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothserviceinfo.h>
#include <QtBluetooth/private/qbluetoothserviceinfo_p.h>
#include <QtCore/QUrl>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/bluetooth/qbluetoothserviceinfo.cpp, line 621, as _ZNK28QBluetoothServiceInfoPrivate18protocolDescriptorEN14QBluetoothUuid12ProtocolUuidE
inline QBluetoothServiceInfo::Sequence QBluetoothServiceInfoPrivate::protocolDescriptor(QBluetoothUuid::ProtocolUuid protocol) const
{
    if (!attributes.contains(QBluetoothServiceInfo::ProtocolDescriptorList))
        return QBluetoothServiceInfo::Sequence();

    const QBluetoothServiceInfo::Sequence sequence
            = attributes.value(QBluetoothServiceInfo::ProtocolDescriptorList).value<QBluetoothServiceInfo::Sequence>();
    for (const QVariant &v : sequence) {
        QBluetoothServiceInfo::Sequence parameters = v.value<QBluetoothServiceInfo::Sequence>();
        if (parameters.empty())
            continue;
        if (parameters.at(0).userType() == qMetaTypeId<QBluetoothUuid>()) {
            if (parameters.at(0).value<QBluetoothUuid>() == protocol)
                return parameters;
        }
    }

    return QBluetoothServiceInfo::Sequence();
}

//  from ../qtconnectivity/src/bluetooth/qbluetoothserviceinfo.cpp, line 641, as _ZNK28QBluetoothServiceInfoPrivate13serverChannelEv
inline int QBluetoothServiceInfoPrivate::serverChannel() const
{
    QBluetoothServiceInfo::Sequence parameters = protocolDescriptor(QBluetoothUuid::ProtocolUuid::Rfcomm);

    if (parameters.isEmpty())
        return -1;
    else if (parameters.size() == 1)
        return 0;
    else
        return parameters.at(1).toUInt();
}
//  -----------------------------------------------------------------------

//  A QBluetoothServiceInfoPrivate that Python can take functions over in. Every QBluetoothServiceInfoPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothServiceInfoPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothServiceInfoPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceInfoPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceInfoPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceInfoPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceInfoPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceInfoPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBluetoothServiceInfoPrivate : public QBluetoothServiceInfoPrivate {
public:
  using QBluetoothServiceInfoPrivate::QBluetoothServiceInfoPrivate;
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
      CuteQBluetoothServiceInfoPrivateCall0 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall0>(taken[0]);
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
      CuteQBluetoothServiceInfoPrivateCall1 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall1>(taken[1]);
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
      CuteQBluetoothServiceInfoPrivateCall2 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall2>(taken[2]);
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
      CuteQBluetoothServiceInfoPrivateCall3 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall3>(taken[3]);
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
      CuteQBluetoothServiceInfoPrivateCall4 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall4>(taken[4]);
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
      CuteQBluetoothServiceInfoPrivateCall5 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall5>(taken[5]);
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
      CuteQBluetoothServiceInfoPrivateCall6 call = reinterpret_cast<CuteQBluetoothServiceInfoPrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBluetoothServiceInfoPrivate::metaObject();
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
    return QBluetoothServiceInfoPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBluetoothServiceInfoPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QBluetoothServiceInfoPrivate10metaObjectEv(
    const QBluetoothServiceInfoPrivate *self) {
  return self->metaObject();
}

//  QBluetoothServiceInfo::Sequence QBluetoothServiceInfoPrivate::protocolDes
//      criptor(QBluetoothUuid::ProtocolUuid protocol) const
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Sequence *ritual_ZNK28QBluetoothServiceInfoPrivate18protocolDescriptorEN14QBluetoothUuid12ProtocolUuidE(
    const QBluetoothServiceInfoPrivate *self,
    QBluetoothUuid::ProtocolUuid protocol) {
  return new QBluetoothServiceInfo::Sequence(
      self->protocolDescriptor(
          protocol));
}

//  int QBluetoothServiceInfoPrivate::serverChannel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QBluetoothServiceInfoPrivate13serverChannelEv(
    const QBluetoothServiceInfoPrivate *self) {
  return self->serverChannel();
}

//  a Python function taken by a CuteQBluetoothServiceInfoPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBluetoothServiceInfoPrivate(
    QBluetoothServiceInfoPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBluetoothServiceInfoPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QBluetoothServiceInfoPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBluetoothServiceInfoPrivate() {
  return &QBluetoothServiceInfoPrivate::staticMetaObject;
}

#endif  // !defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(Q_OS_MACOS)
#include <QtBluetooth/qbluetoothdeviceinfo.h>
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtCore/qstring.h>

//  reads the data member QBluetoothDeviceInfo
//      QBluetoothServiceInfoPrivate::deviceInfo
extern "C" Q_DECL_EXPORT
QBluetoothDeviceInfo *ritual_get_28QBluetoothServiceInfoPrivate10deviceInfo(
    QBluetoothServiceInfoPrivate *self) {
  return &self->deviceInfo;
}

//  writes the data member QBluetoothDeviceInfo
//      QBluetoothServiceInfoPrivate::deviceInfo
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate10deviceInfo(
    QBluetoothServiceInfoPrivate *self,
    const QBluetoothDeviceInfo *value) {
  self->deviceInfo = *value;
}

#if QT_CONFIG(bluez)
//  reads the data member
//      QtBluetoothPrivate::OrgBluezProfileManager1Interface *
//      QBluetoothServiceInfoPrivate::service
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezProfileManager1Interface *ritual_get_28QBluetoothServiceInfoPrivate7service(
    QBluetoothServiceInfoPrivate *self) {
  return self->service;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member
//      QtBluetoothPrivate::OrgBluezProfileManager1Interface *
//      QBluetoothServiceInfoPrivate::service
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate7service(
    QBluetoothServiceInfoPrivate *self,
    QtBluetoothPrivate::OrgBluezProfileManager1Interface *value) {
  self->service = value;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  reads the data member quint32 QBluetoothServiceInfoPrivate::serviceRecord
extern "C" Q_DECL_EXPORT
quint32 ritual_get_28QBluetoothServiceInfoPrivate13serviceRecord(
    QBluetoothServiceInfoPrivate *self) {
  return self->serviceRecord;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member quint32
//      QBluetoothServiceInfoPrivate::serviceRecord
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate13serviceRecord(
    QBluetoothServiceInfoPrivate *self,
    quint32 value) {
  self->serviceRecord = value;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  reads the data member QBluetoothAddress
//      QBluetoothServiceInfoPrivate::currentLocalAdapter
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_28QBluetoothServiceInfoPrivate19currentLocalAdapter(
    QBluetoothServiceInfoPrivate *self) {
  return &self->currentLocalAdapter;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member QBluetoothAddress
//      QBluetoothServiceInfoPrivate::currentLocalAdapter
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate19currentLocalAdapter(
    QBluetoothServiceInfoPrivate *self,
    const QBluetoothAddress *value) {
  self->currentLocalAdapter = *value;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  reads the data member QString QBluetoothServiceInfoPrivate::profilePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QBluetoothServiceInfoPrivate11profilePath(
    QBluetoothServiceInfoPrivate *self) {
  return new QString(self->profilePath);
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member QString QBluetoothServiceInfoPrivate::profilePath
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate11profilePath(
    QBluetoothServiceInfoPrivate *self,
    const QString *value) {
  self->profilePath = *value;
}
#endif  // QT_CONFIG(bluez)

//  reads the data member bool QBluetoothServiceInfoPrivate::registered
extern "C" Q_DECL_EXPORT
bool ritual_get_28QBluetoothServiceInfoPrivate10registered(
    QBluetoothServiceInfoPrivate *self) {
  return self->registered;
}

//  writes the data member bool QBluetoothServiceInfoPrivate::registered
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate10registered(
    QBluetoothServiceInfoPrivate *self,
    bool value) {
  self->registered = value;
}

#endif  // !defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if !defined(Q_OS_MACOS)
//  void *QBluetoothServiceInfoPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QBluetoothServiceInfoPrivate11qt_metacastEPKc(
    QBluetoothServiceInfoPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBluetoothServiceInfoPrivate::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QBluetoothServiceInfoPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QBluetoothServiceInfoPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  reads the data member QMap<quint16, QVariant>
//      QBluetoothServiceInfoPrivate::attributes
extern "C" Q_DECL_EXPORT
QMap<unsigned short, QVariant> *ritual_get_28QBluetoothServiceInfoPrivate10attributes(
    QBluetoothServiceInfoPrivate *self) {
  return &self->attributes;
}

//  writes the data member QMap<quint16, QVariant>
//      QBluetoothServiceInfoPrivate::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_28QBluetoothServiceInfoPrivate10attributes(
    QBluetoothServiceInfoPrivate *self,
    const QMap<unsigned short, QVariant> *value) {
  self->attributes = *value;
}

#endif  // !defined(Q_OS_MACOS)
