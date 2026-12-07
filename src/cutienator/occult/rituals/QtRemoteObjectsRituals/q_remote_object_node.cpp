//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand: 'ritual_callback_ZN17QRemoteObjectNode22regist
//  erExternalSchemaERK7QStringSt8functionIFv4QUrlEE'. Kept as it is when the
//  generator runs again.
//  Edited by hand on 2026-12-06: ritual_cute_register_external_schema, for
//  QRemoteObjectNode.registerExternalSchema.
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qstringview.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QString>
#include <QtRemoteObjects/QRemoteObjectNode>
#include <functional>
#include <memory>

//  Only a class built on QRemoteObjectNode may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRemoteObjectNode : QRemoteObjectNode {
  using QRemoteObjectNode::timerEvent;
};

//  A QRemoteObjectNode that Python can take functions over in. Every QRemoteObjectNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectNodeCall0)(const void *, const QString *, int *);
typedef bool (*CuteQRemoteObjectNodeCall1)(const void *, const QUrl *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectNodeCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectNodeCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectNodeCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectNodeCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectNodeCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectNodeCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectNodeCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectNode : public QRemoteObjectNode {
public:
  using QRemoteObjectNode::QRemoteObjectNode;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QRemoteObjectNode7setNameERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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

  //  void QRemoteObjectNode::setName(const QString &name)
  void setName(const QString &name) override {
    if (taken[0]) {
      int handled = 0;
      CuteQRemoteObjectNodeCall0 call = reinterpret_cast<CuteQRemoteObjectNodeCall0>(taken[0]);
      call(this, &name, &handled);
      if (handled) return;
    }
    QRemoteObjectNode::setName(name);
  }

  //  bool QRemoteObjectNode::setRegistryUrl(const QUrl &registryAddress)
  bool setRegistryUrl(const QUrl &registryAddress) override {
    if (taken[1]) {
      int handled = 0;
      CuteQRemoteObjectNodeCall1 call = reinterpret_cast<CuteQRemoteObjectNodeCall1>(taken[1]);
      bool given = call(this, &registryAddress, &handled);
      if (handled) return given;
    }
    return QRemoteObjectNode::setRegistryUrl(registryAddress);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QRemoteObjectNode::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRemoteObjectNodeCall2 call = reinterpret_cast<CuteQRemoteObjectNodeCall2>(taken[2]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QRemoteObjectNode::timerEvent(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQRemoteObjectNodeCall3 call = reinterpret_cast<CuteQRemoteObjectNodeCall3>(taken[3]);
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
      CuteQRemoteObjectNodeCall4 call = reinterpret_cast<CuteQRemoteObjectNodeCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQRemoteObjectNodeCall5 call = reinterpret_cast<CuteQRemoteObjectNodeCall5>(taken[5]);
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
      CuteQRemoteObjectNodeCall6 call = reinterpret_cast<CuteQRemoteObjectNodeCall6>(taken[6]);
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
      CuteQRemoteObjectNodeCall7 call = reinterpret_cast<CuteQRemoteObjectNodeCall7>(taken[7]);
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
      CuteQRemoteObjectNodeCall8 call = reinterpret_cast<CuteQRemoteObjectNodeCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectNode::metaObject();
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
    return QRemoteObjectNode::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectNode::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QRemoteObjectNode10metaObjectEv(
    const QRemoteObjectNode *self) {
  return self->metaObject();
}

//  void *QRemoteObjectNode::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QRemoteObjectNode11qt_metacastEPKc(
    QRemoteObjectNode *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectNode::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QRemoteObjectNode11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectNode *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectNode::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QRemoteObjectNode2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectNode::tr(s, c, n));
}

//  QRemoteObjectNode::QRemoteObjectNode(QObject *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectNode *ritual_ZN17QRemoteObjectNodeC1EP7QObject(
    QObject *parent) {
  return new CuteQRemoteObjectNode(parent);
}

//  QRemoteObjectNode::QRemoteObjectNode(const QUrl &registryAddress, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectNode *ritual_ZN17QRemoteObjectNodeC1ERK4QUrlP7QObject(
    const QUrl *registryAddress,
    QObject *parent) {
  return new CuteQRemoteObjectNode(*registryAddress, parent);
}

//  QRemoteObjectNode::~QRemoteObjectNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNodeD1Ev(QRemoteObjectNode *self) {
  delete self;
}

