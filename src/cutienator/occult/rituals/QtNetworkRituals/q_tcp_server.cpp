//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qtcpserver.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtcpserver.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QTcpServer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTcpServer : QTcpServer {
  using QTcpServer::incomingConnection;
};

//  A QTcpServer that Python can take functions over in. Every QTcpServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQTcpServerCall0)(const void *, int *);
typedef void * (*CuteQTcpServerCall1)(const void *, int *);
typedef void (*CuteQTcpServerCall2)(const void *, qintptr, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTcpServerCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTcpServerCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpServerCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpServerCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpServerCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpServerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpServerCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTcpServer : public QTcpServer {
public:
  using QTcpServer::QTcpServer;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK10QTcpServer21hasPendingConnectionsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QTcpServer21nextPendingConnectionEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QTcpServer18incomingConnectionEx")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QTcpServer::hasPendingConnections() const
  bool hasPendingConnections() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQTcpServerCall0 call = reinterpret_cast<CuteQTcpServerCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QTcpServer::hasPendingConnections();
  }

  //  QTcpSocket *QTcpServer::nextPendingConnection()
  QTcpSocket *nextPendingConnection() override {
    if (taken[1]) {
      int handled = 0;
      CuteQTcpServerCall1 call = reinterpret_cast<CuteQTcpServerCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QTcpSocket *>(given);
    }
    return QTcpServer::nextPendingConnection();
  }

  //  void QTcpServer::incomingConnection(qintptr handle)
  void incomingConnection(qintptr handle) override {
    if (taken[2]) {
      int handled = 0;
      CuteQTcpServerCall2 call = reinterpret_cast<CuteQTcpServerCall2>(taken[2]);
      call(this, handle, &handled);
      if (handled) return;
    }
    QTcpServer::incomingConnection(handle);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQTcpServerCall3 call = reinterpret_cast<CuteQTcpServerCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQTcpServerCall4 call = reinterpret_cast<CuteQTcpServerCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQTcpServerCall5 call = reinterpret_cast<CuteQTcpServerCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQTcpServerCall6 call = reinterpret_cast<CuteQTcpServerCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQTcpServerCall7 call = reinterpret_cast<CuteQTcpServerCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQTcpServerCall8 call = reinterpret_cast<CuteQTcpServerCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQTcpServerCall9 call = reinterpret_cast<CuteQTcpServerCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QTcpServer::metaObject();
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
    return QTcpServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTcpServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QTcpServer10metaObjectEv(
    const QTcpServer *self) {
  return self->metaObject();
}

//  void *QTcpServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QTcpServer11qt_metacastEPKc(
    QTcpServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTcpServer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QTcpServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QTcpServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTcpServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QTcpServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTcpServer::tr(s, c, n));
}

//  QTcpServer::QTcpServer(QObject *parent)
extern "C" Q_DECL_EXPORT
QTcpServer *ritual_ZN10QTcpServerC1EP7QObject(QObject *parent) {
  return new CuteQTcpServer(parent);
}

//  QTcpServer::~QTcpServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServerD1Ev(QTcpServer *self) {
  delete self;
}

//  bool QTcpServer::listen(const QHostAddress &address, quint16 port)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTcpServer6listenERK12QHostAddresst(
    QTcpServer *self,
    const QHostAddress *address,
    quint16 port) {
  return self->listen(*address, port);
}

//  void QTcpServer::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer5closeEv(QTcpServer *self) {
  self->close();
}

//  bool QTcpServer::isListening() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTcpServer11isListeningEv(const QTcpServer *self) {
  return self->isListening();
}

//  void QTcpServer::setMaxPendingConnections(int numConnections)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer24setMaxPendingConnectionsEi(
    QTcpServer *self,
    int numConnections) {
  self->setMaxPendingConnections(numConnections);
}

//  int QTcpServer::maxPendingConnections() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTcpServer21maxPendingConnectionsEv(const QTcpServer *self) {
  return self->maxPendingConnections();
}

//  void QTcpServer::setListenBacklogSize(int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer20setListenBacklogSizeEi(
    QTcpServer *self,
    int size) {
  self->setListenBacklogSize(size);
}

//  int QTcpServer::listenBacklogSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTcpServer17listenBacklogSizeEv(const QTcpServer *self) {
  return self->listenBacklogSize();
}

//  quint16 QTcpServer::serverPort() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK10QTcpServer10serverPortEv(const QTcpServer *self) {
  return self->serverPort();
}

//  QHostAddress QTcpServer::serverAddress() const
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_ZNK10QTcpServer13serverAddressEv(
    const QTcpServer *self) {
  return new QHostAddress(self->serverAddress());
}

//  qintptr QTcpServer::socketDescriptor() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK10QTcpServer16socketDescriptorEv(const QTcpServer *self) {
  return self->socketDescriptor();
}

//  bool QTcpServer::setSocketDescriptor(qintptr socketDescriptor)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTcpServer19setSocketDescriptorEx(
    QTcpServer *self,
    qintptr socketDescriptor) {
  return self->setSocketDescriptor(socketDescriptor);
}

//  bool QTcpServer::waitForNewConnection(int msec, bool *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTcpServer20waitForNewConnectionEiPb(
    QTcpServer *self,
    int msec,
    bool *timedOut) {
  return self->waitForNewConnection(msec, timedOut);
}

