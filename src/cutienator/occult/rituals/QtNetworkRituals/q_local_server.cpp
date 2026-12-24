//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qlocalserver.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQLocalServer', 'CutePlacedQLocalServer',
//  'ritual_cute_placed_size_QLocalServer', 'ritual_cute_place_QLocalServer',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#include <QtNetwork/qlocalserver.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>
#include <QtCore/QBindable>
#include <QtNetwork/QLocalServer>

//  Only a class built on QLocalServer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQLocalServer : QLocalServer {
  using QLocalServer::incomingConnection;
};

//  A QLocalServer that Python can take functions over in. Every QLocalServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(localserver)
typedef bool (*CuteQLocalServerCall0)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef void * (*CuteQLocalServerCall1)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef void (*CuteQLocalServerCall2)(const void *, quintptr, int *);
#endif  // QT_CONFIG(localserver)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLocalServerCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLocalServerCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalServerCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalServerCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalServerCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalServerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalServerCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLocalServer : public QLocalServer {
public:
  using QLocalServer::QLocalServer;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZNK12QLocalServer21hasPendingConnectionsEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN12QLocalServer21nextPendingConnectionEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN12QLocalServer18incomingConnectionEy")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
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

#if QT_CONFIG(localserver)
  //  bool QLocalServer::hasPendingConnections() const
  bool hasPendingConnections() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLocalServerCall0 cuteCall = reinterpret_cast<CuteQLocalServerCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalServer::hasPendingConnections();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  QLocalSocket *QLocalServer::nextPendingConnection()
  QLocalSocket *nextPendingConnection() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLocalServerCall1 cuteCall = reinterpret_cast<CuteQLocalServerCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QLocalSocket *>(cuteGiven);
    }
    return QLocalServer::nextPendingConnection();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  void QLocalServer::incomingConnection(quintptr socketDescriptor)
  void incomingConnection(quintptr socketDescriptor) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLocalServerCall2 cuteCall = reinterpret_cast<CuteQLocalServerCall2>(taken[2]);
      cuteCall(this, socketDescriptor, &cuteHandled);
      if (cuteHandled) return;
    }
    QLocalServer::incomingConnection(socketDescriptor);
  }
#endif  // QT_CONFIG(localserver)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQLocalServerCall3 cuteCall = reinterpret_cast<CuteQLocalServerCall3>(taken[3]);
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
      CuteQLocalServerCall4 cuteCall = reinterpret_cast<CuteQLocalServerCall4>(taken[4]);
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
      CuteQLocalServerCall5 cuteCall = reinterpret_cast<CuteQLocalServerCall5>(taken[5]);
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
      CuteQLocalServerCall6 cuteCall = reinterpret_cast<CuteQLocalServerCall6>(taken[6]);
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
      CuteQLocalServerCall7 cuteCall = reinterpret_cast<CuteQLocalServerCall7>(taken[7]);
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
      CuteQLocalServerCall8 cuteCall = reinterpret_cast<CuteQLocalServerCall8>(taken[8]);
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
      CuteQLocalServerCall9 cuteCall = reinterpret_cast<CuteQLocalServerCall9>(taken[9]);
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
    return QLocalServer::metaObject();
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
    return QLocalServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLocalServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QLocalServer10metaObjectEv(
    const QLocalServer *self) {
  return self->metaObject();
}

//  void *QLocalServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QLocalServer11qt_metacastEPKc(
    QLocalServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLocalServer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QLocalServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QLocalServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLocalServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QLocalServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QLocalServer::tr(s, c, n));
}

//  void QLocalServer::newConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer13newConnectionEv(QLocalServer *self) {
  self->newConnection();
}

//  QLocalServer::QLocalServer(QObject *parent)
extern "C" Q_DECL_EXPORT
QLocalServer *ritual_ZN12QLocalServerC1EP7QObject(QObject *parent) {
  return new CuteQLocalServer(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQLocalServer final : public CuteQLocalServer {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQLocalServer(CuteEnd end)
      : CuteQLocalServer(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQLocalServer() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QLocalServer(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQLocalServer));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QLocalServer *ritual_cute_place_QLocalServer(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQLocalServer(
      reinterpret_cast<CutePlacedQLocalServer::CuteEnd>(end));
}

//  QLocalServer::~QLocalServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServerD1Ev(QLocalServer *self) {
  delete self;
}

//  void QLocalServer::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer5closeEv(QLocalServer *self) {
  self->close();
}

//  QString QLocalServer::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QLocalServer11errorStringEv(const QLocalServer *self) {
  return new QString(self->errorString());
}

//  bool QLocalServer::hasPendingConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QLocalServer21hasPendingConnectionsEv(
    const QLocalServer *self) {
  return self->hasPendingConnections();
}

//  bool QLocalServer::isListening() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QLocalServer11isListeningEv(const QLocalServer *self) {
  return self->isListening();
}

//  bool QLocalServer::listen(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalServer6listenERK7QString(
    QLocalServer *self,
    const QString *name) {
  return self->listen(*name);
}

//  bool QLocalServer::listen(qintptr socketDescriptor)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalServer6listenEx(
    QLocalServer *self,
    qintptr socketDescriptor) {
  return self->listen(socketDescriptor);
}

//  int QLocalServer::maxPendingConnections() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QLocalServer21maxPendingConnectionsEv(
    const QLocalServer *self) {
  return self->maxPendingConnections();
}

