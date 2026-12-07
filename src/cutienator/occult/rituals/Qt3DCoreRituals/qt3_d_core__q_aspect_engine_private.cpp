//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qaspectengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qaspectengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>
#include <QtCore/QList>

//  A Qt3DCore::QAspectEnginePrivate that Python can take functions over in. Every Qt3DCore::QAspectEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQt3DCore_QAspectEnginePrivateCall0)(const void *, const Qt3DCore::QNodeId *, int *);
typedef const QList<Qt3DCore::QNode *> * (*CuteQt3DCore_QAspectEnginePrivateCall1)(const void *, const QList<Qt3DCore::QNodeId> *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QAspectEnginePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QAspectEnginePrivate : public Qt3DCore::QAspectEnginePrivate {
public:
  using Qt3DCore::QAspectEnginePrivate::QAspectEnginePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8Qt3DCore28QAbstractFrontEndNodeManager10lookupNodeENS_7QNodeIdE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8Qt3DCore28QAbstractFrontEndNodeManager11lookupNodesERK5QListINS_7QNodeIdEE")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QNode *Qt3DCore::QAspectEnginePrivate::lookupNode(QNodeId id) const
  Qt3DCore::QNode *lookupNode(Qt3DCore::QNodeId id) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectEnginePrivateCall0 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectEnginePrivateCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &id, &cuteHandled);
      if (cuteHandled) return static_cast<Qt3DCore::QNode *>(cuteGiven);
    }
    return Qt3DCore::QAspectEnginePrivate::lookupNode(id);
  }

  //  QList<QNode *> Qt3DCore::QAspectEnginePrivate::lookupNodes(const
  //      QList<QNodeId> &ids) const
  QList<Qt3DCore::QNode *> lookupNodes(
      const QList<Qt3DCore::QNodeId> &ids) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectEnginePrivateCall1 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectEnginePrivateCall1>(taken[1]);
      const QList<Qt3DCore::QNode *> * cuteGiven = cuteCall(this, &ids, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DCore::QAspectEnginePrivate::lookupNodes(ids);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectEnginePrivateCall2 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectEnginePrivateCall2>(taken[2]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QAspectEnginePrivate::QAspectEnginePrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEnginePrivate *ritual_ZN8Qt3DCore20QAspectEnginePrivateC1Ev() {
  return new CuteQt3DCore_QAspectEnginePrivate();
}

//  Qt3DCore::QAspectEnginePrivate::~QAspectEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivateD1Ev(
    Qt3DCore::QAspectEnginePrivate *self) {
  delete self;
}

//  QAspectEngine *Qt3DCore::QAspectEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine *ritual_ZN8Qt3DCore20QAspectEnginePrivate6q_funcEv(
    Qt3DCore::QAspectEnginePrivate *self) {
  return self->q_func();
}

//  const QAspectEngine *Qt3DCore::QAspectEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QAspectEngine *ritual_ZNK8Qt3DCore20QAspectEnginePrivate6q_funcEv(
    const Qt3DCore::QAspectEnginePrivate *self) {
  return self->q_func();
}

//  void Qt3DCore::QAspectEnginePrivate::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate10initializeEv(
    Qt3DCore::QAspectEnginePrivate *self) {
  self->initialize();
}

//  void Qt3DCore::QAspectEnginePrivate::shutdown()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate8shutdownEv(
    Qt3DCore::QAspectEnginePrivate *self) {
  self->shutdown();
}

//  void Qt3DCore::QAspectEnginePrivate::exitSimulationLoop()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate18exitSimulationLoopEv(
    Qt3DCore::QAspectEnginePrivate *self) {
  self->exitSimulationLoop();
}

//  void Qt3DCore::QAspectEnginePrivate::initNodeTree(QNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate12initNodeTreeEPNS_5QNodeE(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QNode *node) {
  self->initNodeTree(node);
}

//  void Qt3DCore::QAspectEnginePrivate::initNode(QNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate8initNodeEPNS_5QNodeE(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QNode *node) {
  self->initNode(node);
}

//  void Qt3DCore::QAspectEnginePrivate::initEntity(QEntity *entity)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate10initEntityEPNS_7QEntityE(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QEntity *entity) {
  self->initEntity(entity);
}

