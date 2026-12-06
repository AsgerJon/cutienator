//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3drepeater_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3drepeater_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuick3DRepeater may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DRepeater : QQuick3DRepeater {
  using QQuick3DRepeater::componentComplete;
  using QQuick3DRepeater::itemChange;
  using QQuick3DRepeater::initDelegate;
};

//  A QQuick3DRepeater that Python can take functions over in. Every QQuick3DRepeater
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DRepeaterCall0)(const void *, int *);
typedef void (*CuteQQuick3DRepeaterCall1)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DRepeaterCall2)(const void *, int, QQuick3DNode *, int *);
typedef void (*CuteQQuick3DRepeaterCall3)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRepeaterCall4)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRepeaterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void * (*CuteQQuick3DRepeaterCall6)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DRepeaterCall7)(const void *, int *);
typedef void (*CuteQQuick3DRepeaterCall8)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DRepeaterCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DRepeaterCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRepeaterCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRepeaterCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRepeaterCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DRepeater : public QQuick3DRepeater {
public:
  using QQuick3DRepeater::QQuick3DRepeater;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuick3DRepeater12initDelegateEiP12QQuick3DNode")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[8] = call;
      return true;
    }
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
    return false;
  }

  //  void QQuick3DRepeater::componentComplete()
  void componentComplete() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall0 call = reinterpret_cast<CuteQQuick3DRepeaterCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DRepeater::componentComplete();
  }

  //  void QQuick3DRepeater::itemChange(ItemChange change, const
  //      ItemChangeData &value)
  void itemChange(
      QQuick3DObject::ItemChange change,
      const QQuick3DObject::ItemChangeData &value) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall1 call = reinterpret_cast<CuteQQuick3DRepeaterCall1>(taken[1]);
      call(this, static_cast<int>(change), &value, &handled);
      if (handled) return;
    }
    QQuick3DRepeater::itemChange(change, value);
  }

  //  void QQuick3DRepeater::initDelegate(int a0, QQuick3DNode *a1)
  void initDelegate(int a0, QQuick3DNode *a1) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall2 call = reinterpret_cast<CuteQQuick3DRepeaterCall2>(taken[2]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuick3DRepeater::initDelegate(a0, a1);
  }

  //  void QQuick3DNode::markAllDirty()
  void markAllDirty() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall3 call = reinterpret_cast<CuteQQuick3DRepeaterCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::markAllDirty();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall4 call = reinterpret_cast<CuteQQuick3DRepeaterCall4>(taken[4]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall5 call = reinterpret_cast<CuteQQuick3DRepeaterCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QSSGRenderGraphObject
  //      *QQuick3DNode::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall6 call = reinterpret_cast<CuteQQuick3DRepeaterCall6>(taken[6]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DNode::updateSpatialNode(node);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall7 call = reinterpret_cast<CuteQQuick3DRepeaterCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall8 call = reinterpret_cast<CuteQQuick3DRepeaterCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall9 call = reinterpret_cast<CuteQQuick3DRepeaterCall9>(taken[9]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall10 call = reinterpret_cast<CuteQQuick3DRepeaterCall10>(taken[10]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall11 call = reinterpret_cast<CuteQQuick3DRepeaterCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall12 call = reinterpret_cast<CuteQQuick3DRepeaterCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuick3DRepeaterCall13 call = reinterpret_cast<CuteQQuick3DRepeaterCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DRepeater::metaObject();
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
    return QQuick3DRepeater::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DRepeater::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQuick3DRepeater10metaObjectEv(
    const QQuick3DRepeater *self) {
  return self->metaObject();
}

//  void *QQuick3DRepeater::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQuick3DRepeater11qt_metacastEPKc(
    QQuick3DRepeater *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DRepeater::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQuick3DRepeater11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DRepeater *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DRepeater::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQuick3DRepeater2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DRepeater::tr(s, c, n));
}

//  QQuick3DRepeater::QQuick3DRepeater(QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QQuick3DRepeater *ritual_ZN16QQuick3DRepeaterC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new CuteQQuick3DRepeater(parent);
}

//  QQuick3DRepeater::~QQuick3DRepeater()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeaterD1Ev(QQuick3DRepeater *self) {
  delete self;
}

//  QVariant QQuick3DRepeater::model() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQuick3DRepeater5modelEv(
    const QQuick3DRepeater *self) {
  return new QVariant(self->model());
}

//  void QQuick3DRepeater::setModel(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater8setModelERK8QVariant(
    QQuick3DRepeater *self,
    const QVariant *a0) {
  self->setModel(*a0);
}

//  QQmlComponent *QQuick3DRepeater::delegate() const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK16QQuick3DRepeater8delegateEv(
    const QQuick3DRepeater *self) {
  return self->delegate();
}

