//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/qabstracthttpserver.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtHttpServer/qabstracthttpserver.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qtcpserver.h>
#include <QtNetwork/qlocalserver.h>
#include <QtNetwork/qhttp2configuration.h>
#include <QtHttpServer/qhttpserverconfiguration.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  A QAbstractHttpServer that Python can take functions over in. Every QAbstractHttpServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQAbstractHttpServerCall0)(const void *, const QHttpServerRequest *, QHttpServerResponder *, int *);
typedef void (*CuteQAbstractHttpServerCall1)(const void *, const QHttpServerRequest *, QHttpServerResponder *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractHttpServerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractHttpServerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractHttpServerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractHttpServerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractHttpServerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractHttpServerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractHttpServerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractHttpServer : public QAbstractHttpServer {
public:
  using QAbstractHttpServer::QAbstractHttpServer;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QAbstractHttpServer13handleRequestERK18QHttpServerRequestR20QHttpServerResponder")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QAbstractHttpServer14missingHandlerERK18QHttpServerRequestR20QHttpServerResponder")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QAbstractHttpServer::handleRequest(const QHttpServerRequest
  //      &request, QHttpServerResponder &responder)
  bool handleRequest(
      const QHttpServerRequest &request,
      QHttpServerResponder &responder) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractHttpServerCall0 call = reinterpret_cast<CuteQAbstractHttpServerCall0>(taken[0]);
      bool given = call(this, &request, &responder, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  void QAbstractHttpServer::missingHandler(const QHttpServerRequest
  //      &request, QHttpServerResponder &responder)
  void missingHandler(
      const QHttpServerRequest &request,
      QHttpServerResponder &responder) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractHttpServerCall1 call = reinterpret_cast<CuteQAbstractHttpServerCall1>(taken[1]);
      call(this, &request, &responder, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractHttpServerCall2 call = reinterpret_cast<CuteQAbstractHttpServerCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractHttpServerCall3 call = reinterpret_cast<CuteQAbstractHttpServerCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstractHttpServerCall4 call = reinterpret_cast<CuteQAbstractHttpServerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstractHttpServerCall5 call = reinterpret_cast<CuteQAbstractHttpServerCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQAbstractHttpServerCall6 call = reinterpret_cast<CuteQAbstractHttpServerCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQAbstractHttpServerCall7 call = reinterpret_cast<CuteQAbstractHttpServerCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQAbstractHttpServerCall8 call = reinterpret_cast<CuteQAbstractHttpServerCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractHttpServer::metaObject();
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
    return QAbstractHttpServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractHttpServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QAbstractHttpServer10metaObjectEv(
    const QAbstractHttpServer *self) {
  return self->metaObject();
}

//  void *QAbstractHttpServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QAbstractHttpServer11qt_metacastEPKc(
    QAbstractHttpServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractHttpServer::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QAbstractHttpServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractHttpServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractHttpServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QAbstractHttpServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractHttpServer::tr(s, c, n));
}

//  QAbstractHttpServer::~QAbstractHttpServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractHttpServerD1Ev(QAbstractHttpServer *self) {
  delete self;
}

//  QList<quint16> QAbstractHttpServer::serverPorts() const
extern "C" Q_DECL_EXPORT
QList<quint16> *ritual_ZNK19QAbstractHttpServer11serverPortsEv(
    const QAbstractHttpServer *self) {
  return new QList<quint16>(self->serverPorts());
}

//  bool QAbstractHttpServer::bind(QTcpServer *server)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractHttpServer4bindEP10QTcpServer(
    QAbstractHttpServer *self,
    QTcpServer *server) {
  return self->bind(server);
}

//  QList<QTcpServer *> QAbstractHttpServer::servers() const
extern "C" Q_DECL_EXPORT
QList<QTcpServer *> *ritual_ZNK19QAbstractHttpServer7serversEv(
    const QAbstractHttpServer *self) {
  return new QList<QTcpServer *>(self->servers());
}

#if QT_CONFIG(localserver)
//  bool QAbstractHttpServer::bind(QLocalServer *server)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractHttpServer4bindEP12QLocalServer(
    QAbstractHttpServer *self,
    QLocalServer *server) {
  return self->bind(server);
}
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
//  QList<QLocalServer *> QAbstractHttpServer::localServers() const
extern "C" Q_DECL_EXPORT
QList<QLocalServer *> *ritual_ZNK19QAbstractHttpServer12localServersEv(
    const QAbstractHttpServer *self) {
  return new QList<QLocalServer *>(self->localServers());
}
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(ssl)
//  QHttp2Configuration QAbstractHttpServer::http2Configuration() const
extern "C" Q_DECL_EXPORT
QHttp2Configuration *ritual_ZNK19QAbstractHttpServer18http2ConfigurationEv(
    const QAbstractHttpServer *self) {
  return new QHttp2Configuration(self->http2Configuration());
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  void QAbstractHttpServer::setHttp2Configuration(const QHttp2Configuration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractHttpServer21setHttp2ConfigurationERK19QHttp2Configuration(
    QAbstractHttpServer *self,
    const QHttp2Configuration *configuration) {
  self->setHttp2Configuration(*configuration);
}
#endif  // QT_CONFIG(ssl)

//  void QAbstractHttpServer::setConfiguration(const QHttpServerConfiguration
//      &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractHttpServer16setConfigurationERK24QHttpServerConfiguration(
    QAbstractHttpServer *self,
    const QHttpServerConfiguration *config) {
  self->setConfiguration(*config);
}

//  QHttpServerConfiguration QAbstractHttpServer::configuration() const
extern "C" Q_DECL_EXPORT
QHttpServerConfiguration *ritual_ZNK19QAbstractHttpServer13configurationEv(
    const QAbstractHttpServer *self) {
  return new QHttpServerConfiguration(self->configuration());
}

//  bool QAbstractHttpServer::handleRequest(const QHttpServerRequest
//      &request, QHttpServerResponder &responder)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractHttpServer13handleRequestERK18QHttpServerRequestR20QHttpServerResponder(
    QAbstractHttpServer *self,
    const QHttpServerRequest *request,
    QHttpServerResponder *responder) {
  return self->handleRequest(*request, *responder);
}