//  bool QRemoteObjectNode::connectToNode(const QUrl &address)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QRemoteObjectNode13connectToNodeERK4QUrl(
    QRemoteObjectNode *self,
    const QUrl *address) {
  return self->connectToNode(*address);
}

//  void QRemoteObjectNode::addClientSideConnection(QIODevice *ioDevice)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode23addClientSideConnectionEP9QIODevice(
    QRemoteObjectNode *self,
    QIODevice *ioDevice) {
  self->addClientSideConnection(ioDevice);
}

//  void QRemoteObjectNode::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode7setNameERK7QString(
    QRemoteObjectNode *self,
    const QString *name) {
  self->setName(*name);
}

//  QStringList QRemoteObjectNode::instances(QStringView typeName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QRemoteObjectNode9instancesE11QStringView(
    const QRemoteObjectNode *self,
    const QString *typeName) {
  return new QList<QString>(self->instances(QStringView(*typeName)));
}

//  QRemoteObjectDynamicReplica *QRemoteObjectNode::acquireDynamic(const
//      QString &name)
extern "C" Q_DECL_EXPORT
QRemoteObjectDynamicReplica *ritual_ZN17QRemoteObjectNode14acquireDynamicERK7QString(
    QRemoteObjectNode *self,
    const QString *name) {
  return self->acquireDynamic(*name);
}

//  QAbstractItemModelReplica *QRemoteObjectNode::acquireModel(const QString
//      &name, QtRemoteObjects::InitialAction action, const QList<int>
//      &rolesHint)
extern "C" Q_DECL_EXPORT
QAbstractItemModelReplica *ritual_ZN17QRemoteObjectNode12acquireModelERK7QStringN15QtRemoteObjects13InitialActionERK5QListIiE(
    QRemoteObjectNode *self,
    const QString *name,
    QtRemoteObjects::InitialAction action,
    const QList<int> *rolesHint) {
  return self->acquireModel(*name, action, *rolesHint);
}

//  QUrl QRemoteObjectNode::registryUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK17QRemoteObjectNode11registryUrlEv(
    const QRemoteObjectNode *self) {
  return new QUrl(self->registryUrl());
}

//  bool QRemoteObjectNode::setRegistryUrl(const QUrl &registryAddress)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl(
    QRemoteObjectNode *self,
    const QUrl *registryAddress) {
  return self->setRegistryUrl(*registryAddress);
}

//  bool QRemoteObjectNode::waitForRegistry(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QRemoteObjectNode15waitForRegistryEi(
    QRemoteObjectNode *self,
    int timeout) {
  return self->waitForRegistry(timeout);
}

//  const QRemoteObjectRegistry *QRemoteObjectNode::registry() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectRegistry *ritual_ZNK17QRemoteObjectNode8registryEv(
    const QRemoteObjectNode *self) {
  return self->registry();
}

//  QRemoteObjectAbstractPersistedStore *QRemoteObjectNode::persistedStore()
//      const
extern "C" Q_DECL_EXPORT
QRemoteObjectAbstractPersistedStore *ritual_ZNK17QRemoteObjectNode14persistedStoreEv(
    const QRemoteObjectNode *self) {
  return self->persistedStore();
}

//  void
//      QRemoteObjectNode::setPersistedStore(QRemoteObjectAbstractPersistedSt
//      ore *persistedStore)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode17setPersistedStoreEP35QRemoteObjectAbstractPersistedStore(
    QRemoteObjectNode *self,
    QRemoteObjectAbstractPersistedStore *persistedStore) {
  self->setPersistedStore(persistedStore);
}

