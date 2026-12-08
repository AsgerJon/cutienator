//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/framegraphnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/framegraphnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DRender::Render::FrameGraphNode that Python can take functions over in. Every Qt3DRender::Render::FrameGraphNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_FrameGraphNodeCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_FrameGraphNode : public Qt3DRender::Render::FrameGraphNode {
public:
  using Qt3DRender::Render::FrameGraphNode::FrameGraphNode;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_FrameGraphNodeCall0 call = reinterpret_cast<CuteQt3DRender_Render_FrameGraphNodeCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::FrameGraphNode::FrameGraphNode()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode *ritual_ZN10Qt3DRender6Render14FrameGraphNodeC1Ev() {
  return new CuteQt3DRender_Render_FrameGraphNode();
}

//  Qt3DRender::Render::FrameGraphNode::~FrameGraphNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14FrameGraphNodeD1Ev(
    Qt3DRender::Render::FrameGraphNode *self) {
  delete self;
}

//  FrameGraphNodeType Qt3DRender::Render::FrameGraphNode::nodeType() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode::FrameGraphNodeType ritual_ZNK10Qt3DRender6Render14FrameGraphNode8nodeTypeEv(
    const Qt3DRender::Render::FrameGraphNode *self) {
  return self->nodeType();
}

//  void Qt3DRender::Render::FrameGraphNode::setFrameGraphManager(FrameGraphM
//      anager *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14FrameGraphNode20setFrameGraphManagerEPNS0_17FrameGraphManagerE(
    Qt3DRender::Render::FrameGraphNode *self,
    Qt3DRender::Render::FrameGraphManager *manager) {
  self->setFrameGraphManager(manager);
}

//  FrameGraphManager *Qt3DRender::Render::FrameGraphNode::manager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphManager *ritual_ZNK10Qt3DRender6Render14FrameGraphNode7managerEv(
    const Qt3DRender::Render::FrameGraphNode *self) {
  return self->manager();
}

//  void Qt3DRender::Render::FrameGraphNode::setParentId(Qt3DCore::QNodeId
//      parentId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14FrameGraphNode11setParentIdEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::FrameGraphNode *self,
    const Qt3DCore::QNodeId *parentId) {
  self->setParentId(*parentId);
}

//  Qt3DCore::QNodeId Qt3DRender::Render::FrameGraphNode::parentId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render14FrameGraphNode8parentIdEv(
    const Qt3DRender::Render::FrameGraphNode *self) {
  return new Qt3DCore::QNodeId(self->parentId());
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::FrameGraphNode::childrenIds() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render14FrameGraphNode11childrenIdsEv(
    const Qt3DRender::Render::FrameGraphNode *self) {
  return new QList<Qt3DCore::QNodeId>(self->childrenIds());
}

//  FrameGraphNode *Qt3DRender::Render::FrameGraphNode::parent() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode *ritual_ZNK10Qt3DRender6Render14FrameGraphNode6parentEv(
    const Qt3DRender::Render::FrameGraphNode *self) {
  return self->parent();
}

//  QList<FrameGraphNode *> Qt3DRender::Render::FrameGraphNode::children()
//      const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::FrameGraphNode *> *ritual_ZNK10Qt3DRender6Render14FrameGraphNode8childrenEv(
    const Qt3DRender::Render::FrameGraphNode *self) {
  return new QList<Qt3DRender::Render::FrameGraphNode *>(self->children());
}

//  void Qt3DRender::Render::FrameGraphNode::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14FrameGraphNode7cleanupEv(
    Qt3DRender::Render::FrameGraphNode *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14FrameGraphNode16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::FrameGraphNode *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DRender::Render::FrameGraphNode::FrameGraphNode(FrameGraphNodeType
//      nodeType, QBackendNode::Mode mode)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode *ritual_ZN10Qt3DRender6Render14FrameGraphNodeC1ENS1_18FrameGraphNodeTypeEN8Qt3DCore12QBackendNode4ModeE(
    Qt3DRender::Render::FrameGraphNode::FrameGraphNodeType nodeType,
    Qt3DCore::QBackendNode::Mode mode) {
  return new CuteQt3DRender_Render_FrameGraphNode(nodeType, mode);
}

