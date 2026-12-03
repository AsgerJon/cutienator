//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qbluetoothservicediscoveryagent.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtBluetooth/qbluetoothservicediscoveryagent.h>
#include <QtCore/qstring.h>
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtBluetooth/qbluetoothserviceinfo.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QBluetoothServiceDiscoveryAgent that Python can take functions over in. Every QBluetoothServiceDiscoveryAgent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothServiceDiscoveryAgentCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBluetoothServiceDiscoveryAgentCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceDiscoveryAgentCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceDiscoveryAgentCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceDiscoveryAgentCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceDiscoveryAgentCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBluetoothServiceDiscoveryAgentCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBluetoothServiceDiscoveryAgent : public QBluetoothServiceDiscoveryAgent {
public:
  using QBluetoothServiceDiscoveryAgent::QBluetoothServiceDiscoveryAgent;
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
      CuteQBluetoothServiceDiscoveryAgentCall0 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall0>(taken[0]);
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
      CuteQBluetoothServiceDiscoveryAgentCall1 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall1>(taken[1]);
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
      CuteQBluetoothServiceDiscoveryAgentCall2 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall2>(taken[2]);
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
      CuteQBluetoothServiceDiscoveryAgentCall3 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall3>(taken[3]);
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
      CuteQBluetoothServiceDiscoveryAgentCall4 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall4>(taken[4]);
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
      CuteQBluetoothServiceDiscoveryAgentCall5 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall5>(taken[5]);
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
      CuteQBluetoothServiceDiscoveryAgentCall6 call = reinterpret_cast<CuteQBluetoothServiceDiscoveryAgentCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBluetoothServiceDiscoveryAgent::metaObject();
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
    return QBluetoothServiceDiscoveryAgent::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBluetoothServiceDiscoveryAgent::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QBluetoothServiceDiscoveryAgent10metaObjectEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return self->metaObject();
}

//  void *QBluetoothServiceDiscoveryAgent::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QBluetoothServiceDiscoveryAgent11qt_metacastEPKc(
    QBluetoothServiceDiscoveryAgent *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBluetoothServiceDiscoveryAgent::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QBluetoothServiceDiscoveryAgent11qt_metacallEN11QMetaObject4CallEiPPv(
    QBluetoothServiceDiscoveryAgent *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBluetoothServiceDiscoveryAgent::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QBluetoothServiceDiscoveryAgent2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBluetoothServiceDiscoveryAgent::tr(s, c, n));
}

//  QBluetoothServiceDiscoveryAgentPrivate
//      *QBluetoothServiceDiscoveryAgent::d_func()
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgentPrivate *ritual_ZN31QBluetoothServiceDiscoveryAgent6d_funcEv(
    QBluetoothServiceDiscoveryAgent *self) {
  return self->d_func();
}

//  const QBluetoothServiceDiscoveryAgentPrivate
//      *QBluetoothServiceDiscoveryAgent::d_func() const
extern "C" Q_DECL_EXPORT
const QBluetoothServiceDiscoveryAgentPrivate *ritual_ZNK31QBluetoothServiceDiscoveryAgent6d_funcEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return self->d_func();
}

//  QBluetoothServiceDiscoveryAgent::QBluetoothServiceDiscoveryAgent(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent *ritual_ZN31QBluetoothServiceDiscoveryAgentC1EP7QObject(
    QObject *parent) {
  return new CuteQBluetoothServiceDiscoveryAgent(parent);
}

//  QBluetoothServiceDiscoveryAgent::QBluetoothServiceDiscoveryAgent(const
//      QBluetoothAddress &deviceAdapter, QObject *parent)
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent *ritual_ZN31QBluetoothServiceDiscoveryAgentC1ERK17QBluetoothAddressP7QObject(
    const QBluetoothAddress *deviceAdapter,
    QObject *parent) {
  return new CuteQBluetoothServiceDiscoveryAgent(*deviceAdapter, parent);
}

//  QBluetoothServiceDiscoveryAgent::~QBluetoothServiceDiscoveryAgent()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgentD1Ev(
    QBluetoothServiceDiscoveryAgent *self) {
  delete self;
}

//  bool QBluetoothServiceDiscoveryAgent::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QBluetoothServiceDiscoveryAgent8isActiveEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return self->isActive();
}

//  Error QBluetoothServiceDiscoveryAgent::error() const
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent::Error ritual_ZNK31QBluetoothServiceDiscoveryAgent5errorEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return self->error();
}

//  QString QBluetoothServiceDiscoveryAgent::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK31QBluetoothServiceDiscoveryAgent11errorStringEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return new QString(self->errorString());
}

//  QList<QBluetoothServiceInfo>
//      QBluetoothServiceDiscoveryAgent::discoveredServices() const
extern "C" Q_DECL_EXPORT
QList<QBluetoothServiceInfo> *ritual_ZNK31QBluetoothServiceDiscoveryAgent18discoveredServicesEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return new QList<QBluetoothServiceInfo>(self->discoveredServices());
}