//  void Qt3DCore::QAspectEnginePrivate::addNode(QNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate7addNodeEPNS_5QNodeE(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QNode *node) {
  self->addNode(node);
}

//  void Qt3DCore::QAspectEnginePrivate::removeNode(QNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAspectEnginePrivate10removeNodeEPNS_5QNodeE(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QNode *node) {
  self->removeNode(node);
}

//  QNode *Qt3DCore::QAspectEnginePrivate::lookupNode(QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZNK8Qt3DCore20QAspectEnginePrivate10lookupNodeENS_7QNodeIdE(
    const Qt3DCore::QAspectEnginePrivate *self,
    const Qt3DCore::QNodeId *id) {
  return self->lookupNode(*id);
}

//  QList<QNode *> Qt3DCore::QAspectEnginePrivate::lookupNodes(const
//      QList<QNodeId> &ids) const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNode *> *ritual_ZNK8Qt3DCore20QAspectEnginePrivate11lookupNodesERK5QListINS_7QNodeIdEE(
    const Qt3DCore::QAspectEnginePrivate *self,
    const QList<Qt3DCore::QNodeId> *ids) {
  return new QList<Qt3DCore::QNode *>(self->lookupNodes(*ids));
}

//  QAspectEnginePrivate *Qt3DCore::QAspectEnginePrivate::get(QAspectEngine
//      *engine)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEnginePrivate *ritual_ZN8Qt3DCore20QAspectEnginePrivate3getEPNS_13QAspectEngineE(
    Qt3DCore::QAspectEngine *engine) {
  return Qt3DCore::QAspectEnginePrivate::get(engine);
}

//  Qt3DCore::QAspectEnginePrivate as the
//      Qt3DCore::QAbstractFrontEndNodeManager it is built on
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractFrontEndNodeManager *ritual_cast_Qt3DCore_QAspectEnginePrivate_Qt3DCore_QAbstractFrontEndNodeManager(
    Qt3DCore::QAspectEnginePrivate *self) {
  return static_cast<Qt3DCore::QAbstractFrontEndNodeManager *>(self);
}

//  a Python function taken by a CuteQt3DCore_QAspectEnginePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAspectEnginePrivate(
    Qt3DCore::QAspectEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAspectEnginePrivate *>(self)->take(key, call);
}

//  QNode *Qt3DCore::QAspectEnginePrivate::lookupNode(QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_own_ZNK8Qt3DCore20QAspectEnginePrivate10lookupNodeENS_7QNodeIdE(
    const Qt3DCore::QAspectEnginePrivate *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DCore::QAspectEnginePrivate::lookupNode(*id);
}

//  a QList<Qt3DCore::QNode *> a ritual of Qt3DCore::QAspectEnginePrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QAspectEnginePrivate__QList_Qt3DCore_QNode(
    QList<Qt3DCore::QNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/private/qaspectfactory_p.h>
#include <Qt3DCore/qabstractaspect.h>

//  reads the data member QAspectFactory
//      Qt3DCore::QAspectEnginePrivate::m_factory
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectFactory *ritual_get_8Qt3DCore20QAspectEnginePrivate9m_factory(
    Qt3DCore::QAspectEnginePrivate *self) {
  return &self->m_factory;
}

//  writes the data member QAspectFactory
//      Qt3DCore::QAspectEnginePrivate::m_factory
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate9m_factory(
    Qt3DCore::QAspectEnginePrivate *self,
    const Qt3DCore::QAspectFactory *value) {
  self->m_factory = *value;
}

//  reads the data member QAspectManager *
//      Qt3DCore::QAspectEnginePrivate::m_aspectManager
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectManager *ritual_get_8Qt3DCore20QAspectEnginePrivate15m_aspectManager(
    Qt3DCore::QAspectEnginePrivate *self) {
  return self->m_aspectManager;
}

//  writes the data member QAspectManager *
//      Qt3DCore::QAspectEnginePrivate::m_aspectManager
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate15m_aspectManager(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QAspectManager *value) {
  self->m_aspectManager = value;
}

