//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothsocketbase_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: moc's output for
//  'QBluetoothSocketBasePrivate' is pasted in, cut from what the moc of Qt
//  6.12.0 writes for its header: Qt's library keeps it to itself; added are
//  1 rituals that lean on what moc writes for a class of the part Qt keeps
//  to itself, whose ritual file carries moc's output, drafted by a copy of
//  the generator that lets those names through. A copy of a meta-object is a
//  second one: 'qobject_cast' between it and Qt's own does not match. Kept
//  as it is when the generator runs again.
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/qbluetoothsocket.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qbluetoothsocketbase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtBluetooth/qbluetoothserviceinfo.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtBluetooth/private/qbluetoothsocketbase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtBluetooth__QBluetoothSocketBasePrivate.cpp, line 1, as moc:QBluetoothSocketBasePrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QBluetoothSocketBasePrivate::qt_create_metaobjectdata<qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QBluetoothSocketBasePrivate"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QBluetoothSocketBasePrivate, qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QBluetoothSocketBasePrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t>.metaTypes,
    nullptr
} };

void QBluetoothSocketBasePrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QBluetoothSocketBasePrivate *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QBluetoothSocketBasePrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QBluetoothSocketBasePrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN27QBluetoothSocketBasePrivateE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QBluetoothSocketBasePrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtconnectivity/src/bluetooth/qbluetoothsocketbase.cpp, line 13, as _ZN27QBluetoothSocketBasePrivateD0Ev
inline QBluetoothSocketBasePrivate::~QBluetoothSocketBasePrivate()
{

}
//  -----------------------------------------------------------------------

//  A QBluetoothSocketBasePrivate that Python can take functions over in. Every QBluetoothSocketBasePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQBluetoothSocketBasePrivateCall0)(const void *, int, int *);
typedef QString * (*CuteQBluetoothSocketBasePrivateCall1)(const void *, int *);
typedef const QBluetoothAddress * (*CuteQBluetoothSocketBasePrivateCall2)(const void *, int *);
typedef quint16 (*CuteQBluetoothSocketBasePrivateCall3)(const void *, int *);
typedef QString * (*CuteQBluetoothSocketBasePrivateCall4)(const void *, int *);
typedef const QBluetoothAddress * (*CuteQBluetoothSocketBasePrivateCall5)(const void *, int *);
typedef quint16 (*CuteQBluetoothSocketBasePrivateCall6)(const void *, int *);
typedef void (*CuteQBluetoothSocketBasePrivateCall7)(const void *, int *);
typedef void (*CuteQBluetoothSocketBasePrivateCall8)(const void *, int *);
typedef qint64 (*CuteQBluetoothSocketBasePrivateCall9)(const void *, const char *, qint64, int *);
typedef qint64 (*CuteQBluetoothSocketBasePrivateCall10)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQBluetoothSocketBasePrivateCall11)(const void *, int *);
typedef bool (*CuteQBluetoothSocketBasePrivateCall12)(const void *, int *);
typedef qint64 (*CuteQBluetoothSocketBasePrivateCall13)(const void *, int *);
typedef bool (*CuteQBluetoothSocketBasePrivateCall14)(const void *, int, int, int, int, int *);
#if !(defined(QT_ANDROID_BLUETOOTH))
typedef void (*CuteQBluetoothSocketBasePrivateCall15)(const void *, const QBluetoothAddress *, quint16, int, int *);
#endif  // !(defined(QT_ANDROID_BLUETOOTH))
typedef void (*CuteQBluetoothSocketBasePrivateCall16)(const void *, const QBluetoothServiceInfo *, int, int *);
typedef void (*CuteQBluetoothSocketBasePrivateCall17)(const void *, const QBluetoothAddress *, const QBluetoothUuid *, int, int *);
typedef void (*CuteQBluetoothSocketBasePrivateCall18)(const void *, const QBluetoothAddress *, quint16, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothSocketBasePrivateCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothSocketBasePrivateCall20)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothSocketBasePrivateCall21)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothSocketBasePrivateCall22)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothSocketBasePrivateCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothSocketBasePrivateCall24)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothSocketBasePrivateCall25)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBluetoothSocketBasePrivate : public QBluetoothSocketBasePrivate {
public:
  using QBluetoothSocketBasePrivate::QBluetoothSocketBasePrivate;
  void *taken[26] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate18ensureNativeSocketEN21QBluetoothServiceInfo8ProtocolE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate9localNameEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate12localAddressEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate9localPortEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate8peerNameEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate11peerAddressEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate8peerPortEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate5abortEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate5closeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate9writeDataEPKcx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate8readDataEPcx")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate14bytesAvailableEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate11canReadLineEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QBluetoothSocketBasePrivate12bytesToWriteEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate19setSocketDescriptorEiN21QBluetoothServiceInfo8ProtocolEN16QBluetoothSocket11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[14] = call;
      return true;
    }