//  ErrorCode QRemoteObjectNode::lastError() const
extern "C" Q_DECL_EXPORT
QRemoteObjectNode::ErrorCode ritual_ZNK17QRemoteObjectNode9lastErrorEv(
    const QRemoteObjectNode *self) {
  return self->lastError();
}

//  int QRemoteObjectNode::heartbeatInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QRemoteObjectNode17heartbeatIntervalEv(
    const QRemoteObjectNode *self) {
  return self->heartbeatInterval();
}

//  void QRemoteObjectNode::setHeartbeatInterval(int interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode20setHeartbeatIntervalEi(
    QRemoteObjectNode *self,
    int interval) {
  self->setHeartbeatInterval(interval);
}

//  void QRemoteObjectNode::registerExternalSchema(const QString &schema,
//      RemoteObjectSchemaHandler handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode22registerExternalSchemaERK7QStringSt8functionIFv4QUrlEE(
    QRemoteObjectNode *self,
    const QString *schema,
    const QRemoteObjectNode::RemoteObjectSchemaHandler *handler) {
  self->registerExternalSchema(*schema, *handler);
}

//  void QRemoteObjectNode::remoteObjectAdded(const
//      QRemoteObjectSourceLocation &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode17remoteObjectAddedERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectNode *self,
    const QRemoteObjectSourceLocation *a0) {
  self->remoteObjectAdded(*a0);
}

//  void QRemoteObjectNode::remoteObjectRemoved(const
//      QRemoteObjectSourceLocation &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode19remoteObjectRemovedERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectNode *self,
    const QRemoteObjectSourceLocation *a0) {
  self->remoteObjectRemoved(*a0);
}

//  void QRemoteObjectNode::registryUrlChanged(const QUrl &registryUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode18registryUrlChangedERK4QUrl(
    QRemoteObjectNode *self,
    const QUrl *registryUrl) {
  self->registryUrlChanged(*registryUrl);
}

//  void QRemoteObjectNode::persistedStoreChanged(QRemoteObjectAbstractPersis
//      tedStore *persistedStore)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode21persistedStoreChangedEP35QRemoteObjectAbstractPersistedStore(
    QRemoteObjectNode *self,
    QRemoteObjectAbstractPersistedStore *persistedStore) {
  self->persistedStoreChanged(persistedStore);
}

//  void QRemoteObjectNode::error(QRemoteObjectNode::ErrorCode errorCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode5errorENS_9ErrorCodeE(
    QRemoteObjectNode *self,
    QRemoteObjectNode::ErrorCode errorCode) {
  self->error(errorCode);
}

//  void QRemoteObjectNode::heartbeatIntervalChanged(int heartbeatInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode24heartbeatIntervalChangedEi(
    QRemoteObjectNode *self,
    int heartbeatInterval) {
  self->heartbeatIntervalChanged(heartbeatInterval);
}

//  QRemoteObjectNode::QRemoteObjectNode(QRemoteObjectNodePrivate &a0,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectNode *ritual_ZN17QRemoteObjectNodeC1ER24QRemoteObjectNodePrivateP7QObject(
    QRemoteObjectNodePrivate *a0,
    QObject *parent) {
  return new CuteQRemoteObjectNode(*a0, parent);
}

//  void QRemoteObjectNode::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode10timerEventEP11QTimerEvent(
    QRemoteObjectNode *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

//  void QRemoteObjectNode::initializeReplica(QRemoteObjectReplica *instance,
//      const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode17initializeReplicaEP20QRemoteObjectReplicaRK7QString(
    QRemoteObjectNode *self,
    QRemoteObjectReplica *instance,
    const QString *name) {
  self->initializeReplica(instance, *name);
}