//  reads the data member QScene * Qt3DCore::QAspectEnginePrivate::m_scene
extern "C" Q_DECL_EXPORT
Qt3DCore::QScene *ritual_get_8Qt3DCore20QAspectEnginePrivate7m_scene(
    Qt3DCore::QAspectEnginePrivate *self) {
  return self->m_scene;
}

//  writes the data member QScene * Qt3DCore::QAspectEnginePrivate::m_scene
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate7m_scene(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QScene *value) {
  self->m_scene = value;
}

//  reads the data member QList<QAbstractAspect *>
//      Qt3DCore::QAspectEnginePrivate::m_aspects
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAbstractAspect *> *ritual_get_8Qt3DCore20QAspectEnginePrivate9m_aspects(
    Qt3DCore::QAspectEnginePrivate *self) {
  return &self->m_aspects;
}

//  writes the data member QList<QAbstractAspect *>
//      Qt3DCore::QAspectEnginePrivate::m_aspects
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate9m_aspects(
    Qt3DCore::QAspectEnginePrivate *self,
    const QList<Qt3DCore::QAbstractAspect *> *value) {
  self->m_aspects = *value;
}

//  reads the data member bool Qt3DCore::QAspectEnginePrivate::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore20QAspectEnginePrivate13m_initialized(
    Qt3DCore::QAspectEnginePrivate *self) {
  return self->m_initialized;
}

//  writes the data member bool Qt3DCore::QAspectEnginePrivate::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate13m_initialized(
    Qt3DCore::QAspectEnginePrivate *self,
    bool value) {
  self->m_initialized = value;
}

//  reads the data member QAspectEngine::RunMode
//      Qt3DCore::QAspectEnginePrivate::m_runMode
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine::RunMode ritual_get_8Qt3DCore20QAspectEnginePrivate9m_runMode(
    Qt3DCore::QAspectEnginePrivate *self) {
  return self->m_runMode;
}

//  writes the data member QAspectEngine::RunMode
//      Qt3DCore::QAspectEnginePrivate::m_runMode
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate9m_runMode(
    Qt3DCore::QAspectEnginePrivate *self,
    Qt3DCore::QAspectEngine::RunMode value) {
  self->m_runMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QNode *> Qt3DCore::QAspectEnginePrivate::lookupNodes(const
//      QList<QNodeId> &ids) const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNode *> *ritual_own_ZNK8Qt3DCore20QAspectEnginePrivate11lookupNodesERK5QListINS_7QNodeIdEE(
    const Qt3DCore::QAspectEnginePrivate *self,
    const QList<Qt3DCore::QNodeId> *ids) {
  return new QList<Qt3DCore::QNode *>(
      self->Qt3DCore::QAspectEnginePrivate::lookupNodes(
          *ids));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DCore/qentity.h>

//  reads the data member QSharedPointer<QEntity>
//      Qt3DCore::QAspectEnginePrivate::m_root
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QEntity> *ritual_get_8Qt3DCore20QAspectEnginePrivate6m_root(
    Qt3DCore::QAspectEnginePrivate *self) {
  return new QSharedPointer<Qt3DCore::QEntity>(self->m_root);
}

//  writes the data member QSharedPointer<QEntity>
//      Qt3DCore::QAspectEnginePrivate::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QAspectEnginePrivate6m_root(
    Qt3DCore::QAspectEnginePrivate *self,
    const QSharedPointer<Qt3DCore::QEntity> *value) {
  self->m_root = value ? *value : QSharedPointer<Qt3DCore::QEntity>();
}

//  a QSharedPointer<Qt3DCore::QEntity> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_Qt3DCore_QAspectEnginePrivate__qsp_Qt3DCore_QEntity(
    QSharedPointer<Qt3DCore::QEntity> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DCore::QEntity> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QEntity> *ritual_share_Qt3DCore_QAspectEnginePrivate__qsp_Qt3DCore_QEntity(
    Qt3DCore::QEntity *self) {
  return new QSharedPointer<Qt3DCore::QEntity>(self);
}

//  a QSharedPointer<Qt3DCore::QEntity> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QAspectEnginePrivate__qsp_Qt3DCore_QEntity(
    QSharedPointer<Qt3DCore::QEntity> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QAspectEnginePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QAspectEnginePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QAspectEnginePrivate>());
}
