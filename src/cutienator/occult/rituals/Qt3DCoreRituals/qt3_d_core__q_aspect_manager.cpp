//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qaspectmanager_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qaspectmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>

//  A Qt3DCore::QAspectManager that Python can take functions over in. Every Qt3DCore::QAspectManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQt3DCore_QAspectManagerCall0)(const void *, const Qt3DCore::QNodeId *, int *);
typedef const QList<Qt3DCore::QNode *> * (*CuteQt3DCore_QAspectManagerCall1)(const void *, const QList<Qt3DCore::QNodeId> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QAspectManagerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QAspectManagerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectManagerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectManagerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectManagerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectManagerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectManagerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QAspectManager : public Qt3DCore::QAspectManager {
public:
  using Qt3DCore::QAspectManager::QAspectManager;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8Qt3DCore28QAbstractFrontEndNodeManager10lookupNodeENS_7QNodeIdE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8Qt3DCore28QAbstractFrontEndNodeManager11lookupNodesERK5QListINS_7QNodeIdEE")) {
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

  //  QNode *Qt3DCore::QAspectManager::lookupNode(QNodeId id) const
  Qt3DCore::QNode *lookupNode(Qt3DCore::QNodeId id) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectManagerCall0 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &id, &cuteHandled);
      if (cuteHandled) return static_cast<Qt3DCore::QNode *>(cuteGiven);
    }
    return Qt3DCore::QAspectManager::lookupNode(id);
  }

  //  QList<QNode *> Qt3DCore::QAspectManager::lookupNodes(const
  //      QList<QNodeId> &ids) const
  QList<Qt3DCore::QNode *> lookupNodes(
      const QList<Qt3DCore::QNodeId> &ids) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectManagerCall1 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall1>(taken[1]);
      const QList<Qt3DCore::QNode *> * cuteGiven = cuteCall(this, &ids, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DCore::QAspectManager::lookupNodes(ids);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectManagerCall2 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall2>(taken[2]);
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
      CuteQt3DCore_QAspectManagerCall3 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall3>(taken[3]);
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
      CuteQt3DCore_QAspectManagerCall4 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall4>(taken[4]);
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
      CuteQt3DCore_QAspectManagerCall5 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall5>(taken[5]);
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
      CuteQt3DCore_QAspectManagerCall6 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall6>(taken[6]);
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
      CuteQt3DCore_QAspectManagerCall7 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall7>(taken[7]);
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
      CuteQt3DCore_QAspectManagerCall8 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectManagerCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DCore::QAspectManager::metaObject();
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
    return Qt3DCore::QAspectManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QAspectManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore14QAspectManager10metaObjectEv(
    const Qt3DCore::QAspectManager *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QAspectManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore14QAspectManager11qt_metacastEPKc(
    Qt3DCore::QAspectManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QAspectManager::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore14QAspectManager11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QAspectManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QAspectManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore14QAspectManager2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QAspectManager::tr(s, c, n));
}

//  Qt3DCore::QAspectManager::QAspectManager(QAspectEngine *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectManager *ritual_ZN8Qt3DCore14QAspectManagerC1EPNS_13QAspectEngineE(
    Qt3DCore::QAspectEngine *parent) {
  return new CuteQt3DCore_QAspectManager(parent);
}

//  Qt3DCore::QAspectManager::~QAspectManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManagerD1Ev(Qt3DCore::QAspectManager *self) {
  delete self;
}

//  QAspectEngine *Qt3DCore::QAspectManager::engine() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine *ritual_ZNK8Qt3DCore14QAspectManager6engineEv(
    const Qt3DCore::QAspectManager *self) {
  return self->engine();
}

//  QScheduler *Qt3DCore::QAspectManager::scheduler() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QScheduler *ritual_ZNK8Qt3DCore14QAspectManager9schedulerEv(
    const Qt3DCore::QAspectManager *self) {
  return self->scheduler();
}

//  void Qt3DCore::QAspectManager::setRunMode(QAspectEngine::RunMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager10setRunModeENS_13QAspectEngine7RunModeE(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QAspectEngine::RunMode mode) {
  self->setRunMode(mode);
}

//  void Qt3DCore::QAspectManager::enterSimulationLoop()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager19enterSimulationLoopEv(
    Qt3DCore::QAspectManager *self) {
  self->enterSimulationLoop();
}

//  void Qt3DCore::QAspectManager::exitSimulationLoop()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager18exitSimulationLoopEv(
    Qt3DCore::QAspectManager *self) {
  self->exitSimulationLoop();
}

//  bool Qt3DCore::QAspectManager::isShuttingDown() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore14QAspectManager14isShuttingDownEv(
    const Qt3DCore::QAspectManager *self) {
  return self->isShuttingDown();
}