#if !(defined(QT_ANDROID_BLUETOOTH))
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate22connectToServiceHelperERK17QBluetoothAddresst6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[15] = call;
      return true;
    }
#endif  // !(defined(QT_ANDROID_BLUETOOTH))
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate16connectToServiceERK21QBluetoothServiceInfo6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate16connectToServiceERK17QBluetoothAddressRK14QBluetoothUuid6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QBluetoothSocketBasePrivate16connectToServiceERK17QBluetoothAddresst6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[18] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QBluetoothSocketBasePrivate::ensureNativeSocket(QBluetoothServic
  //      eInfo::Protocol type)
  bool ensureNativeSocket(QBluetoothServiceInfo::Protocol type) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall0 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QString QBluetoothSocketBasePrivate::localName() const
  QString localName() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall1 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall1>(taken[1]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QBluetoothAddress QBluetoothSocketBasePrivate::localAddress() const
  QBluetoothAddress localAddress() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall2 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall2>(taken[2]);
      const QBluetoothAddress * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QBluetoothAddress();
  }

  //  quint16 QBluetoothSocketBasePrivate::localPort() const
  quint16 localPort() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall3 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall3>(taken[3]);
      quint16 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return quint16();
  }

  //  QString QBluetoothSocketBasePrivate::peerName() const
  QString peerName() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall4 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall4>(taken[4]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QBluetoothAddress QBluetoothSocketBasePrivate::peerAddress() const
  QBluetoothAddress peerAddress() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall5 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall5>(taken[5]);
      const QBluetoothAddress * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QBluetoothAddress();
  }

  //  quint16 QBluetoothSocketBasePrivate::peerPort() const
  quint16 peerPort() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall6 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall6>(taken[6]);
      quint16 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return quint16();
  }

  //  void QBluetoothSocketBasePrivate::abort()
  void abort() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall7 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QBluetoothSocketBasePrivate::close()
  void close() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall8 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  qint64 QBluetoothSocketBasePrivate::writeData(const char *data,
  //      qint64 maxSize)
  qint64 writeData(const char *data, qint64 maxSize) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall9 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall9>(taken[9]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qint64();
  }

  //  qint64 QBluetoothSocketBasePrivate::readData(char *data, qint64
  //      maxSize)
  qint64 readData(char *data, qint64 maxSize) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall10 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qint64();
  }

  //  qint64 QBluetoothSocketBasePrivate::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall11 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qint64();
  }

  //  bool QBluetoothSocketBasePrivate::canReadLine() const
  bool canReadLine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall12 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  qint64 QBluetoothSocketBasePrivate::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall13 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qint64();
  }

  //  bool QBluetoothSocketBasePrivate::setSocketDescriptor(int
  //      socketDescriptor, QBluetoothServiceInfo::Protocol socketType,
  //      QBluetoothSocket::SocketState socketState,
  //      QBluetoothSocket::OpenMode openMode)
  bool setSocketDescriptor(
      int socketDescriptor,
      QBluetoothServiceInfo::Protocol socketType,
      QBluetoothSocket::SocketState socketState,
      QBluetoothSocket::OpenMode openMode) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall14 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, socketDescriptor, static_cast<int>(socketType), static_cast<int>(socketState), static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

