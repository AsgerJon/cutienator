//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
//  lost.
//  Edited by hand on 2026-12-23 (the ledger's P247): the ritual of
//  'nextPendingConnection'; see bin/dev_tooling/by_hand.txt.
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QConnectionAbstractServer that Python can take functions over in. Every QConnectionAbstractServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQConnectionAbstractServerCall0)(const void *, int *);
typedef const QUrl * (*CuteQConnectionAbstractServerCall1)(const void *, int *);
typedef bool (*CuteQConnectionAbstractServerCall2)(const void *, const QUrl *, int *);
typedef int (*CuteQConnectionAbstractServerCall3)(const void *, int *);
typedef void (*CuteQConnectionAbstractServerCall4)(const void *, int *);
typedef void * (*CuteQConnectionAbstractServerCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQConnectionAbstractServerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQConnectionAbstractServerCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConnectionAbstractServerCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConnectionAbstractServerCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConnectionAbstractServerCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConnectionAbstractServerCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConnectionAbstractServerCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQConnectionAbstractServer : public QConnectionAbstractServer {
public:
  using QConnectionAbstractServer::QConnectionAbstractServer;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK25QConnectionAbstractServer21hasPendingConnectionsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QConnectionAbstractServer7addressEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QConnectionAbstractServer6listenERK4QUrl")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QConnectionAbstractServer11serverErrorEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QConnectionAbstractServer5closeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QConnectionAbstractServer22configureNewConnectionEv")) {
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

  //  bool QConnectionAbstractServer::hasPendingConnections() const
  bool hasPendingConnections() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall0 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QUrl QConnectionAbstractServer::address() const
  QUrl address() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall1 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall1>(taken[1]);
      const QUrl * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUrl();
  }

  //  bool QConnectionAbstractServer::listen(const QUrl &address)
  bool listen(const QUrl &address) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall2 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &address, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QAbstractSocket::SocketError QConnectionAbstractServer::serverError()
  //      const
  QAbstractSocket::SocketError serverError() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall3 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSocket::SocketError>(cuteGiven);
    }
    return QAbstractSocket::SocketError();
  }

  //  void QConnectionAbstractServer::close()
  void close() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall4 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QtROServerIoDevice
  //      *QConnectionAbstractServer::configureNewConnection()
  QtROServerIoDevice *configureNewConnection() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall5 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QtROServerIoDevice *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQConnectionAbstractServerCall6 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall6>(taken[6]);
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
      CuteQConnectionAbstractServerCall7 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall7>(taken[7]);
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
      CuteQConnectionAbstractServerCall8 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall8>(taken[8]);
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
      CuteQConnectionAbstractServerCall9 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall9>(taken[9]);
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
      CuteQConnectionAbstractServerCall10 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall10>(taken[10]);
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
      CuteQConnectionAbstractServerCall11 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall11>(taken[11]);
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
      CuteQConnectionAbstractServerCall12 cuteCall = reinterpret_cast<CuteQConnectionAbstractServerCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QConnectionAbstractServer::metaObject();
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
    return QConnectionAbstractServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QConnectionAbstractServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QConnectionAbstractServer10metaObjectEv(
    const QConnectionAbstractServer *self) {
  return self->metaObject();
}

//  void *QConnectionAbstractServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QConnectionAbstractServer11qt_metacastEPKc(
    QConnectionAbstractServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QConnectionAbstractServer::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QConnectionAbstractServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QConnectionAbstractServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QConnectionAbstractServer::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QConnectionAbstractServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QConnectionAbstractServer::tr(s, c, n));
}

//  QConnectionAbstractServer::QConnectionAbstractServer(QObject *parent)
extern "C" Q_DECL_EXPORT
QConnectionAbstractServer *ritual_ZN25QConnectionAbstractServerC1EP7QObject(
    QObject *parent) {
  return new CuteQConnectionAbstractServer(parent);
}

//  QConnectionAbstractServer::~QConnectionAbstractServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QConnectionAbstractServerD1Ev(
    QConnectionAbstractServer *self) {
  delete self;
}

//  bool QConnectionAbstractServer::hasPendingConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QConnectionAbstractServer21hasPendingConnectionsEv(
    const QConnectionAbstractServer *self) {
  return self->hasPendingConnections();
}

//  QtROServerIoDevice *QConnectionAbstractServer::nextPendingConnection(),
//  by hand on 2026-12-23 (the ledger's P247): the two things Qt does in it,
//  with a look between them, as a 'configureNewConnection' of Python may
//  give None where no connection waits, and Qt goes on with it.
extern "C" Q_DECL_EXPORT
QtROServerIoDevice *ritual_ZN25QConnectionAbstractServer21nextPendingConnectionEv(
    QConnectionAbstractServer *self) {
  QtROServerIoDevice *device = self->configureNewConnection();
  if (device)
    device->initializeDataStream();
  return device;
}

//  QUrl QConnectionAbstractServer::address() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK25QConnectionAbstractServer7addressEv(
    const QConnectionAbstractServer *self) {
  return new QUrl(self->address());
}

//  bool QConnectionAbstractServer::listen(const QUrl &address)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QConnectionAbstractServer6listenERK4QUrl(
    QConnectionAbstractServer *self,
    const QUrl *address) {
  return self->listen(*address);
}

//  QAbstractSocket::SocketError QConnectionAbstractServer::serverError()
//      const
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketError ritual_ZNK25QConnectionAbstractServer11serverErrorEv(
    const QConnectionAbstractServer *self) {
  return self->serverError();
}

//  void QConnectionAbstractServer::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QConnectionAbstractServer5closeEv(
    QConnectionAbstractServer *self) {
  self->close();
}

//  QtROServerIoDevice *QConnectionAbstractServer::configureNewConnection()
extern "C" Q_DECL_EXPORT
QtROServerIoDevice *ritual_ZN25QConnectionAbstractServer22configureNewConnectionEv(
    QConnectionAbstractServer *self) {
  return self->configureNewConnection();
}

//  void QConnectionAbstractServer::newConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QConnectionAbstractServer13newConnectionEv(
    QConnectionAbstractServer *self) {
  self->newConnection();
}

//  a Python function taken by a CuteQConnectionAbstractServer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QConnectionAbstractServer(
    QConnectionAbstractServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQConnectionAbstractServer *>(self)->take(key, call);
}

//  the method list moc wrote for QConnectionAbstractServer, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QConnectionAbstractServer() {
  return &QConnectionAbstractServer::staticMetaObject;
}