//  void Qt3DCore::QAspectManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager10initializeEv(
    Qt3DCore::QAspectManager *self) {
  self->initialize();
}

//  void Qt3DCore::QAspectManager::shutdown()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager8shutdownEv(
    Qt3DCore::QAspectManager *self) {
  self->shutdown();
}

//  void Qt3DCore::QAspectManager::processFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager12processFrameEv(
    Qt3DCore::QAspectManager *self) {
  self->processFrame();
}

//  void Qt3DCore::QAspectManager::setRootEntity(Qt3DCore::QEntity *root,
//      const QList<QNode *> &nodes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager13setRootEntityEPNS_7QEntityERK5QListIPNS_5QNodeEE(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QEntity *root,
    const QList<Qt3DCore::QNode *> *nodes) {
  self->setRootEntity(root, *nodes);
}

//  void Qt3DCore::QAspectManager::addNodes(const QList<QNode *> &nodes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager8addNodesERK5QListIPNS_5QNodeEE(
    Qt3DCore::QAspectManager *self,
    const QList<Qt3DCore::QNode *> *nodes) {
  self->addNodes(*nodes);
}

//  void Qt3DCore::QAspectManager::removeNodes(const QList<QNode *> &nodes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager11removeNodesERK5QListIPNS_5QNodeEE(
    Qt3DCore::QAspectManager *self,
    const QList<Qt3DCore::QNode *> *nodes) {
  self->removeNodes(*nodes);
}

//  void Qt3DCore::QAspectManager::registerAspect(Qt3DCore::QAbstractAspect
//      *aspect)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager14registerAspectEPNS_15QAbstractAspectE(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QAbstractAspect *aspect) {
  self->registerAspect(aspect);
}

//  void Qt3DCore::QAspectManager::unregisterAspect(Qt3DCore::QAbstractAspect
//      *aspect)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager16unregisterAspectEPNS_15QAbstractAspectE(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QAbstractAspect *aspect) {
  self->unregisterAspect(aspect);
}

//  const QList<QAbstractAspect *> &Qt3DCore::QAspectManager::aspects() const
extern "C" Q_DECL_EXPORT
const QList<Qt3DCore::QAbstractAspect *> *ritual_ZNK8Qt3DCore14QAspectManager7aspectsEv(
    const Qt3DCore::QAspectManager *self) {
  return &(self->aspects());
}

//  QAbstractAspect *Qt3DCore::QAspectManager::aspect(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspect *ritual_ZNK8Qt3DCore14QAspectManager6aspectERK7QString(
    const Qt3DCore::QAspectManager *self,
    const QString *name) {
  return self->aspect(*name);
}

//  QAbstractAspect *Qt3DCore::QAspectManager::aspect(const QMetaObject
//      *metaType) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspect *ritual_ZNK8Qt3DCore14QAspectManager6aspectEPK11QMetaObject(
    const Qt3DCore::QAspectManager *self,
    const QMetaObject *metaType) {
  return self->aspect(metaType);
}

//  QAbstractAspectJobManager *Qt3DCore::QAspectManager::jobManager() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspectJobManager *ritual_ZNK8Qt3DCore14QAspectManager10jobManagerEv(
    const Qt3DCore::QAspectManager *self) {
  return self->jobManager();
}

//  QChangeArbiter *Qt3DCore::QAspectManager::changeArbiter() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QChangeArbiter *ritual_ZNK8Qt3DCore14QAspectManager13changeArbiterEv(
    const Qt3DCore::QAspectManager *self) {
  return self->changeArbiter();
}

//  QServiceLocator *Qt3DCore::QAspectManager::serviceLocator() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QServiceLocator *ritual_ZNK8Qt3DCore14QAspectManager14serviceLocatorEv(
    const Qt3DCore::QAspectManager *self) {
  return self->serviceLocator();
}

//  void
//      Qt3DCore::QAspectManager::setPostConstructorInit(NodePostConstructorI
//      nit *postConstructorInit)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager22setPostConstructorInitEPNS_23NodePostConstructorInitE(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::NodePostConstructorInit *postConstructorInit) {
  self->setPostConstructorInit(postConstructorInit);
}

//  QNode *Qt3DCore::QAspectManager::lookupNode(QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZNK8Qt3DCore14QAspectManager10lookupNodeENS_7QNodeIdE(
    const Qt3DCore::QAspectManager *self,
    const Qt3DCore::QNodeId *id) {
  return self->lookupNode(*id);
}

//  QList<QNode *> Qt3DCore::QAspectManager::lookupNodes(const QList<QNodeId>
//      &ids) const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNode *> *ritual_ZNK8Qt3DCore14QAspectManager11lookupNodesERK5QListINS_7QNodeIdEE(
    const Qt3DCore::QAspectManager *self,
    const QList<Qt3DCore::QNodeId> *ids) {
  return new QList<Qt3DCore::QNode *>(self->lookupNodes(*ids));
}