//  a Python function taken by a CuteQt3DRender_Render_FrameGraphNode, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_FrameGraphNode(
    Qt3DRender::Render::FrameGraphNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_FrameGraphNode *>(self)->take(key, call);
}

//  void Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render14FrameGraphNode16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::FrameGraphNode *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  a QList<Qt3DCore::QNodeId> a ritual of Qt3DRender::Render::FrameGraphNode
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_FrameGraphNode__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  a QList<Qt3DRender::Render::FrameGraphNode *> a ritual of
//      Qt3DRender::Render::FrameGraphNode gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_FrameGraphNode__QList_Qt3DRender_Render_FrameGraphNode(
    QList<Qt3DRender::Render::FrameGraphNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member FrameGraphNodeType
//      Qt3DRender::Render::FrameGraphNode::m_nodeType
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode::FrameGraphNodeType ritual_get_10Qt3DRender6Render14FrameGraphNode10m_nodeType(
    Qt3DRender::Render::FrameGraphNode *self) {
  return self->m_nodeType;
}

//  writes the data member FrameGraphNodeType
//      Qt3DRender::Render::FrameGraphNode::m_nodeType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14FrameGraphNode10m_nodeType(
    Qt3DRender::Render::FrameGraphNode *self,
    Qt3DRender::Render::FrameGraphNode::FrameGraphNodeType value) {
  self->m_nodeType = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::FrameGraphNode::m_parentId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render14FrameGraphNode10m_parentId(
    Qt3DRender::Render::FrameGraphNode *self) {
  return &self->m_parentId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::FrameGraphNode::m_parentId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14FrameGraphNode10m_parentId(
    Qt3DRender::Render::FrameGraphNode *self,
    const Qt3DCore::QNodeId *value) {
  self->m_parentId = *value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::FrameGraphNode::m_childrenIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render14FrameGraphNode13m_childrenIds(
    Qt3DRender::Render::FrameGraphNode *self) {
  return &self->m_childrenIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::FrameGraphNode::m_childrenIds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14FrameGraphNode13m_childrenIds(
    Qt3DRender::Render::FrameGraphNode *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_childrenIds = *value;
}

//  reads the data member FrameGraphManager *
//      Qt3DRender::Render::FrameGraphNode::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphManager *ritual_get_10Qt3DRender6Render14FrameGraphNode9m_manager(
    Qt3DRender::Render::FrameGraphNode *self) {
  return self->m_manager;
}

//  writes the data member FrameGraphManager *
//      Qt3DRender::Render::FrameGraphNode::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14FrameGraphNode9m_manager(
    Qt3DRender::Render::FrameGraphNode *self,
    Qt3DRender::Render::FrameGraphManager *value) {
  self->m_manager = value;
}

//  QList<Qt3DRender::Render::FrameGraphNode *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::FrameGraphNode *> *ritual_list_make_Qt3DRender__Render__FrameGraphNode_ptr() {
  return new QList<Qt3DRender::Render::FrameGraphNode *>();
}

//  void QList<Qt3DRender::Render::FrameGraphNode *>::append(const
//      Qt3DRender::Render::FrameGraphNode * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__Render__FrameGraphNode_ptr(
    QList<Qt3DRender::Render::FrameGraphNode *> *self,
    Qt3DRender::Render::FrameGraphNode *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::Render::FrameGraphNode *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__Render__FrameGraphNode_ptr(
    const QList<Qt3DRender::Render::FrameGraphNode *> *self) {
  return self->size();
}

//  const Qt3DRender::Render::FrameGraphNode *
//      &QList<Qt3DRender::Render::FrameGraphNode *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode *ritual_list_at_Qt3DRender__Render__FrameGraphNode_ptr(
    const QList<Qt3DRender::Render::FrameGraphNode *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::Render::FrameGraphNode *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__Render__FrameGraphNode_ptr(
    QList<Qt3DRender::Render::FrameGraphNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::FrameGraphNode, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_FrameGraphNode() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::FrameGraphNode>());
}

//  the QMetaType of QList<Qt3DRender::Render::FrameGraphNode *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__Render__FrameGraphNode_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::Render::FrameGraphNode *>>());
}

//  the QMetaSequence of QList<Qt3DRender::Render::FrameGraphNode *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__Render__FrameGraphNode_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::Render::FrameGraphNode *>>());
}
