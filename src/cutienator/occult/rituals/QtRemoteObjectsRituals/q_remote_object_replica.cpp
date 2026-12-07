//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectreplica.h, Qt 6.12.0. Changes made here are
//  lost.
//  Edited by hand on 2026-12-06: ritual_cute_replica_set_properties, for
//  QRemoteObjectReplica.setProperties.
#include <QtRemoteObjects/qremoteobjectreplica.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QRemoteObjectReplica may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRemoteObjectReplica : QRemoteObjectReplica {
  using QRemoteObjectReplica::initialize;
};

//  A QRemoteObjectReplica that Python can take functions over in. Every QRemoteObjectReplica
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectReplicaCall0)(const void *, QRemoteObjectNode *, int *);
typedef void (*CuteQRemoteObjectReplicaCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectReplicaCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectReplicaCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectReplicaCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectReplicaCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectReplicaCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectReplicaCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectReplicaCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectReplica : public QRemoteObjectReplica {
public:
  using QRemoteObjectReplica::QRemoteObjectReplica;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QRemoteObjectReplica7setNodeEP17QRemoteObjectNode")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectReplica10initializeEv")) {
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

  //  void QRemoteObjectReplica::setNode(QRemoteObjectNode *node)
  void setNode(QRemoteObjectNode *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQRemoteObjectReplicaCall0 call = reinterpret_cast<CuteQRemoteObjectReplicaCall0>(taken[0]);
      call(this, node, &handled);
      if (handled) return;
    }
    QRemoteObjectReplica::setNode(node);
  }

  //  void QRemoteObjectReplica::initialize()
  void initialize() override {
    if (taken[1]) {
      int handled = 0;
      CuteQRemoteObjectReplicaCall1 call = reinterpret_cast<CuteQRemoteObjectReplicaCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QRemoteObjectReplica::initialize();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRemoteObjectReplicaCall2 call = reinterpret_cast<CuteQRemoteObjectReplicaCall2>(taken[2]);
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
      CuteQRemoteObjectReplicaCall3 call = reinterpret_cast<CuteQRemoteObjectReplicaCall3>(taken[3]);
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
      CuteQRemoteObjectReplicaCall4 call = reinterpret_cast<CuteQRemoteObjectReplicaCall4>(taken[4]);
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
      CuteQRemoteObjectReplicaCall5 call = reinterpret_cast<CuteQRemoteObjectReplicaCall5>(taken[5]);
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
      CuteQRemoteObjectReplicaCall6 call = reinterpret_cast<CuteQRemoteObjectReplicaCall6>(taken[6]);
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
      CuteQRemoteObjectReplicaCall7 call = reinterpret_cast<CuteQRemoteObjectReplicaCall7>(taken[7]);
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
      CuteQRemoteObjectReplicaCall8 call = reinterpret_cast<CuteQRemoteObjectReplicaCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectReplica::metaObject();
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
    return QRemoteObjectReplica::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectReplica::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QRemoteObjectReplica10metaObjectEv(
    const QRemoteObjectReplica *self) {
  return self->metaObject();
}

//  void *QRemoteObjectReplica::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QRemoteObjectReplica11qt_metacastEPKc(
    QRemoteObjectReplica *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectReplica::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QRemoteObjectReplica11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectReplica *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectReplica::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QRemoteObjectReplica2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectReplica::tr(s, c, n));
}

//  QRemoteObjectReplica::~QRemoteObjectReplica()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplicaD1Ev(QRemoteObjectReplica *self) {
  delete self;
}

//  bool QRemoteObjectReplica::isReplicaValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QRemoteObjectReplica14isReplicaValidEv(
    const QRemoteObjectReplica *self) {
  return self->isReplicaValid();
}

//  bool QRemoteObjectReplica::waitForSource(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QRemoteObjectReplica13waitForSourceEi(
    QRemoteObjectReplica *self,
    int timeout) {
  return self->waitForSource(timeout);
}

//  bool QRemoteObjectReplica::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QRemoteObjectReplica13isInitializedEv(
    const QRemoteObjectReplica *self) {
  return self->isInitialized();
}

//  State QRemoteObjectReplica::state() const
extern "C" Q_DECL_EXPORT
QRemoteObjectReplica::State ritual_ZNK20QRemoteObjectReplica5stateEv(
    const QRemoteObjectReplica *self) {
  return self->state();
}