//  void QQuick3DRepeater::setDelegate(QQmlComponent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater11setDelegateEP13QQmlComponent(
    QQuick3DRepeater *self,
    QQmlComponent *a0) {
  self->setDelegate(a0);
}

//  int QQuick3DRepeater::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuick3DRepeater5countEv(const QQuick3DRepeater *self) {
  return self->count();
}

//  QQuick3DObject *QQuick3DRepeater::objectAt(int index) const
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_ZNK16QQuick3DRepeater8objectAtEi(
    const QQuick3DRepeater *self,
    int index) {
  return self->objectAt(index);
}

//  QQmlDelegateModel::DelegateModelAccess
//      QQuick3DRepeater::delegateModelAccess() const
extern "C" Q_DECL_EXPORT
QQmlDelegateModel::DelegateModelAccess ritual_ZNK16QQuick3DRepeater19delegateModelAccessEv(
    const QQuick3DRepeater *self) {
  return self->delegateModelAccess();
}

//  void QQuick3DRepeater::setDelegateModelAccess(QQmlDelegateModel::Delegate
//      ModelAccess delegateModelAccess)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater22setDelegateModelAccessEN17QQmlDelegateModel19DelegateModelAccessE(
    QQuick3DRepeater *self,
    QQmlDelegateModel::DelegateModelAccess delegateModelAccess) {
  self->setDelegateModelAccess(delegateModelAccess);
}

//  void QQuick3DRepeater::modelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater12modelChangedEv(QQuick3DRepeater *self) {
  self->modelChanged();
}

//  void QQuick3DRepeater::delegateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater15delegateChangedEv(QQuick3DRepeater *self) {
  self->delegateChanged();
}

//  void QQuick3DRepeater::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater12countChangedEv(QQuick3DRepeater *self) {
  self->countChanged();
}

//  void QQuick3DRepeater::objectAdded(int index, QQuick3DObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater11objectAddedEiP14QQuick3DObject(
    QQuick3DRepeater *self,
    int index,
    QQuick3DObject *object) {
  self->objectAdded(index, object);
}

//  void QQuick3DRepeater::objectRemoved(int index, QQuick3DObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater13objectRemovedEiP14QQuick3DObject(
    QQuick3DRepeater *self,
    int index,
    QQuick3DObject *object) {
  self->objectRemoved(index, object);
}

//  void QQuick3DRepeater::delegateModelAccessChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater26delegateModelAccessChangedEv(
    QQuick3DRepeater *self) {
  self->delegateModelAccessChanged();
}

//  void QQuick3DRepeater::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater5clearEv(QQuick3DRepeater *self) {
  self->clear();
}

//  void QQuick3DRepeater::regenerate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater10regenerateEv(QQuick3DRepeater *self) {
  self->regenerate();
}

//  void QQuick3DRepeater::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater17componentCompleteEv(
    QQuick3DRepeater *self) {
  self->componentComplete();
}

//  void QQuick3DRepeater::itemChange(ItemChange change, const ItemChangeData
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater10itemChangeEN14QQuick3DObject10ItemChangeERKNS0_14ItemChangeDataE(
    QQuick3DRepeater *self,
    QQuick3DObject::ItemChange change,
    const QQuick3DObject::ItemChangeData *value) {
  self->itemChange(change, *value);
}

//  void QQuick3DRepeater::initDelegate(int a0, QQuick3DNode *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater12initDelegateEiP12QQuick3DNode(
    QQuick3DRepeater *self,
    int a0,
    QQuick3DNode *a1) {
  self->initDelegate(a0, a1);
}

//  void QQuick3DRepeater::createdObject(int index, QObject *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater13createdObjectEiP7QObject(
    QQuick3DRepeater *self,
    int index,
    QObject *item) {
  self->createdObject(index, item);
}

//  void QQuick3DRepeater::initObject(int a0, QObject *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater10initObjectEiP7QObject(
    QQuick3DRepeater *self,
    int a0,
    QObject *item) {
  self->initObject(a0, item);
}

//  void QQuick3DRepeater::modelUpdated(const QQmlChangeSet &changeSet, bool
//      reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater12modelUpdatedERK13QQmlChangeSetb(
    QQuick3DRepeater *self,
    const QQmlChangeSet *changeSet,
    bool reset) {
  self->modelUpdated(*changeSet, reset);
}

//  void QQuick3DRepeater::requestItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater12requestItemsEv(QQuick3DRepeater *self) {
  self->requestItems();
}

//  void QQuick3DRepeater::applyDelegateChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater19applyDelegateChangeEv(
    QQuick3DRepeater *self) {
  self->applyDelegateChange();
}

