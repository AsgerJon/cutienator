//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qbluetoothserver.h, Qt 6.12.0. Changes made here are lost.
#include <QtBluetooth/qbluetoothserver.h>
#include <QtCore/qstring.h>
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtBluetooth/qbluetoothserviceinfo.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QBluetoothServer that Python can take functions over in. Every QBluetoothServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothServerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothServerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBluetoothServer : public QBluetoothServer {
public:
  using QBluetoothServer::QBluetoothServer;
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
      CuteQBluetoothServerCall0 call = reinterpret_cast<CuteQBluetoothServerCall0>(taken[0]);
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
      CuteQBluetoothServerCall1 call = reinterpret_cast<CuteQBluetoothServerCall1>(taken[1]);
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
      CuteQBluetoothServerCall2 call = reinterpret_cast<CuteQBluetoothServerCall2>(taken[2]);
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
      CuteQBluetoothServerCall3 call = reinterpret_cast<CuteQBluetoothServerCall3>(taken[3]);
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
      CuteQBluetoothServerCall4 call = reinterpret_cast<CuteQBluetoothServerCall4>(taken[4]);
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
      CuteQBluetoothServerCall5 call = reinterpret_cast<CuteQBluetoothServerCall5>(taken[5]);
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
      CuteQBluetoothServerCall6 call = reinterpret_cast<CuteQBluetoothServerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBluetoothServer::metaObject();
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
    return QBluetoothServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBluetoothServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QBluetoothServer10metaObjectEv(
    const QBluetoothServer *self) {
  return self->metaObject();
}

//  void *QBluetoothServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QBluetoothServer11qt_metacastEPKc(
    QBluetoothServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBluetoothServer::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QBluetoothServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QBluetoothServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBluetoothServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QBluetoothServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBluetoothServer::tr(s, c, n));
}

//  QBluetoothServer::QBluetoothServer(QBluetoothServiceInfo::Protocol
//      serverType, QObject *parent)
extern "C" Q_DECL_EXPORT
QBluetoothServer *ritual_ZN16QBluetoothServerC1EN21QBluetoothServiceInfo8ProtocolEP7QObject(
    QBluetoothServiceInfo::Protocol serverType,
    QObject *parent) {
  return new CuteQBluetoothServer(serverType, parent);
}

//  QBluetoothServer::~QBluetoothServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBluetoothServerD1Ev(QBluetoothServer *self) {
  delete self;
}

//  void QBluetoothServer::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBluetoothServer5closeEv(QBluetoothServer *self) {
  self->close();
}

//  bool QBluetoothServer::listen(const QBluetoothAddress &address, quint16
//      port)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QBluetoothServer6listenERK17QBluetoothAddresst(
    QBluetoothServer *self,
    const QBluetoothAddress *address,
    quint16 port) {
  return self->listen(*address, port);
}

//  QBluetoothServiceInfo QBluetoothServer::listen(const QBluetoothUuid
//      &uuid, const QString &serviceName)
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo *ritual_ZN16QBluetoothServer6listenERK14QBluetoothUuidRK7QString(
    QBluetoothServer *self,
    const QBluetoothUuid *uuid,
    const QString *serviceName) {
  return new QBluetoothServiceInfo(self->listen(*uuid, *serviceName));
}

//  bool QBluetoothServer::isListening() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QBluetoothServer11isListeningEv(
    const QBluetoothServer *self) {
  return self->isListening();
}

//  void QBluetoothServer::setMaxPendingConnections(int numConnections)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBluetoothServer24setMaxPendingConnectionsEi(
    QBluetoothServer *self,
    int numConnections) {
  self->setMaxPendingConnections(numConnections);
}

//  int QBluetoothServer::maxPendingConnections() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QBluetoothServer21maxPendingConnectionsEv(
    const QBluetoothServer *self) {
  return self->maxPendingConnections();
}

//  bool QBluetoothServer::hasPendingConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QBluetoothServer21hasPendingConnectionsEv(
    const QBluetoothServer *self) {
  return self->hasPendingConnections();
}

//  QBluetoothSocket *QBluetoothServer::nextPendingConnection()
extern "C" Q_DECL_EXPORT
QBluetoothSocket *ritual_ZN16QBluetoothServer21nextPendingConnectionEv(
    QBluetoothServer *self) {
  return self->nextPendingConnection();
}

//  QBluetoothAddress QBluetoothServer::serverAddress() const
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_ZNK16QBluetoothServer13serverAddressEv(
    const QBluetoothServer *self) {
  return new QBluetoothAddress(self->serverAddress());
}

//  quint16 QBluetoothServer::serverPort() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK16QBluetoothServer10serverPortEv(
    const QBluetoothServer *self) {
  return self->serverPort();
}

//  void QBluetoothServer::setSecurityFlags(QBluetooth::SecurityFlags
//      security)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBluetoothServer16setSecurityFlagsE6QFlagsIN10QBluetooth8SecurityEE(
    QBluetoothServer *self,
    int security) {
  self->setSecurityFlags(QFlags<QBluetooth::Security>::fromInt(security));
}

//  QBluetooth::SecurityFlags QBluetoothServer::securityFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QBluetoothServer13securityFlagsEv(
    const QBluetoothServer *self) {
  return static_cast<int>(self->securityFlags().toInt());
}

//  QBluetoothServiceInfo::Protocol QBluetoothServer::serverType() const
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Protocol ritual_ZNK16QBluetoothServer10serverTypeEv(
    const QBluetoothServer *self) {
  return self->serverType();
}

//  Error QBluetoothServer::error() const
extern "C" Q_DECL_EXPORT
QBluetoothServer::Error ritual_ZNK16QBluetoothServer5errorEv(
    const QBluetoothServer *self) {
  return self->error();
}

//  void QBluetoothServer::newConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBluetoothServer13newConnectionEv(QBluetoothServer *self) {
  self->newConnection();
}

//  void QBluetoothServer::errorOccurred(QBluetoothServer::Error error)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBluetoothServer13errorOccurredENS_5ErrorE(
    QBluetoothServer *self,
    QBluetoothServer::Error error) {
  self->errorOccurred(error);
}

//  QBluetoothServerPrivate *QBluetoothServer::d_func()
extern "C" Q_DECL_EXPORT
QBluetoothServerPrivate *ritual_ZN16QBluetoothServer6d_funcEv(
    QBluetoothServer *self) {
  return self->d_func();
}

//  const QBluetoothServerPrivate *QBluetoothServer::d_func() const
extern "C" Q_DECL_EXPORT
const QBluetoothServerPrivate *ritual_ZNK16QBluetoothServer6d_funcEv(
    const QBluetoothServer *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQBluetoothServer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBluetoothServer(
    QBluetoothServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBluetoothServer *>(self)->take(key, call);
}

//  the method list moc wrote for QBluetoothServer, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBluetoothServer() {
  return &QBluetoothServer::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QBluetoothServerPrivate * QBluetoothServer::d_ptr
extern "C" Q_DECL_EXPORT
QBluetoothServerPrivate *ritual_get_16QBluetoothServer5d_ptr(
    QBluetoothServer *self) {
  return self->d_ptr;
}

//  writes the data member QBluetoothServerPrivate * QBluetoothServer::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_16QBluetoothServer5d_ptr(
    QBluetoothServer *self,
    QBluetoothServerPrivate *value) {
  self->d_ptr = value;
}