//  QLocalSocket *QLocalServer::nextPendingConnection()
extern "C" Q_DECL_EXPORT
QLocalSocket *ritual_ZN12QLocalServer21nextPendingConnectionEv(
    QLocalServer *self) {
  return self->nextPendingConnection();
}

//  QString QLocalServer::serverName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QLocalServer10serverNameEv(const QLocalServer *self) {
  return new QString(self->serverName());
}

//  QString QLocalServer::fullServerName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QLocalServer14fullServerNameEv(
    const QLocalServer *self) {
  return new QString(self->fullServerName());
}

//  bool QLocalServer::removeServer(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalServer12removeServerERK7QString(const QString *name) {
  return QLocalServer::removeServer(*name);
}

//  QAbstractSocket::SocketError QLocalServer::serverError() const
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketError ritual_ZNK12QLocalServer11serverErrorEv(
    const QLocalServer *self) {
  return self->serverError();
}

//  void QLocalServer::setMaxPendingConnections(int numConnections)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer24setMaxPendingConnectionsEi(
    QLocalServer *self,
    int numConnections) {
  self->setMaxPendingConnections(numConnections);
}

//  bool QLocalServer::waitForNewConnection(int msec, bool *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalServer20waitForNewConnectionEiPb(
    QLocalServer *self,
    int msec,
    bool *timedOut) {
  return self->waitForNewConnection(msec, timedOut);
}

//  void QLocalServer::setListenBacklogSize(int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer20setListenBacklogSizeEi(
    QLocalServer *self,
    int size) {
  self->setListenBacklogSize(size);
}

//  int QLocalServer::listenBacklogSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QLocalServer17listenBacklogSizeEv(const QLocalServer *self) {
  return self->listenBacklogSize();
}

//  void QLocalServer::setSocketOptions(SocketOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer16setSocketOptionsE6QFlagsINS_12SocketOptionEE(
    QLocalServer *self,
    int options) {
  self->setSocketOptions(
      QFlags<QLocalServer::SocketOption>::fromInt(options));
}

//  SocketOptions QLocalServer::socketOptions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QLocalServer13socketOptionsEv(const QLocalServer *self) {
  return static_cast<int>(self->socketOptions().toInt());
}

//  QBindable<SocketOptions> QLocalServer::bindableSocketOptions()
extern "C" Q_DECL_EXPORT
QBindable<QLocalServer::SocketOptions> *ritual_ZN12QLocalServer21bindableSocketOptionsEv(
    QLocalServer *self) {
  return new QBindable<QLocalServer::SocketOptions>(
      self->bindableSocketOptions());
}

//  qintptr QLocalServer::socketDescriptor() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK12QLocalServer16socketDescriptorEv(
    const QLocalServer *self) {
  return self->socketDescriptor();
}

//  void QLocalServer::incomingConnection(quintptr socketDescriptor)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer18incomingConnectionEy(
    QLocalServer *self,
    quintptr socketDescriptor) {
  self->incomingConnection(socketDescriptor);
}

//  void QLocalServer::addPendingConnection(QLocalSocket *socket)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalServer20addPendingConnectionEP12QLocalSocket(
    QLocalServer *self,
    QLocalSocket *socket) {
  self->addPendingConnection(socket);
}

//  a Python function taken by a CuteQLocalServer, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLocalServer(
    QLocalServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLocalServer *>(self)->take(key, call);
}

//  the method list moc wrote for QLocalServer, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLocalServer() {
  return &QLocalServer::staticMetaObject;
}

//  bool QLocalServer::hasPendingConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QLocalServer21hasPendingConnectionsEv(
    const QLocalServer *self) {
  return self->QLocalServer::hasPendingConnections();
}

//  QLocalSocket *QLocalServer::nextPendingConnection()
extern "C" Q_DECL_EXPORT
QLocalSocket *ritual_own_ZN12QLocalServer21nextPendingConnectionEv(
    QLocalServer *self) {
  return self->QLocalServer::nextPendingConnection();
}

//  void QLocalServer::incomingConnection(quintptr socketDescriptor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QLocalServer18incomingConnectionEy(
    QLocalServer *self,
    quintptr socketDescriptor) {
  static_cast<OwnQLocalServer *>(self)->OwnQLocalServer::incomingConnection(
      socketDescriptor);
}

//  QList<QLocalServer *>::QList()
extern "C" Q_DECL_EXPORT
QList<QLocalServer *> *ritual_list_make_QLocalServer_ptr() {
  return new QList<QLocalServer *>();
}

//  void QList<QLocalServer *>::append(const QLocalServer * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLocalServer_ptr(
    QList<QLocalServer *> *self,
    QLocalServer *element) {
  self->append(element);
}

//  qsizetype QList<QLocalServer *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLocalServer_ptr(
    const QList<QLocalServer *> *self) {
  return self->size();
}

//  const QLocalServer * &QList<QLocalServer *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLocalServer *ritual_list_at_QLocalServer_ptr(
    const QList<QLocalServer *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QLocalServer *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLocalServer_ptr(QList<QLocalServer *> *self) {
  delete self;
}

//  the QMetaType of QList<QLocalServer *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLocalServer_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QLocalServer *>>());
}

//  the QMetaSequence of QList<QLocalServer *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLocalServer_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLocalServer *>>());
}

//  a QBindable<QLocalServer::SocketOptions> a ritual of QLocalServer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocalServer__QBindable_QLocalServer_SocketOptions(
    QBindable<QLocalServer::SocketOptions> *self) {
  delete self;
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)