#if !(defined(QT_ANDROID_BLUETOOTH))
  //  void QBluetoothSocketBasePrivate::connectToServiceHelper(const
  //      QBluetoothAddress &address, quint16 port, QIODevice::OpenMode
  //      openMode)
  void connectToServiceHelper(
      const QBluetoothAddress &address,
      quint16 port,
      QIODevice::OpenMode openMode) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall15 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall15>(taken[15]);
      cuteCall(this, &address, port, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(defined(QT_ANDROID_BLUETOOTH))

  //  void QBluetoothSocketBasePrivate::connectToService(const
  //      QBluetoothServiceInfo &service, QIODevice::OpenMode openMode)
  void connectToService(
      const QBluetoothServiceInfo &service,
      QIODevice::OpenMode openMode) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall16 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall16>(taken[16]);
      cuteCall(this, &service, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QBluetoothSocketBasePrivate::connectToService(const
  //      QBluetoothAddress &address, const QBluetoothUuid &uuid,
  //      QIODevice::OpenMode openMode)
  void connectToService(
      const QBluetoothAddress &address,
      const QBluetoothUuid &uuid,
      QIODevice::OpenMode openMode) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall17 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall17>(taken[17]);
      cuteCall(this, &address, &uuid, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QBluetoothSocketBasePrivate::connectToService(const
  //      QBluetoothAddress &address, quint16 port, QIODevice::OpenMode
  //      openMode)
  void connectToService(
      const QBluetoothAddress &address,
      quint16 port,
      QIODevice::OpenMode openMode) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall18 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall18>(taken[18]);
      cuteCall(this, &address, port, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall19 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall20 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall21 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall22 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall23 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall24 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall24>(taken[24]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQBluetoothSocketBasePrivateCall25 cuteCall = reinterpret_cast<CuteQBluetoothSocketBasePrivateCall25>(taken[25]);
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
    return cuteClassMeta ? cuteClassMeta : QBluetoothSocketBasePrivate::metaObject();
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
    return QBluetoothSocketBasePrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBluetoothSocketBasePrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QBluetoothSocketBasePrivate10metaObjectEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->metaObject();
}

//  void *QBluetoothSocketBasePrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QBluetoothSocketBasePrivate11qt_metacastEPKc(
    QBluetoothSocketBasePrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBluetoothSocketBasePrivate::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QBluetoothSocketBasePrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QBluetoothSocketBasePrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBluetoothSocketBasePrivate::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QBluetoothSocketBasePrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBluetoothSocketBasePrivate::tr(s, c, n));
}

//  QBluetoothSocketBasePrivate::~QBluetoothSocketBasePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivateD1Ev(
    QBluetoothSocketBasePrivate *self) {
  delete self;
}

//  bool QBluetoothSocketBasePrivate::ensureNativeSocket(QBluetoothServiceInf
//      o::Protocol type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QBluetoothSocketBasePrivate18ensureNativeSocketEN21QBluetoothServiceInfo8ProtocolE(
    QBluetoothSocketBasePrivate *self,
    QBluetoothServiceInfo::Protocol type) {
  return self->ensureNativeSocket(type);
}

//  QString QBluetoothSocketBasePrivate::localName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QBluetoothSocketBasePrivate9localNameEv(
    const QBluetoothSocketBasePrivate *self) {
  return new QString(self->localName());
}

//  QBluetoothAddress QBluetoothSocketBasePrivate::localAddress() const
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_ZNK27QBluetoothSocketBasePrivate12localAddressEv(
    const QBluetoothSocketBasePrivate *self) {
  return new QBluetoothAddress(self->localAddress());
}

//  quint16 QBluetoothSocketBasePrivate::localPort() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK27QBluetoothSocketBasePrivate9localPortEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->localPort();
}

//  QString QBluetoothSocketBasePrivate::peerName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QBluetoothSocketBasePrivate8peerNameEv(
    const QBluetoothSocketBasePrivate *self) {
  return new QString(self->peerName());
}

