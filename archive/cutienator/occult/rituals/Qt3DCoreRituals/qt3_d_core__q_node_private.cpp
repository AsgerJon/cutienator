//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qnode_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A Qt3DCore::QNodePrivate that Python can take functions over in. Every Qt3DCore::QNodePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QNodePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_QNodePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QNodePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QNodePrivate : public Qt3DCore::QNodePrivate {
public:
  using Qt3DCore::QNodePrivate::QNodePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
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

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QNodePrivateCall0 call = reinterpret_cast<CuteQt3DCore_QNodePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QNodePrivateCall1 call = reinterpret_cast<CuteQt3DCore_QNodePrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QNodePrivateCall2 call = reinterpret_cast<CuteQt3DCore_QNodePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QNodePrivate::QNodePrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodePrivate *ritual_ZN8Qt3DCore12QNodePrivateC1Ev() {
  return new CuteQt3DCore_QNodePrivate();
}

//  Qt3DCore::QNodePrivate::~QNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivateD1Ev(Qt3DCore::QNodePrivate *self) {
  delete self;
}

//  void Qt3DCore::QNodePrivate::init(QNode *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate4initEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *parent) {
  self->init(parent);
}

//  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QScene *scene) {
  self->setScene(scene);
}

//  QScene *Qt3DCore::QNodePrivate::scene() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QScene *ritual_ZNK8Qt3DCore12QNodePrivate5sceneEv(
    const Qt3DCore::QNodePrivate *self) {
  return self->scene();
}

//  void Qt3DCore::QNodePrivate::setArbiter(QChangeArbiter *arbiter)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate10setArbiterEPNS_14QChangeArbiterE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QChangeArbiter *arbiter) {
  self->setArbiter(arbiter);
}

//  void Qt3DCore::QNodePrivate::notifyPropertyChange(const char *name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate20notifyPropertyChangeEPKcRK8QVariant(
    Qt3DCore::QNodePrivate *self,
    const char *name,
    const QVariant *value) {
  self->notifyPropertyChange(name, *value);
}

//  void Qt3DCore::QNodePrivate::notifyDynamicPropertyChange(const QByteArray
//      &name, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate27notifyDynamicPropertyChangeERK10QByteArrayRK8QVariant(
    Qt3DCore::QNodePrivate *self,
    const QByteArray *name,
    const QVariant *value) {
  self->notifyDynamicPropertyChange(*name, *value);
}

//  void Qt3DCore::QNodePrivate::insertTree(QNode *treeRoot, int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate10insertTreeEPNS_5QNodeEi(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *treeRoot,
    int depth) {
  self->insertTree(treeRoot, depth);
}

//  void Qt3DCore::QNodePrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate6updateEv(
    Qt3DCore::QNodePrivate *self) {
  self->update();
}

//  void Qt3DCore::QNodePrivate::markDirty(QScene::DirtyNodeSet changes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate9markDirtyE6QFlagsINS_6QScene13DirtyNodeFlagEE(
    Qt3DCore::QNodePrivate *self,
    int changes) {
  self->markDirty(QFlags<Qt3DCore::QScene::DirtyNodeFlag>::fromInt(changes));
}

//  QNode *Qt3DCore::QNodePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZN8Qt3DCore12QNodePrivate6q_funcEv(
    Qt3DCore::QNodePrivate *self) {
  return self->q_func();
}

//  const QNode *Qt3DCore::QNodePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QNode *ritual_ZNK8Qt3DCore12QNodePrivate6q_funcEv(
    const Qt3DCore::QNodePrivate *self) {
  return self->q_func();
}

//  QNodePrivate *Qt3DCore::QNodePrivate::get(QNode *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodePrivate *ritual_ZN8Qt3DCore12QNodePrivate3getEPNS_5QNodeE(
    Qt3DCore::QNode *q) {
  return Qt3DCore::QNodePrivate::get(q);
}

//  const QNodePrivate *Qt3DCore::QNodePrivate::get(const QNode *q)
extern "C" Q_DECL_EXPORT
const Qt3DCore::QNodePrivate *ritual_ZN8Qt3DCore12QNodePrivate3getEPKNS_5QNodeE(
    const Qt3DCore::QNode *q) {
  return Qt3DCore::QNodePrivate::get(q);
}