//  void QAbstractHttpServer::missingHandler(const QHttpServerRequest
//      &request, QHttpServerResponder &responder)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractHttpServer14missingHandlerERK18QHttpServerRequestR20QHttpServerResponder(
    QAbstractHttpServer *self,
    const QHttpServerRequest *request,
    QHttpServerResponder *responder) {
  self->missingHandler(*request, *responder);
}

//  QAbstractHttpServerPrivate *QAbstractHttpServer::d_func()
extern "C" Q_DECL_EXPORT
QAbstractHttpServerPrivate *ritual_ZN19QAbstractHttpServer6d_funcEv(
    QAbstractHttpServer *self) {
  return self->d_func();
}

//  const QAbstractHttpServerPrivate *QAbstractHttpServer::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractHttpServerPrivate *ritual_ZNK19QAbstractHttpServer6d_funcEv(
    const QAbstractHttpServer *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAbstractHttpServer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractHttpServer(
    QAbstractHttpServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractHttpServer *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractHttpServer, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractHttpServer() {
  return &QAbstractHttpServer::staticMetaObject;
}

//  a QList<quint16> a ritual of QAbstractHttpServer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractHttpServer__QList_quint16(QList<quint16> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractHttpServer::QAbstractHttpServer(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractHttpServer *ritual_ZN19QAbstractHttpServerC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractHttpServer(parent);
}

//  QAbstractHttpServer::QAbstractHttpServer(QAbstractHttpServerPrivate &dd,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractHttpServer *ritual_ZN19QAbstractHttpServerC1ER26QAbstractHttpServerPrivateP7QObject(
    QAbstractHttpServerPrivate *dd,
    QObject *parent) {
  return new CuteQAbstractHttpServer(*dd, parent);
}