//  void QRemoteObjectNode::persistProperties(const QString &repName, const
//      QByteArray &repSig, const QVariantList &props)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRemoteObjectNode17persistPropertiesERK7QStringRK10QByteArrayRK5QListI8QVariantE(
    QRemoteObjectNode *self,
    const QString *repName,
    const QByteArray *repSig,
    const QList<QVariant> *props) {
  self->persistProperties(*repName, *repSig, *props);
}

//  QVariantList QRemoteObjectNode::retrieveProperties(const QString
//      &repName, const QByteArray &repSig)
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZN17QRemoteObjectNode18retrievePropertiesERK7QStringRK10QByteArray(
    QRemoteObjectNode *self,
    const QString *repName,
    const QByteArray *repSig) {
  return new QList<QVariant>(self->retrieveProperties(*repName, *repSig));
}

//  QRemoteObjectNodePrivate *QRemoteObjectNode::d_func()
extern "C" Q_DECL_EXPORT
QRemoteObjectNodePrivate *ritual_ZN17QRemoteObjectNode6d_funcEv(
    QRemoteObjectNode *self) {
  return self->d_func();
}

//  const QRemoteObjectNodePrivate *QRemoteObjectNode::d_func() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectNodePrivate *ritual_ZNK17QRemoteObjectNode6d_funcEv(
    const QRemoteObjectNode *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQRemoteObjectNode, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectNode(
    QRemoteObjectNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectNode *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectNode, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectNode() {
  return &QRemoteObjectNode::staticMetaObject;
}

//  void QRemoteObjectNode::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QRemoteObjectNode7setNameERK7QString(
    QRemoteObjectNode *self,
    const QString *name) {
  self->QRemoteObjectNode::setName(*name);
}

//  bool QRemoteObjectNode::setRegistryUrl(const QUrl &registryAddress)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl(
    QRemoteObjectNode *self,
    const QUrl *registryAddress) {
  return self->QRemoteObjectNode::setRegistryUrl(*registryAddress);
}

//  void QRemoteObjectNode::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QRemoteObjectNode10timerEventEP11QTimerEvent(
    QRemoteObjectNode *self,
    QTimerEvent *a0) {
  static_cast<OwnQRemoteObjectNode *>(self)->OwnQRemoteObjectNode::timerEvent(
      a0);
}

//  void QRemoteObjectNode::registerExternalSchema(const QString &schema,
//      RemoteObjectSchemaHandler handler)
extern "C" Q_DECL_EXPORT
void ritual_callback_ZN17QRemoteObjectNode22registerExternalSchemaERK7QStringSt8functionIFv4QUrlEE(
    QRemoteObjectNode *self,
    const QString *schema,
    void *call,
    void *context) {
  auto function =
      reinterpret_cast<void (*)(void *, const QUrl *)>(call);
  self->registerExternalSchema(*schema, [function, context](QUrl url) {
    function(context, &url);
  });
}

//  void QRemoteObjectNode::registerExternalSchema(const QString &schema,
//      RemoteObjectSchemaHandler handler), written by hand on 2026-12-06,
//  for QRemoteObjectNode.registerExternalSchema: the handler is a functor
//  of C++ calling 'call' with 'key' and a copy of the QUrl Qt hands it,
//  made with 'new', which Python owns from then on. Qt keeps the handler
//  under the schema until the node goes or another handler of the schema
//  takes its place, and Python its function as long: 'drop' is called
//  with 'key' when the last copy goes, which the shared pointer counts.
extern "C" Q_DECL_EXPORT
void ritual_cute_register_external_schema(
    QRemoteObjectNode *self,
    void (*call)(void *, QUrl *),
    void (*drop)(void *),
    void *key,
    const QString *schema) {
  std::shared_ptr<void> held(key, drop);
  self->registerExternalSchema(*schema, [call, held](QUrl url) {
    call(held.get(), new QUrl(url));
  });
}