//  void Qt3DCore::QNodePrivate::nodePtrDeleter(QNode *q)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate14nodePtrDeleterEPNS_5QNodeE(
    Qt3DCore::QNode *q) {
  Qt3DCore::QNodePrivate::nodePtrDeleter(q);
}

//  void Qt3DCore::QNodePrivate::unregisterDestructionHelper(QNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate27unregisterDestructionHelperEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *node) {
  self->unregisterDestructionHelper(node);
}

//  const QMetaObject *Qt3DCore::QNodePrivate::findStaticMetaObject(const
//      QMetaObject *metaObject)
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZN8Qt3DCore12QNodePrivate20findStaticMetaObjectEPK11QMetaObject(
    const QMetaObject *metaObject) {
  return Qt3DCore::QNodePrivate::findStaticMetaObject(metaObject);
}

//  void Qt3DCore::QNodePrivate::_q_postConstructorInit()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate22_q_postConstructorInitEv(
    Qt3DCore::QNodePrivate *self) {
  self->_q_postConstructorInit();
}

//  void Qt3DCore::QNodePrivate::_q_ensureBackendNodeCreated()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate27_q_ensureBackendNodeCreatedEv(
    Qt3DCore::QNodePrivate *self) {
  self->_q_ensureBackendNodeCreated();
}

//  void Qt3DCore::QNodePrivate::createBackendNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate17createBackendNodeEv(
    Qt3DCore::QNodePrivate *self) {
  self->createBackendNode();
}

//  void Qt3DCore::QNodePrivate::notifyDestructionChangesAndRemoveFromScene()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate42notifyDestructionChangesAndRemoveFromSceneEv(
    Qt3DCore::QNodePrivate *self) {
  self->notifyDestructionChangesAndRemoveFromScene();
}

//  void Qt3DCore::QNodePrivate::_q_addChild(QNode *childNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate11_q_addChildEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *childNode) {
  self->_q_addChild(childNode);
}

//  void Qt3DCore::QNodePrivate::_q_removeChild(QNode *childNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate14_q_removeChildEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *childNode) {
  self->_q_removeChild(childNode);
}

//  void Qt3DCore::QNodePrivate::_q_setParentHelper(QNode *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate18_q_setParentHelperEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *parent) {
  self->_q_setParentHelper(parent);
}

//  void Qt3DCore::QNodePrivate::registerNotifiedProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate26registerNotifiedPropertiesEv(
    Qt3DCore::QNodePrivate *self) {
  self->registerNotifiedProperties();
}

//  void Qt3DCore::QNodePrivate::unregisterNotifiedProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate28unregisterNotifiedPropertiesEv(
    Qt3DCore::QNodePrivate *self) {
  self->unregisterNotifiedProperties();
}

//  void Qt3DCore::QNodePrivate::propertyChanged(int propertyIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate15propertyChangedEi(
    Qt3DCore::QNodePrivate *self,
    int propertyIndex) {
  self->propertyChanged(propertyIndex);
}

//  void Qt3DCore::QNodePrivate::setSceneHelper(QNode *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate14setSceneHelperEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *root) {
  self->setSceneHelper(root);
}

//  void Qt3DCore::QNodePrivate::unsetSceneHelper(QNode *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate16unsetSceneHelperEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *root) {
  self->unsetSceneHelper(root);
}

//  void Qt3DCore::QNodePrivate::addEntityComponentToScene(QNode *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12QNodePrivate25addEntityComponentToSceneEPNS_5QNodeE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QNode *root) {
  self->addEntityComponentToScene(root);
}

//  a Python function taken by a CuteQt3DCore_QNodePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QNodePrivate(
    Qt3DCore::QNodePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QNodePrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QScene *scene) {
  self->Qt3DCore::QNodePrivate::setScene(scene);
}