//  QScene *Qt3DCore::QAspectManager::scene() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QScene *ritual_ZNK8Qt3DCore14QAspectManager5sceneEv(
    const Qt3DCore::QAspectManager *self) {
  return self->scene();
}

//  int Qt3DCore::QAspectManager::jobsInLastFrame() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8Qt3DCore14QAspectManager15jobsInLastFrameEv(
    const Qt3DCore::QAspectManager *self) {
  return self->jobsInLastFrame();
}

//  void Qt3DCore::QAspectManager::dumpJobsOnNextFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager19dumpJobsOnNextFrameEv(
    Qt3DCore::QAspectManager *self) {
  self->dumpJobsOnNextFrame();
}

//  void Qt3DCore::QAspectManager::requestNextFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QAspectManager16requestNextFrameEv(
    Qt3DCore::QAspectManager *self) {
  self->requestNextFrame();
}

//  Qt3DCore::QAspectManager as the Qt3DCore::QAbstractFrontEndNodeManager it
//      is built on
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractFrontEndNodeManager *ritual_cast_Qt3DCore_QAspectManager_Qt3DCore_QAbstractFrontEndNodeManager(
    Qt3DCore::QAspectManager *self) {
  return static_cast<Qt3DCore::QAbstractFrontEndNodeManager *>(self);
}

//  a Python function taken by a CuteQt3DCore_QAspectManager, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAspectManager(
    Qt3DCore::QAspectManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAspectManager *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QAspectManager, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QAspectManager() {
  return &Qt3DCore::QAspectManager::staticMetaObject;
}

//  QNode *Qt3DCore::QAspectManager::lookupNode(QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_own_ZNK8Qt3DCore14QAspectManager10lookupNodeENS_7QNodeIdE(
    const Qt3DCore::QAspectManager *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DCore::QAspectManager::lookupNode(*id);
}

//  a QList<Qt3DCore::QNode *> a ritual of Qt3DCore::QAspectManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QAspectManager__QList_Qt3DCore_QNode(
    QList<Qt3DCore::QNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qabstractaspect.h>
#include <QtCore/qvariant.h>
#include <Qt3DCore/6.12.0/Qt3DCore/private/qabstractaspect_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QAspectEngine * Qt3DCore::QAspectManager::m_engine
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine *ritual_get_8Qt3DCore14QAspectManager8m_engine(
    Qt3DCore::QAspectManager *self) {
  return self->m_engine;
}

//  writes the data member QAspectEngine * Qt3DCore::QAspectManager::m_engine
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager8m_engine(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QAspectEngine *value) {
  self->m_engine = value;
}

//  reads the data member QList<QAbstractAspect *>
//      Qt3DCore::QAspectManager::m_aspects
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAbstractAspect *> *ritual_get_8Qt3DCore14QAspectManager9m_aspects(
    Qt3DCore::QAspectManager *self) {
  return &self->m_aspects;
}

//  writes the data member QList<QAbstractAspect *>
//      Qt3DCore::QAspectManager::m_aspects
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager9m_aspects(
    Qt3DCore::QAspectManager *self,
    const QList<Qt3DCore::QAbstractAspect *> *value) {
  self->m_aspects = *value;
}

//  reads the data member QEntity * Qt3DCore::QAspectManager::m_root
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_8Qt3DCore14QAspectManager6m_root(
    Qt3DCore::QAspectManager *self) {
  return self->m_root;
}

//  writes the data member QEntity * Qt3DCore::QAspectManager::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager6m_root(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QEntity *value) {
  self->m_root = value;
}

//  reads the data member QVariantMap Qt3DCore::QAspectManager::m_data
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_8Qt3DCore14QAspectManager6m_data(
    Qt3DCore::QAspectManager *self) {
  return &self->m_data;
}

//  writes the data member QVariantMap Qt3DCore::QAspectManager::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager6m_data(
    Qt3DCore::QAspectManager *self,
    const QMap<QString, QVariant> *value) {
  self->m_data = *value;
}

//  reads the data member QScheduler * Qt3DCore::QAspectManager::m_scheduler
extern "C" Q_DECL_EXPORT
Qt3DCore::QScheduler *ritual_get_8Qt3DCore14QAspectManager11m_scheduler(
    Qt3DCore::QAspectManager *self) {
  return self->m_scheduler;
}

//  writes the data member QScheduler * Qt3DCore::QAspectManager::m_scheduler
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager11m_scheduler(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QScheduler *value) {
  self->m_scheduler = value;
}