//  QQmlDelegateModel *QQuick3DRepeater::createDelegateModel()
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN16QQuick3DRepeater19createDelegateModelEv(
    QQuick3DRepeater *self) {
  return self->createDelegateModel();
}

//  void QQuick3DRepeater::connectModel(QQmlDelegateModelPointer *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater12connectModelEP24QQmlDelegateModelPointer(
    QQuick3DRepeater *self,
    QQmlDelegateModelPointer *model) {
  self->connectModel(model);
}

//  void QQuick3DRepeater::disconnectModel(QQmlDelegateModelPointer *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DRepeater15disconnectModelEP24QQmlDelegateModelPointer(
    QQuick3DRepeater *self,
    QQmlDelegateModelPointer *model) {
  self->disconnectModel(model);
}

//  a Python function taken by a CuteQQuick3DRepeater, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DRepeater(
    QQuick3DRepeater *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DRepeater *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DRepeater, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DRepeater() {
  return &QQuick3DRepeater::staticMetaObject;
}

//  void QQuick3DRepeater::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQuick3DRepeater17componentCompleteEv(
    QQuick3DRepeater *self) {
  static_cast<OwnQQuick3DRepeater *>(self)->OwnQQuick3DRepeater::componentComplete();
}

//  void QQuick3DRepeater::itemChange(ItemChange change, const ItemChangeData
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQuick3DRepeater10itemChangeEN14QQuick3DObject10ItemChangeERKNS0_14ItemChangeDataE(
    QQuick3DRepeater *self,
    QQuick3DObject::ItemChange change,
    const QQuick3DObject::ItemChangeData *value) {
  static_cast<OwnQQuick3DRepeater *>(self)->OwnQQuick3DRepeater::itemChange(
      change,
      *value);
}

//  void QQuick3DRepeater::initDelegate(int a0, QQuick3DNode *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQuick3DRepeater12initDelegateEiP12QQuick3DNode(
    QQuick3DRepeater *self,
    int a0,
    QQuick3DNode *a1) {
  static_cast<OwnQQuick3DRepeater *>(self)->OwnQQuick3DRepeater::initDelegate(
      a0,
      a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuick3DRepeater::m_itemCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuick3DRepeater11m_itemCount(QQuick3DRepeater *self) {
  return self->m_itemCount;
}

//  writes the data member int QQuick3DRepeater::m_itemCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DRepeater11m_itemCount(
    QQuick3DRepeater *self,
    int value) {
  self->m_itemCount = value;
}

//  reads the data member bool QQuick3DRepeater::m_ownModel
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuick3DRepeater10m_ownModel(QQuick3DRepeater *self) {
  return self->m_ownModel;
}

//  writes the data member bool QQuick3DRepeater::m_ownModel
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DRepeater10m_ownModel(
    QQuick3DRepeater *self,
    bool value) {
  self->m_ownModel = value;
}

//  reads the data member bool QQuick3DRepeater::m_delegateValidated
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuick3DRepeater19m_delegateValidated(
    QQuick3DRepeater *self) {
  return self->m_delegateValidated;
}

//  writes the data member bool QQuick3DRepeater::m_delegateValidated
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DRepeater19m_delegateValidated(
    QQuick3DRepeater *self,
    bool value) {
  self->m_delegateValidated = value;
}

//  reads the data member bool QQuick3DRepeater::m_explicitDelegate
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuick3DRepeater18m_explicitDelegate(
    QQuick3DRepeater *self) {
  return self->m_explicitDelegate;
}

//  writes the data member bool QQuick3DRepeater::m_explicitDelegate
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DRepeater18m_explicitDelegate(
    QQuick3DRepeater *self,
    bool value) {
  self->m_explicitDelegate = value;
}

//  reads the data member bool
//      QQuick3DRepeater::m_explicitDelegateModelAccess
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuick3DRepeater29m_explicitDelegateModelAccess(
    QQuick3DRepeater *self) {
  return self->m_explicitDelegateModelAccess;
}

//  writes the data member bool
//      QQuick3DRepeater::m_explicitDelegateModelAccess
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DRepeater29m_explicitDelegateModelAccess(
    QQuick3DRepeater *self,
    bool value) {
  self->m_explicitDelegateModelAccess = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QQmlInstanceModel>
//      QQuick3DRepeater::m_model
extern "C" Q_DECL_EXPORT
QQmlInstanceModel *ritual_get_16QQuick3DRepeater7m_model(
    QQuick3DRepeater *self) {
  return (self->m_model).data();
}

//  writes the data member QPointer<QQmlInstanceModel>
//      QQuick3DRepeater::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DRepeater7m_model(
    QQuick3DRepeater *self,
    QQmlInstanceModel *value) {
  self->m_model = QPointer<QQmlInstanceModel>(value);
}