//  QBluetoothAddress QBluetoothSocketBasePrivate::peerAddress() const
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_ZNK27QBluetoothSocketBasePrivate11peerAddressEv(
    const QBluetoothSocketBasePrivate *self) {
  return new QBluetoothAddress(self->peerAddress());
}

//  quint16 QBluetoothSocketBasePrivate::peerPort() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK27QBluetoothSocketBasePrivate8peerPortEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->peerPort();
}

//  void QBluetoothSocketBasePrivate::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivate5abortEv(
    QBluetoothSocketBasePrivate *self) {
  self->abort();
}

//  void QBluetoothSocketBasePrivate::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivate5closeEv(
    QBluetoothSocketBasePrivate *self) {
  self->close();
}

//  qint64 QBluetoothSocketBasePrivate::writeData(const char *data, qint64
//      maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN27QBluetoothSocketBasePrivate9writeDataEPKcx(
    QBluetoothSocketBasePrivate *self,
    const char *data,
    qint64 maxSize) {
  return self->writeData(data, maxSize);
}

//  qint64 QBluetoothSocketBasePrivate::readData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN27QBluetoothSocketBasePrivate8readDataEPcx(
    QBluetoothSocketBasePrivate *self,
    char *data,
    qint64 maxSize) {
  return self->readData(data, maxSize);
}

//  qint64 QBluetoothSocketBasePrivate::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK27QBluetoothSocketBasePrivate14bytesAvailableEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->bytesAvailable();
}

//  bool QBluetoothSocketBasePrivate::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QBluetoothSocketBasePrivate11canReadLineEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->canReadLine();
}

//  qint64 QBluetoothSocketBasePrivate::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK27QBluetoothSocketBasePrivate12bytesToWriteEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->bytesToWrite();
}

