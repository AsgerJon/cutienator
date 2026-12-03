//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugserver_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_debug)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmldebugserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlDebugServer that Python can take functions over in. Every QQmlDebugServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlDebugServerCall0)(const void *, QIODevice *, int *);
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugServerCall1)(const void *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void * (*CuteQQmlDebugServerCall2)(const void *, const QString *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugServerCall3)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugServerCall4)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugServerCall5)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugServerCall6)(const void *, const QString *, QQmlDebugService *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugServerCall7)(const void *, const QString *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugServerCall8)(const void *, const QHash<QString, QVariant> *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDebugServerCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDebugServerCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugServerCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugServerCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugServerCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugServerCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugServerCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlDebugServer : public QQmlDebugServer {
public:
  using QQmlDebugServer::QQmlDebugServer;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QQmlDebugServer9setDeviceEP9QIODevice")) {
      taken[0] = call;
      return true;
    }
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZNK18QQmlDebugConnector12blockingModeEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZNK18QQmlDebugConnector7serviceERK7QString")) {
      taken[2] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector9addEngineEP9QJSEngine")) {
      taken[3] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector12removeEngineEP9QJSEngine")) {
      taken[4] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZNK18QQmlDebugConnector9hasEngineEP9QJSEngine")) {
      taken[5] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector10addServiceERK7QStringP16QQmlDebugService")) {
      taken[6] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector13removeServiceERK7QString")) {
      taken[7] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector4openERK5QHashI7QString8QVariantE")) {
      taken[8] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQmlDebugServer::setDevice(QIODevice *socket)
  void setDevice(QIODevice *socket) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall0 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall0>(taken[0]);
      cuteCall(this, socket, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::blockingMode() const
  bool blockingMode() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall1 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  QQmlDebugService *QQmlDebugConnector::service(const QString &name)
  //      const
  QQmlDebugService *service(const QString &name) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall2 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QQmlDebugService *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugConnector::addEngine(QJSEngine *engine)
  void addEngine(QJSEngine *engine) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall3 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall3>(taken[3]);
      cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugConnector::removeEngine(QJSEngine *engine)
  void removeEngine(QJSEngine *engine) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall4 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall4>(taken[4]);
      cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::hasEngine(QJSEngine *engine) const
  bool hasEngine(QJSEngine *engine) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall5 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::addService(const QString &name,
  //      QQmlDebugService *service)
  bool addService(const QString &name, QQmlDebugService *service) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall6 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &name, service, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::removeService(const QString &name)
  bool removeService(const QString &name) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall7 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::open(const QVariantHash &configuration)
  bool open(const QVariantHash &configuration) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall8 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &configuration, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall9 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall10 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall11 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall12 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall13 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall14 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall14>(taken[14]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQmlDebugServerCall15 cuteCall = reinterpret_cast<CuteQQmlDebugServerCall15>(taken[15]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlDebugServer::metaObject();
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
    return QQmlDebugServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlDebugServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QQmlDebugServer10metaObjectEv(
    const QQmlDebugServer *self) {
  return self->metaObject();
}

//  void *QQmlDebugServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QQmlDebugServer11qt_metacastEPKc(
    QQmlDebugServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlDebugServer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQmlDebugServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlDebugServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlDebugServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlDebugServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlDebugServer::tr(s, c, n));
}

//  QQmlDebugServer::~QQmlDebugServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlDebugServerD1Ev(QQmlDebugServer *self) {
  delete self;
}

//  void QQmlDebugServer::setDevice(QIODevice *socket)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlDebugServer9setDeviceEP9QIODevice(
    QQmlDebugServer *self,
    QIODevice *socket) {
  self->setDevice(socket);
}

//  a Python function taken by a CuteQQmlDebugServer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDebugServer(
    QQmlDebugServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDebugServer *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlDebugServer, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlDebugServer() {
  return &QQmlDebugServer::staticMetaObject;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_debug)

//  QQmlDebugServer::QQmlDebugServer()
extern "C" Q_DECL_EXPORT
QQmlDebugServer *ritual_ZN15QQmlDebugServerC1Ev() {
  return new CuteQQmlDebugServer();
}

#endif  // QT_CONFIG(qml_debug)
