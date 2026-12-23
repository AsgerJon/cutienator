//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectregistry.h, Qt 6.12.0. Changes made here are
//  lost, save the look at some properties ('cuteChecked'), written by hand
//  on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtRemoteObjects/qremoteobjectregistry.h>
#include <QtCore/qstring.h>
#include <QtRemoteObjects/qtremoteobjectglobal.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QBindable>
#include <QtRemoteObjects/QRemoteObjectSourceLocations>

//  A QRemoteObjectRegistry that Python can take functions over in. Every QRemoteObjectRegistry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectRegistryCall0)(const void *, QRemoteObjectNode *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectRegistryCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectRegistryCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectRegistry : public QRemoteObjectRegistry {
public:
  using QRemoteObjectRegistry::QRemoteObjectRegistry;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QRemoteObjectReplica7setNodeEP17QRemoteObjectNode")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QRemoteObjectReplica::setNode(QRemoteObjectNode *node)
  void setNode(QRemoteObjectNode *node) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall0 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall0>(taken[0]);
      cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return;
    }
    QRemoteObjectReplica::setNode(node);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall1 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall2 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall3 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall4 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall5 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall6 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRemoteObjectRegistryCall7 cuteCall = reinterpret_cast<CuteQRemoteObjectRegistryCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectRegistry::metaObject();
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
    return QRemoteObjectRegistry::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectRegistry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QRemoteObjectRegistry10metaObjectEv(
    const QRemoteObjectRegistry *self) {
  return self->metaObject();
}

//  void *QRemoteObjectRegistry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QRemoteObjectRegistry11qt_metacastEPKc(
    QRemoteObjectRegistry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectRegistry::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QRemoteObjectRegistry11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectRegistry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectRegistry::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QRemoteObjectRegistry2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectRegistry::tr(s, c, n));
}

//  QRemoteObjectRegistry::~QRemoteObjectRegistry()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistryD1Ev(QRemoteObjectRegistry *self) {
  delete self;
}

//  void QRemoteObjectRegistry::registerMetatypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry17registerMetatypesEv() {
  QRemoteObjectRegistry::registerMetatypes();
}

//  QRemoteObjectSourceLocations QRemoteObjectRegistry::sourceLocations()
//      const
extern "C" Q_DECL_EXPORT
QHash<QString, QRemoteObjectSourceLocationInfo> *ritual_ZNK21QRemoteObjectRegistry15sourceLocationsEv(
    const QRemoteObjectRegistry *self) {
  return new QHash<QString, QRemoteObjectSourceLocationInfo>(
      self->sourceLocations());
}

//  QBindable<QRemoteObjectSourceLocations>
//      QRemoteObjectRegistry::bindableSourceLocations() const
extern "C" Q_DECL_EXPORT
QBindable<QRemoteObjectSourceLocations> *ritual_ZNK21QRemoteObjectRegistry23bindableSourceLocationsEv(
    const QRemoteObjectRegistry *self) {
  return new QBindable<QRemoteObjectSourceLocations>(
      self->bindableSourceLocations());
}

//  void QRemoteObjectRegistry::remoteObjectAdded(const
//      QRemoteObjectSourceLocation &entry)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry17remoteObjectAddedERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectRegistry *self,
    const QRemoteObjectSourceLocation *entry) {
  self->remoteObjectAdded(*entry);
}

//  void QRemoteObjectRegistry::remoteObjectRemoved(const
//      QRemoteObjectSourceLocation &entry)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry19remoteObjectRemovedERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectRegistry *self,
    const QRemoteObjectSourceLocation *entry) {
  self->remoteObjectRemoved(*entry);
}

//  void QRemoteObjectRegistry::addSource(const QRemoteObjectSourceLocation
//      &entry)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry9addSourceERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectRegistry *self,
    const QRemoteObjectSourceLocation *entry) {
  self->addSource(*entry);
}

//  void QRemoteObjectRegistry::removeSource(const
//      QRemoteObjectSourceLocation &entry)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry12removeSourceERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectRegistry *self,
    const QRemoteObjectSourceLocation *entry) {
  self->removeSource(*entry);
}

//  void QRemoteObjectRegistry::pushToRegistryIfNeeded()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry22pushToRegistryIfNeededEv(
    QRemoteObjectRegistry *self) {
  self->pushToRegistryIfNeeded();
}

//  void QRemoteObjectRegistry::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectRegistry10initializeEv(
    QRemoteObjectRegistry *self) {
  static_cast<QRemoteObjectReplica *>(self)->initialize();
}

//  a Python function taken by a CuteQRemoteObjectRegistry, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectRegistry(
    QRemoteObjectRegistry *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectRegistry *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectRegistry, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectRegistry() {
  return &QRemoteObjectRegistry::staticMetaObject;
}

//  a QBindable<QRemoteObjectSourceLocations> a ritual of
//      QRemoteObjectRegistry gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRemoteObjectRegistry__QBindable_QRemoteObjectSourceLocations(
    QBindable<QRemoteObjectSourceLocations> *self) {
  delete self;
}