//  bool QBluetoothSocketBasePrivate::setSocketDescriptor(int
//      socketDescriptor, QBluetoothServiceInfo::Protocol socketType,
//      QBluetoothSocket::SocketState socketState, QBluetoothSocket::OpenMode
//      openMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QBluetoothSocketBasePrivate19setSocketDescriptorEiN21QBluetoothServiceInfo8ProtocolEN16QBluetoothSocket11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBluetoothSocketBasePrivate *self,
    int socketDescriptor,
    QBluetoothServiceInfo::Protocol socketType,
    QBluetoothSocket::SocketState socketState,
    int openMode) {
  return self->setSocketDescriptor(
      socketDescriptor,
      socketType,
      socketState,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

#if !(defined(QT_ANDROID_BLUETOOTH))
//  void QBluetoothSocketBasePrivate::connectToServiceHelper(const
//      QBluetoothAddress &address, quint16 port, QIODevice::OpenMode
//      openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivate22connectToServiceHelperERK17QBluetoothAddresst6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBluetoothSocketBasePrivate *self,
    const QBluetoothAddress *address,
    quint16 port,
    int openMode) {
  self->connectToServiceHelper(
      *address,
      port,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}
#endif  // !(defined(QT_ANDROID_BLUETOOTH))

//  void QBluetoothSocketBasePrivate::connectToService(const
//      QBluetoothServiceInfo &service, QIODevice::OpenMode openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivate16connectToServiceERK21QBluetoothServiceInfo6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBluetoothSocketBasePrivate *self,
    const QBluetoothServiceInfo *service,
    int openMode) {
  self->connectToService(
      *service,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QBluetoothSocketBasePrivate::connectToService(const
//      QBluetoothAddress &address, const QBluetoothUuid &uuid,
//      QIODevice::OpenMode openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivate16connectToServiceERK17QBluetoothAddressRK14QBluetoothUuid6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBluetoothSocketBasePrivate *self,
    const QBluetoothAddress *address,
    const QBluetoothUuid *uuid,
    int openMode) {
  self->connectToService(
      *address,
      *uuid,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QBluetoothSocketBasePrivate::connectToService(const
//      QBluetoothAddress &address, quint16 port, QIODevice::OpenMode
//      openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothSocketBasePrivate16connectToServiceERK17QBluetoothAddresst6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBluetoothSocketBasePrivate *self,
    const QBluetoothAddress *address,
    quint16 port,
    int openMode) {
  self->connectToService(
      *address,
      port,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  QBluetoothSocket *QBluetoothSocketBasePrivate::q_func()
extern "C" Q_DECL_EXPORT
QBluetoothSocket *ritual_ZN27QBluetoothSocketBasePrivate6q_funcEv(
    QBluetoothSocketBasePrivate *self) {
  return self->q_func();
}

//  const QBluetoothSocket *QBluetoothSocketBasePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QBluetoothSocket *ritual_ZNK27QBluetoothSocketBasePrivate6q_funcEv(
    const QBluetoothSocketBasePrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQBluetoothSocketBasePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBluetoothSocketBasePrivate(
    QBluetoothSocketBasePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBluetoothSocketBasePrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QBluetoothSocketBasePrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBluetoothSocketBasePrivate() {
  return &QBluetoothSocketBasePrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QBluetoothSocketBasePrivate::socket
extern "C" Q_DECL_EXPORT
int ritual_get_27QBluetoothSocketBasePrivate6socket(
    QBluetoothSocketBasePrivate *self) {
  return self->socket;
}

//  writes the data member int QBluetoothSocketBasePrivate::socket
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate6socket(
    QBluetoothSocketBasePrivate *self,
    int value) {
  self->socket = value;
}

//  reads the data member QBluetoothServiceInfo::Protocol
//      QBluetoothSocketBasePrivate::socketType
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Protocol ritual_get_27QBluetoothSocketBasePrivate10socketType(
    QBluetoothSocketBasePrivate *self) {
  return self->socketType;
}

//  writes the data member QBluetoothServiceInfo::Protocol
//      QBluetoothSocketBasePrivate::socketType
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate10socketType(
    QBluetoothSocketBasePrivate *self,
    QBluetoothServiceInfo::Protocol value) {
  self->socketType = value;
}

//  reads the data member QBluetoothSocket::SocketState
//      QBluetoothSocketBasePrivate::state
extern "C" Q_DECL_EXPORT
QBluetoothSocket::SocketState ritual_get_27QBluetoothSocketBasePrivate5state(
    QBluetoothSocketBasePrivate *self) {
  return self->state;
}

//  writes the data member QBluetoothSocket::SocketState
//      QBluetoothSocketBasePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate5state(
    QBluetoothSocketBasePrivate *self,
    QBluetoothSocket::SocketState value) {
  self->state = value;
}

//  reads the data member QBluetoothSocket::SocketError
//      QBluetoothSocketBasePrivate::socketError
extern "C" Q_DECL_EXPORT
QBluetoothSocket::SocketError ritual_get_27QBluetoothSocketBasePrivate11socketError(
    QBluetoothSocketBasePrivate *self) {
  return self->socketError;
}

//  writes the data member QBluetoothSocket::SocketError
//      QBluetoothSocketBasePrivate::socketError
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate11socketError(
    QBluetoothSocketBasePrivate *self,
    QBluetoothSocket::SocketError value) {
  self->socketError = value;
}

//  reads the data member QSocketNotifier *
//      QBluetoothSocketBasePrivate::readNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_27QBluetoothSocketBasePrivate12readNotifier(
    QBluetoothSocketBasePrivate *self) {
  return self->readNotifier;
}

//  writes the data member QSocketNotifier *
//      QBluetoothSocketBasePrivate::readNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate12readNotifier(
    QBluetoothSocketBasePrivate *self,
    QSocketNotifier *value) {
  self->readNotifier = value;
}

//  reads the data member QSocketNotifier *
//      QBluetoothSocketBasePrivate::connectWriteNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_27QBluetoothSocketBasePrivate20connectWriteNotifier(
    QBluetoothSocketBasePrivate *self) {
  return self->connectWriteNotifier;
}

//  writes the data member QSocketNotifier *
//      QBluetoothSocketBasePrivate::connectWriteNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate20connectWriteNotifier(
    QBluetoothSocketBasePrivate *self,
    QSocketNotifier *value) {
  self->connectWriteNotifier = value;
}

//  reads the data member bool QBluetoothSocketBasePrivate::connecting
extern "C" Q_DECL_EXPORT
bool ritual_get_27QBluetoothSocketBasePrivate10connecting(
    QBluetoothSocketBasePrivate *self) {
  return self->connecting;
}

//  writes the data member bool QBluetoothSocketBasePrivate::connecting
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate10connecting(
    QBluetoothSocketBasePrivate *self,
    bool value) {
  self->connecting = value;
}

//  reads the data member QBluetoothServiceDiscoveryAgent *
//      QBluetoothSocketBasePrivate::discoveryAgent
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent *ritual_get_27QBluetoothSocketBasePrivate14discoveryAgent(
    QBluetoothSocketBasePrivate *self) {
  return self->discoveryAgent;
}

//  writes the data member QBluetoothServiceDiscoveryAgent *
//      QBluetoothSocketBasePrivate::discoveryAgent
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate14discoveryAgent(
    QBluetoothSocketBasePrivate *self,
    QBluetoothServiceDiscoveryAgent *value) {
  self->discoveryAgent = value;
}

//  reads the data member QBluetoothSocket::OpenMode
//      QBluetoothSocketBasePrivate::openMode
extern "C" Q_DECL_EXPORT
int ritual_get_27QBluetoothSocketBasePrivate8openMode(
    QBluetoothSocketBasePrivate *self) {
  return static_cast<int>(self->openMode.toInt());
}

//  writes the data member QBluetoothSocket::OpenMode
//      QBluetoothSocketBasePrivate::openMode
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate8openMode(
    QBluetoothSocketBasePrivate *self,
    int value) {
  self->openMode = QFlags<QIODeviceBase::OpenModeFlag>::fromInt(value);
}

//  reads the data member QBluetooth::SecurityFlags
//      QBluetoothSocketBasePrivate::secFlags
extern "C" Q_DECL_EXPORT
int ritual_get_27QBluetoothSocketBasePrivate8secFlags(
    QBluetoothSocketBasePrivate *self) {
  return static_cast<int>(self->secFlags.toInt());
}

//  writes the data member QBluetooth::SecurityFlags
//      QBluetoothSocketBasePrivate::secFlags
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate8secFlags(
    QBluetoothSocketBasePrivate *self,
    int value) {
  self->secFlags = QFlags<QBluetooth::Security>::fromInt(value);
}

//  reads the data member QString QBluetoothSocketBasePrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QBluetoothSocketBasePrivate11errorString(
    QBluetoothSocketBasePrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QBluetoothSocketBasePrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate11errorString(
    QBluetoothSocketBasePrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QBluetoothSocket *
//      QBluetoothSocketBasePrivate::q_ptr
extern "C" Q_DECL_EXPORT
QBluetoothSocket *ritual_get_27QBluetoothSocketBasePrivate5q_ptr(
    QBluetoothSocketBasePrivate *self) {
  return self->q_ptr;
}

//  writes the data member QBluetoothSocket *
//      QBluetoothSocketBasePrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate5q_ptr(
    QBluetoothSocketBasePrivate *self,
    QBluetoothSocket *value) {
  self->q_ptr = value;
}

#if QT_CONFIG(bluez)
//  reads the data member quint8
//      QBluetoothSocketBasePrivate::lowEnergySocketType
extern "C" Q_DECL_EXPORT
quint8 ritual_get_27QBluetoothSocketBasePrivate19lowEnergySocketType(
    QBluetoothSocketBasePrivate *self) {
  return self->lowEnergySocketType;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member quint8
//      QBluetoothSocketBasePrivate::lowEnergySocketType
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothSocketBasePrivate19lowEnergySocketType(
    QBluetoothSocketBasePrivate *self,
    quint8 value) {
  self->lowEnergySocketType = value;
}
#endif  // QT_CONFIG(bluez)