//  reads the data member QAbstractAspectJobManager *
//      Qt3DCore::QAspectManager::m_jobManager
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspectJobManager *ritual_get_8Qt3DCore14QAspectManager12m_jobManager(
    Qt3DCore::QAspectManager *self) {
  return self->m_jobManager;
}

//  writes the data member QAbstractAspectJobManager *
//      Qt3DCore::QAspectManager::m_jobManager
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager12m_jobManager(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QAbstractAspectJobManager *value) {
  self->m_jobManager = value;
}

//  reads the data member QChangeArbiter *
//      Qt3DCore::QAspectManager::m_changeArbiter
extern "C" Q_DECL_EXPORT
Qt3DCore::QChangeArbiter *ritual_get_8Qt3DCore14QAspectManager15m_changeArbiter(
    Qt3DCore::QAspectManager *self) {
  return self->m_changeArbiter;
}

//  writes the data member QChangeArbiter *
//      Qt3DCore::QAspectManager::m_changeArbiter
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager15m_changeArbiter(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QChangeArbiter *value) {
  self->m_changeArbiter = value;
}

//  reads the data member bool
//      Qt3DCore::QAspectManager::m_simulationLoopRunning
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore14QAspectManager23m_simulationLoopRunning(
    Qt3DCore::QAspectManager *self) {
  return self->m_simulationLoopRunning;
}

//  writes the data member bool
//      Qt3DCore::QAspectManager::m_simulationLoopRunning
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager23m_simulationLoopRunning(
    Qt3DCore::QAspectManager *self,
    bool value) {
  self->m_simulationLoopRunning = value;
}

//  reads the data member QAspectEngine::RunMode
//      Qt3DCore::QAspectManager::m_driveMode
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine::RunMode ritual_get_8Qt3DCore14QAspectManager11m_driveMode(
    Qt3DCore::QAspectManager *self) {
  return self->m_driveMode;
}

//  writes the data member QAspectEngine::RunMode
//      Qt3DCore::QAspectManager::m_driveMode
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager11m_driveMode(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::QAspectEngine::RunMode value) {
  self->m_driveMode = value;
}

//  reads the data member QList<NodeTreeChange>
//      Qt3DCore::QAspectManager::m_nodeTreeChanges
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::NodeTreeChange> *ritual_get_8Qt3DCore14QAspectManager17m_nodeTreeChanges(
    Qt3DCore::QAspectManager *self) {
  return &self->m_nodeTreeChanges;
}

//  writes the data member QList<NodeTreeChange>
//      Qt3DCore::QAspectManager::m_nodeTreeChanges
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager17m_nodeTreeChanges(
    Qt3DCore::QAspectManager *self,
    const QList<Qt3DCore::NodeTreeChange> *value) {
  self->m_nodeTreeChanges = *value;
}

//  reads the data member NodePostConstructorInit *
//      Qt3DCore::QAspectManager::m_postConstructorInit
extern "C" Q_DECL_EXPORT
Qt3DCore::NodePostConstructorInit *ritual_get_8Qt3DCore14QAspectManager21m_postConstructorInit(
    Qt3DCore::QAspectManager *self) {
  return self->m_postConstructorInit;
}

//  writes the data member NodePostConstructorInit *
//      Qt3DCore::QAspectManager::m_postConstructorInit
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager21m_postConstructorInit(
    Qt3DCore::QAspectManager *self,
    Qt3DCore::NodePostConstructorInit *value) {
  self->m_postConstructorInit = value;
}

//  reads the data member int Qt3DCore::QAspectManager::m_jobsInLastFrame
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore14QAspectManager17m_jobsInLastFrame(
    Qt3DCore::QAspectManager *self) {
  return self->m_jobsInLastFrame;
}

//  writes the data member int Qt3DCore::QAspectManager::m_jobsInLastFrame
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager17m_jobsInLastFrame(
    Qt3DCore::QAspectManager *self,
    int value) {
  self->m_jobsInLastFrame = value;
}

//  reads the data member bool Qt3DCore::QAspectManager::m_dumpJobs
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore14QAspectManager10m_dumpJobs(
    Qt3DCore::QAspectManager *self) {
  return self->m_dumpJobs;
}

//  writes the data member bool Qt3DCore::QAspectManager::m_dumpJobs
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QAspectManager10m_dumpJobs(
    Qt3DCore::QAspectManager *self,
    bool value) {
  self->m_dumpJobs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QNode *> Qt3DCore::QAspectManager::lookupNodes(const QList<QNodeId>
//      &ids) const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNode *> *ritual_own_ZNK8Qt3DCore14QAspectManager11lookupNodesERK5QListINS_7QNodeIdEE(
    const Qt3DCore::QAspectManager *self,
    const QList<Qt3DCore::QNodeId> *ids) {
  return new QList<Qt3DCore::QNode *>(
      self->Qt3DCore::QAspectManager::lookupNodes(
          *ids));
}
