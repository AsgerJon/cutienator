//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qtcpserver.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQTcpServer', 'CutePlacedQTcpServer',
//  'ritual_cute_placed_size_QTcpServer', 'ritual_cute_place_QTcpServer',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtNetwork/qtcpserver.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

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
      int cuteHandled = 0;
      CuteQTcpServerCall0 cuteCall = reinterpret_cast<CuteQTcpServerCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTcpServer::hasPendingConnections();
  }

  //  QTcpSocket *QTcpServer::nextPendingConnection()
  QTcpSocket *nextPendingConnection() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTcpServerCall1 cuteCall = reinterpret_cast<CuteQTcpServerCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QTcpSocket *>(cuteGiven);
    }
    return QTcpServer::nextPendingConnection();
  }

  //  void QTcpServer::incomingConnection(qintptr handle)
  void incomingConnection(qintptr handle) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTcpServerCall2 cuteCall = reinterpret_cast<CuteQTcpServerCall2>(taken[2]);
      cuteCall(this, handle, &cuteHandled);
      if (cuteHandled) return;
    }
    QTcpServer::incomingConnection(handle);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTcpServerCall3 cuteCall = reinterpret_cast<CuteQTcpServerCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTcpServerCall4 cuteCall = reinterpret_cast<CuteQTcpServerCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTcpServerCall5 cuteCall = reinterpret_cast<CuteQTcpServerCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTcpServerCall6 cuteCall = reinterpret_cast<CuteQTcpServerCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTcpServerCall7 cuteCall = reinterpret_cast<CuteQTcpServerCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTcpServerCall8 cuteCall = reinterpret_cast<CuteQTcpServerCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTcpServerCall9 cuteCall = reinterpret_cast<CuteQTcpServerCall9>(taken[9]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QTcpServer::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQTcpServer final : public CuteQTcpServer {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQTcpServer(CuteEnd end)
      : CuteQTcpServer(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQTcpServer() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QTcpServer(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQTcpServer));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QTcpServer *ritual_cute_place_QTcpServer(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQTcpServer(
      reinterpret_cast<CutePlacedQTcpServer::CuteEnd>(end));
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

//  void QTcpServer::newConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer13newConnectionEv(QTcpServer *self) {
  self->newConnection();
}

//  void QTcpServer::acceptError(QAbstractSocket::SocketError socketError)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpServer11acceptErrorEN15QAbstractSocket11SocketErrorE(
    QTcpServer *self,
    QAbstractSocket::SocketError socketError) {
  self->acceptError(socketError);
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