//  QRemoteObjectNode *QRemoteObjectReplica::node() const
extern "C" Q_DECL_EXPORT
QRemoteObjectNode *ritual_ZNK20QRemoteObjectReplica4nodeEv(
    const QRemoteObjectReplica *self) {
  return self->node();
}

//  void QRemoteObjectReplica::setNode(QRemoteObjectNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica7setNodeEP17QRemoteObjectNode(
    QRemoteObjectReplica *self,
    QRemoteObjectNode *node) {
  self->setNode(node);
}

//  void QRemoteObjectReplica::initialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica11initializedEv(
    QRemoteObjectReplica *self) {
  self->initialized();
}

//  void QRemoteObjectReplica::notified()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica8notifiedEv(QRemoteObjectReplica *self) {
  self->notified();
}

//  void QRemoteObjectReplica::stateChanged(State state, State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica12stateChangedENS_5StateES0_(
    QRemoteObjectReplica *self,
    QRemoteObjectReplica::State state,
    QRemoteObjectReplica::State oldState) {
  self->stateChanged(state, oldState);
}

//  QRemoteObjectReplica::QRemoteObjectReplica(ConstructorType t)
extern "C" Q_DECL_EXPORT
QRemoteObjectReplica *ritual_ZN20QRemoteObjectReplicaC1ENS_15ConstructorTypeE(
    QRemoteObjectReplica::ConstructorType t) {
  return new CuteQRemoteObjectReplica(t);
}

//  QRemoteObjectReplica::QRemoteObjectReplica(QObjectPrivate &dptr, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectReplica *ritual_ZN20QRemoteObjectReplicaC1ER14QObjectPrivateP7QObject(
    QObjectPrivate *dptr,
    QObject *parent) {
  return new CuteQRemoteObjectReplica(*dptr, parent);
}

//  void QRemoteObjectReplica::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica10initializeEv(
    QRemoteObjectReplica *self) {
  self->initialize();
}

//  void QRemoteObjectReplica::send(QMetaObject::Call call, int index, const
//      QVariantList &args)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica4sendEN11QMetaObject4CallEiRK5QListI8QVariantE(
    QRemoteObjectReplica *self,
    QMetaObject::Call call,
    int index,
    const QList<QVariant> *args) {
  self->send(call, index, *args);
}

//  QRemoteObjectPendingCall
//      QRemoteObjectReplica::sendWithReply(QMetaObject::Call call, int
//      index, const QVariantList &args)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_ZN20QRemoteObjectReplica13sendWithReplyEN11QMetaObject4CallEiRK5QListI8QVariantE(
    QRemoteObjectReplica *self,
    QMetaObject::Call call,
    int index,
    const QList<QVariant> *args) {
  return new QRemoteObjectPendingCall(
      self->sendWithReply(
          call,
          index,
          *args));
}

//  void QRemoteObjectReplica::setProperties(QVariantList &&a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica13setPropertiesEO5QListI8QVariantE(
    QRemoteObjectReplica *self,
    QVariantList *a0) {
  self->setProperties(std::move(*a0));
}

//  void QRemoteObjectReplica::setChild(int i, const QVariant &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica8setChildEiRK8QVariant(
    QRemoteObjectReplica *self,
    int i,
    const QVariant *a1) {
  self->setChild(i, *a1);
}

//  const QVariant QRemoteObjectReplica::propAsVariant(int i) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QRemoteObjectReplica13propAsVariantEi(
    const QRemoteObjectReplica *self,
    int i) {
  return new QVariant(self->propAsVariant(i));
}

//  void QRemoteObjectReplica::persistProperties(const QString &repName,
//      const QByteArray &repSig, const QVariantList &props) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK20QRemoteObjectReplica17persistPropertiesERK7QStringRK10QByteArrayRK5QListI8QVariantE(
    const QRemoteObjectReplica *self,
    const QString *repName,
    const QByteArray *repSig,
    const QList<QVariant> *props) {
  self->persistProperties(*repName, *repSig, *props);
}

//  QVariantList QRemoteObjectReplica::retrieveProperties(const QString
//      &repName, const QByteArray &repSig) const
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZNK20QRemoteObjectReplica18retrievePropertiesERK7QStringRK10QByteArray(
    const QRemoteObjectReplica *self,
    const QString *repName,
    const QByteArray *repSig) {
  return new QList<QVariant>(self->retrieveProperties(*repName, *repSig));
}

//  void QRemoteObjectReplica::initializeNode(QRemoteObjectNode *node, const
//      QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectReplica14initializeNodeEP17QRemoteObjectNodeRK7QString(
    QRemoteObjectReplica *self,
    QRemoteObjectNode *node,
    const QString *name) {
  self->initializeNode(node, *name);
}