//  bool QTcpServer::hasPendingConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTcpServer21hasPendingConnectionsEv(
    const QTcpServer *self) {
  return self->hasPendingConnections();
}

//  QTcpSocket *QTcpServer::nextPendingConnection()
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_ZN10QTcpServer21nextPendingConnectionEv(
    QTcpServer *self) {
  return self->nextPendingConnection();
}

//  QAbstractSocket::SocketError QTcpServer::serverError() const
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketError ritual_ZNK10QTcpServer11serverErrorEv(
    const QTcpServer *self) {
  return self->serverError();
}

//  QString QTcpServer::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QTcpServer11errorStringEv(const QTcpServer *self) {
  return new QString(self->errorString());
}

//  void QTcpServer::pauseAccepting()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer14pauseAcceptingEv(QTcpServer *self) {
  self->pauseAccepting();
}

//  void QTcpServer::resumeAccepting()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer15resumeAcceptingEv(QTcpServer *self) {
  self->resumeAccepting();
}

#if !defined(QT_NO_NETWORKPROXY)
//  void QTcpServer::setProxy(const QNetworkProxy &networkProxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer8setProxyERK13QNetworkProxy(
    QTcpServer *self,
    const QNetworkProxy *networkProxy) {
  self->setProxy(*networkProxy);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  QNetworkProxy QTcpServer::proxy() const
extern "C" Q_DECL_EXPORT
QNetworkProxy *ritual_ZNK10QTcpServer5proxyEv(const QTcpServer *self) {
  return new QNetworkProxy(self->proxy());
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  void QTcpServer::incomingConnection(qintptr handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer18incomingConnectionEx(
    QTcpServer *self,
    qintptr handle) {
  self->incomingConnection(handle);
}

//  void QTcpServer::addPendingConnection(QTcpSocket *socket)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer20addPendingConnectionEP10QTcpSocket(
    QTcpServer *self,
    QTcpSocket *socket) {
  self->addPendingConnection(socket);
}

//  QTcpServer::QTcpServer(QAbstractSocket::SocketType socketType,
//      QTcpServerPrivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QTcpServer *ritual_ZN10QTcpServerC1EN15QAbstractSocket10SocketTypeER17QTcpServerPrivateP7QObject(
    QAbstractSocket::SocketType socketType,
    QTcpServerPrivate *dd,
    QObject *parent) {
  return new CuteQTcpServer(socketType, *dd, parent);
}

//  void QTcpServer::newConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer13newConnectionEv(QTcpServer *self) {
  self->newConnection();
}

//  void QTcpServer::pendingConnectionAvailable(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer26pendingConnectionAvailableENS_14QPrivateSignalE(
    QTcpServer *self) {
  self->pendingConnectionAvailable(QTcpServer::QPrivateSignal());
}

//  void QTcpServer::acceptError(QAbstractSocket::SocketError socketError)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer11acceptErrorEN15QAbstractSocket11SocketErrorE(
    QTcpServer *self,
    QAbstractSocket::SocketError socketError) {
  self->acceptError(socketError);
}

//  QTcpServerPrivate *QTcpServer::d_func()
extern "C" Q_DECL_EXPORT
QTcpServerPrivate *ritual_ZN10QTcpServer6d_funcEv(QTcpServer *self) {
  return self->d_func();
}

//  const QTcpServerPrivate *QTcpServer::d_func() const
extern "C" Q_DECL_EXPORT
const QTcpServerPrivate *ritual_ZNK10QTcpServer6d_funcEv(
    const QTcpServer *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQTcpServer, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTcpServer(QTcpServer *self, const char *key, void *call) {
  return static_cast<CuteQTcpServer *>(self)->take(key, call);
}

//  the method list moc wrote for QTcpServer, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTcpServer() {
  return &QTcpServer::staticMetaObject;
}

//  bool QTcpServer::hasPendingConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QTcpServer21hasPendingConnectionsEv(
    const QTcpServer *self) {
  return self->QTcpServer::hasPendingConnections();
}

//  QTcpSocket *QTcpServer::nextPendingConnection()
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_own_ZN10QTcpServer21nextPendingConnectionEv(
    QTcpServer *self) {
  return self->QTcpServer::nextPendingConnection();
}

//  void QTcpServer::incomingConnection(qintptr handle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTcpServer18incomingConnectionEx(
    QTcpServer *self,
    qintptr handle) {
  static_cast<OwnQTcpServer *>(self)->OwnQTcpServer::incomingConnection(
      handle);
}

//  QList<QTcpServer *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTcpServer *> *ritual_list_make_QTcpServer_ptr() {
  return new QList<QTcpServer *>();
}

//  void QList<QTcpServer *>::append(const QTcpServer * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTcpServer_ptr(
    QList<QTcpServer *> *self,
    QTcpServer *element) {
  self->append(element);
}

//  qsizetype QList<QTcpServer *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTcpServer_ptr(const QList<QTcpServer *> *self) {
  return self->size();
}

//  const QTcpServer * &QList<QTcpServer *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTcpServer *ritual_list_at_QTcpServer_ptr(
    const QList<QTcpServer *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTcpServer *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTcpServer_ptr(QList<QTcpServer *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QTcpServer *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTcpServer_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTcpServer *>>());
}

//  the QMetaSequence of QList<QTcpServer *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTcpServer_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTcpServer *>>());
}