//  void Qt3DCore::QNodePrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore12QNodePrivate6updateEv(
    Qt3DCore::QNodePrivate *self) {
  self->Qt3DCore::QNodePrivate::update();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member QChangeArbiter *
//      Qt3DCore::QNodePrivate::m_changeArbiter
extern "C" Q_DECL_EXPORT
Qt3DCore::QChangeArbiter *ritual_get_8Qt3DCore12QNodePrivate15m_changeArbiter(
    Qt3DCore::QNodePrivate *self) {
  return self->m_changeArbiter;
}

//  writes the data member QChangeArbiter *
//      Qt3DCore::QNodePrivate::m_changeArbiter
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate15m_changeArbiter(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QChangeArbiter *value) {
  self->m_changeArbiter = value;
}

//  reads the data member QMetaObject * Qt3DCore::QNodePrivate::m_typeInfo
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_get_8Qt3DCore12QNodePrivate10m_typeInfo(
    Qt3DCore::QNodePrivate *self) {
  return self->m_typeInfo;
}

//  writes the data member QMetaObject * Qt3DCore::QNodePrivate::m_typeInfo
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate10m_typeInfo(
    Qt3DCore::QNodePrivate *self,
    QMetaObject *value) {
  self->m_typeInfo = value;
}

//  reads the data member QScene * Qt3DCore::QNodePrivate::m_scene
extern "C" Q_DECL_EXPORT
Qt3DCore::QScene *ritual_get_8Qt3DCore12QNodePrivate7m_scene(
    Qt3DCore::QNodePrivate *self) {
  return self->m_scene;
}

//  writes the data member QScene * Qt3DCore::QNodePrivate::m_scene
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate7m_scene(
    Qt3DCore::QNodePrivate *self,
    Qt3DCore::QScene *value) {
  self->m_scene = value;
}

//  reads the data member QNodeId Qt3DCore::QNodePrivate::m_id
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore12QNodePrivate4m_id(
    Qt3DCore::QNodePrivate *self) {
  return &self->m_id;
}

//  writes the data member QNodeId Qt3DCore::QNodePrivate::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate4m_id(
    Qt3DCore::QNodePrivate *self,
    const Qt3DCore::QNodeId *value) {
  self->m_id = *value;
}

//  reads the data member QNodeId Qt3DCore::QNodePrivate::m_parentId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore12QNodePrivate10m_parentId(
    Qt3DCore::QNodePrivate *self) {
  return &self->m_parentId;
}

//  writes the data member QNodeId Qt3DCore::QNodePrivate::m_parentId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate10m_parentId(
    Qt3DCore::QNodePrivate *self,
    const Qt3DCore::QNodeId *value) {
  self->m_parentId = *value;
}

//  reads the data member bool Qt3DCore::QNodePrivate::m_blockNotifications
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore12QNodePrivate20m_blockNotifications(
    Qt3DCore::QNodePrivate *self) {
  return self->m_blockNotifications;
}

//  writes the data member bool Qt3DCore::QNodePrivate::m_blockNotifications
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate20m_blockNotifications(
    Qt3DCore::QNodePrivate *self,
    bool value) {
  self->m_blockNotifications = value;
}

//  reads the data member bool Qt3DCore::QNodePrivate::m_hasBackendNode
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore12QNodePrivate16m_hasBackendNode(
    Qt3DCore::QNodePrivate *self) {
  return self->m_hasBackendNode;
}

//  writes the data member bool Qt3DCore::QNodePrivate::m_hasBackendNode
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate16m_hasBackendNode(
    Qt3DCore::QNodePrivate *self,
    bool value) {
  self->m_hasBackendNode = value;
}

//  reads the data member bool Qt3DCore::QNodePrivate::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore12QNodePrivate9m_enabled(
    Qt3DCore::QNodePrivate *self) {
  return self->m_enabled;
}

//  writes the data member bool Qt3DCore::QNodePrivate::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate9m_enabled(
    Qt3DCore::QNodePrivate *self,
    bool value) {
  self->m_enabled = value;
}

//  reads the data member bool Qt3DCore::QNodePrivate::m_notifiedParent
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore12QNodePrivate16m_notifiedParent(
    Qt3DCore::QNodePrivate *self) {
  return self->m_notifiedParent;
}

//  writes the data member bool Qt3DCore::QNodePrivate::m_notifiedParent
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate16m_notifiedParent(
    Qt3DCore::QNodePrivate *self,
    bool value) {
  self->m_notifiedParent = value;
}

//  reads the data member bool Qt3DCore::QNodePrivate::m_propertyChangesSetup
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore12QNodePrivate22m_propertyChangesSetup(
    Qt3DCore::QNodePrivate *self) {
  return self->m_propertyChangesSetup;
}

//  writes the data member bool
//      Qt3DCore::QNodePrivate::m_propertyChangesSetup
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12QNodePrivate22m_propertyChangesSetup(
    Qt3DCore::QNodePrivate *self,
    bool value) {
  self->m_propertyChangesSetup = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QNodePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QNodePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QNodePrivate>());
}