//  a Python function taken by a CuteQRemoteObjectReplica, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectReplica(
    QRemoteObjectReplica *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectReplica *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectReplica, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectReplica() {
  return &QRemoteObjectReplica::staticMetaObject;
}

//  void QRemoteObjectReplica::setNode(QRemoteObjectNode *node)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QRemoteObjectReplica7setNodeEP17QRemoteObjectNode(
    QRemoteObjectReplica *self,
    QRemoteObjectNode *node) {
  self->QRemoteObjectReplica::setNode(node);
}

//  void QRemoteObjectReplica::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QRemoteObjectReplica10initializeEv(
    QRemoteObjectReplica *self) {
  static_cast<OwnQRemoteObjectReplica *>(self)->OwnQRemoteObjectReplica::initialize();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<QRemoteObjectReplica *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectReplica *> *ritual_list_make_QRemoteObjectReplica_ptr() {
  return new QList<QRemoteObjectReplica *>();
}

//  void QList<QRemoteObjectReplica *>::append(const QRemoteObjectReplica *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectReplica_ptr(
    QList<QRemoteObjectReplica *> *self,
    QRemoteObjectReplica *element) {
  self->append(element);
}

//  qsizetype QList<QRemoteObjectReplica *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectReplica_ptr(
    const QList<QRemoteObjectReplica *> *self) {
  return self->size();
}

//  const QRemoteObjectReplica * &QList<QRemoteObjectReplica *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QRemoteObjectReplica *ritual_list_at_QRemoteObjectReplica_ptr(
    const QList<QRemoteObjectReplica *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRemoteObjectReplica *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectReplica_ptr(
    QList<QRemoteObjectReplica *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtRemoteObjects/QtRemoteObjects>
#include <QtRemoteObjects/private/qremoteobjectreplica_p.h>

//  reads the data member QSharedPointer<QReplicaImplementationInterface>
//      QRemoteObjectReplica::d_impl
extern "C" Q_DECL_EXPORT
QSharedPointer<QReplicaImplementationInterface> *ritual_get_20QRemoteObjectReplica6d_impl(
    QRemoteObjectReplica *self) {
  return new QSharedPointer<QReplicaImplementationInterface>(self->d_impl);
}

//  writes the data member QSharedPointer<QReplicaImplementationInterface>
//      QRemoteObjectReplica::d_impl
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectReplica6d_impl(
    QRemoteObjectReplica *self,
    const QSharedPointer<QReplicaImplementationInterface> *value) {
  self->d_impl = value ? *value : QSharedPointer<QReplicaImplementationInterface>();
}

//  a QSharedPointer<QReplicaImplementationInterface> Python holds (get)
extern "C" Q_DECL_EXPORT
QReplicaImplementationInterface *ritual_get_QRemoteObjectReplica__qsp_QReplicaImplementationInterface(
    QSharedPointer<QReplicaImplementationInterface> *self) {
  return self->get();
}

//  a QSharedPointer<QReplicaImplementationInterface> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QReplicaImplementationInterface> *ritual_share_QRemoteObjectReplica__qsp_QReplicaImplementationInterface(
    QReplicaImplementationInterface *self) {
  return new QSharedPointer<QReplicaImplementationInterface>(self);
}

//  a QSharedPointer<QReplicaImplementationInterface> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QRemoteObjectReplica__qsp_QReplicaImplementationInterface(
    QSharedPointer<QReplicaImplementationInterface> *self) {
  delete self;
}

//  void QRemoteObjectReplica::setProperties(QVariantList &&a0), written
//  by hand on 2026-12-06, for QRemoteObjectReplica.setProperties: where
//  C++ moves the list in and leaves it empty, Qt is handed a copy, so the
//  list of Python stays as it is. Gives false, and Qt is not called,
//  where the replica has no implementation, as one made as
//  ConstructWithNode before it has a node: Qt would read through nothing.
extern "C" Q_DECL_EXPORT
bool ritual_cute_replica_set_properties(
    QRemoteObjectReplica *self,
    const QVariantList *properties) {
  if (!self->d_impl)
    return false;
  QVariantList copy(*properties);
  self->setProperties(std::move(copy));
  return true;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QRemoteObjectReplica *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectReplica_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectReplica *>>());
}

//  the QMetaSequence of QList<QRemoteObjectReplica *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectReplica_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectReplica *>>());
}
