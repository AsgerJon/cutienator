//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectdynamicreplica.h, Qt 6.12.0. Changes made
//  here are lost, save the look at some properties ('cuteChecked'), written
//  by hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtRemoteObjects/qremoteobjectdynamicreplica.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QRemoteObjectDynamicReplica that Python can take functions over in. Every QRemoteObjectDynamicReplica
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectDynamicReplicaCall0)(const void *, QRemoteObjectNode *, int *);
typedef void (*CuteQRemoteObjectDynamicReplicaCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectDynamicReplicaCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectDynamicReplicaCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectDynamicReplicaCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectDynamicReplicaCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectDynamicReplicaCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectDynamicReplicaCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectDynamicReplicaCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectDynamicReplica : public QRemoteObjectDynamicReplica {
public:
  using QRemoteObjectDynamicReplica::QRemoteObjectDynamicReplica;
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
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall0 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall0>(taken[0]);
      cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return;
    }
    QRemoteObjectReplica::setNode(node);
  }

  //  void QRemoteObjectReplica::initialize()
  void initialize() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall1 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRemoteObjectReplica::initialize();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall2 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall3 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall4 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall5 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall6 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall7 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRemoteObjectDynamicReplicaCall8 cuteCall = reinterpret_cast<CuteQRemoteObjectDynamicReplicaCall8>(taken[8]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectDynamicReplica::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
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
    return QRemoteObjectDynamicReplica::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QRemoteObjectDynamicReplica::~QRemoteObjectDynamicReplica()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRemoteObjectDynamicReplicaD1Ev(
    QRemoteObjectDynamicReplica *self) {
  delete self;
}

//  const QMetaObject *QRemoteObjectDynamicReplica::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QRemoteObjectDynamicReplica10metaObjectEv(
    const QRemoteObjectDynamicReplica *self) {
  return self->metaObject();
}

//  void *QRemoteObjectDynamicReplica::qt_metacast(const char *name)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QRemoteObjectDynamicReplica11qt_metacastEPKc(
    QRemoteObjectDynamicReplica *self,
    const char *name) {
  return self->qt_metacast(name);
}

//  int QRemoteObjectDynamicReplica::qt_metacall(QMetaObject::Call call, int
//      id, void **argv)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QRemoteObjectDynamicReplica11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectDynamicReplica *self,
    QMetaObject::Call call,
    int id,
    void **argv) {
  return self->qt_metacall(call, id, argv);
}

//  a Python function taken by a CuteQRemoteObjectDynamicReplica, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectDynamicReplica(
    QRemoteObjectDynamicReplica *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectDynamicReplica *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectDynamicReplica, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectDynamicReplica() {
  return &QRemoteObjectDynamicReplica::staticMetaObject;
}