//  void QBluetoothServiceDiscoveryAgent::setUuidFilter(const
//      QList<QBluetoothUuid> &uuids)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent13setUuidFilterERK5QListI14QBluetoothUuidE(
    QBluetoothServiceDiscoveryAgent *self,
    const QList<QBluetoothUuid> *uuids) {
  self->setUuidFilter(*uuids);
}

//  void QBluetoothServiceDiscoveryAgent::setUuidFilter(const QBluetoothUuid
//      &uuid)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent13setUuidFilterERK14QBluetoothUuid(
    QBluetoothServiceDiscoveryAgent *self,
    const QBluetoothUuid *uuid) {
  self->setUuidFilter(*uuid);
}

//  QList<QBluetoothUuid> QBluetoothServiceDiscoveryAgent::uuidFilter() const
extern "C" Q_DECL_EXPORT
QList<QBluetoothUuid> *ritual_ZNK31QBluetoothServiceDiscoveryAgent10uuidFilterEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return new QList<QBluetoothUuid>(self->uuidFilter());
}

//  bool QBluetoothServiceDiscoveryAgent::setRemoteAddress(const
//      QBluetoothAddress &address)
extern "C" Q_DECL_EXPORT
bool ritual_ZN31QBluetoothServiceDiscoveryAgent16setRemoteAddressERK17QBluetoothAddress(
    QBluetoothServiceDiscoveryAgent *self,
    const QBluetoothAddress *address) {
  return self->setRemoteAddress(*address);
}

//  QBluetoothAddress QBluetoothServiceDiscoveryAgent::remoteAddress() const
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_ZNK31QBluetoothServiceDiscoveryAgent13remoteAddressEv(
    const QBluetoothServiceDiscoveryAgent *self) {
  return new QBluetoothAddress(self->remoteAddress());
}

//  void QBluetoothServiceDiscoveryAgent::start(DiscoveryMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent5startENS_13DiscoveryModeE(
    QBluetoothServiceDiscoveryAgent *self,
    QBluetoothServiceDiscoveryAgent::DiscoveryMode mode) {
  self->start(mode);
}

//  void QBluetoothServiceDiscoveryAgent::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent4stopEv(
    QBluetoothServiceDiscoveryAgent *self) {
  self->stop();
}

//  void QBluetoothServiceDiscoveryAgent::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent5clearEv(
    QBluetoothServiceDiscoveryAgent *self) {
  self->clear();
}

//  void QBluetoothServiceDiscoveryAgent::serviceDiscovered(const
//      QBluetoothServiceInfo &info)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent17serviceDiscoveredERK21QBluetoothServiceInfo(
    QBluetoothServiceDiscoveryAgent *self,
    const QBluetoothServiceInfo *info) {
  self->serviceDiscovered(*info);
}

//  void QBluetoothServiceDiscoveryAgent::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent8finishedEv(
    QBluetoothServiceDiscoveryAgent *self) {
  self->finished();
}

//  void QBluetoothServiceDiscoveryAgent::canceled()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent8canceledEv(
    QBluetoothServiceDiscoveryAgent *self) {
  self->canceled();
}

//  void QBluetoothServiceDiscoveryAgent::errorOccurred(QBluetoothServiceDisc
//      overyAgent::Error error)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QBluetoothServiceDiscoveryAgent13errorOccurredENS_5ErrorE(
    QBluetoothServiceDiscoveryAgent *self,
    QBluetoothServiceDiscoveryAgent::Error error) {
  self->errorOccurred(error);
}

//  a Python function taken by a CuteQBluetoothServiceDiscoveryAgent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBluetoothServiceDiscoveryAgent(
    QBluetoothServiceDiscoveryAgent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBluetoothServiceDiscoveryAgent *>(self)->take(key, call);
}

//  the method list moc wrote for QBluetoothServiceDiscoveryAgent, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBluetoothServiceDiscoveryAgent() {
  return &QBluetoothServiceDiscoveryAgent::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QBluetoothServiceDiscoveryAgentPrivate *
//      QBluetoothServiceDiscoveryAgent::d_ptr
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgentPrivate *ritual_get_31QBluetoothServiceDiscoveryAgent5d_ptr(
    QBluetoothServiceDiscoveryAgent *self) {
  return self->d_ptr;
}

//  writes the data member QBluetoothServiceDiscoveryAgentPrivate *
//      QBluetoothServiceDiscoveryAgent::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_31QBluetoothServiceDiscoveryAgent5d_ptr(
    QBluetoothServiceDiscoveryAgent *self,
    QBluetoothServiceDiscoveryAgentPrivate *value) {
  self->d_ptr = value;
}
