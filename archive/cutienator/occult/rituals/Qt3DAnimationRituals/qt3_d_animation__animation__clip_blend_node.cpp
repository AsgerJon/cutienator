//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/clipblendnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/clipblendnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>
#include <Qt3DCore/Qt3DCore>
#include <QtCore/QList>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/managers_p.h>
#include <Qt3DAnimation/private/clipblendnode_p.h>
#include <Qt3DAnimation/private/backendnode_p.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qbackendnode_p.h>
#include <Qt3DAnimation/private/clipblendnode_p.h>
#include <Qt3DAnimation/qabstractanimationclip.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/backend/managers.cpp, line 31, as _ZNK13Qt3DAnimation9Animation20ClipBlendNodeManager10lookupNodeEN8Qt3DCore7QNodeIdE
namespace Qt3DAnimation::Animation {
inline ClipBlendNode *ClipBlendNodeManager::lookupNode(Qt3DCore::QNodeId id) const
{
    return m_nodes.value(id, nullptr);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/clipblendnode.cpp, line 20, as _ZN13Qt3DAnimation9Animation13ClipBlendNodeD1Ev
namespace Qt3DAnimation::Animation {
inline ClipBlendNode::~ClipBlendNode()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/clipblendnode.cpp, line 24, as _ZN13Qt3DAnimation9Animation13ClipBlendNode23setClipBlendNodeManagerEPNS0_20ClipBlendNodeManagerE
namespace Qt3DAnimation::Animation {
inline void ClipBlendNode::setClipBlendNodeManager(ClipBlendNodeManager *manager)
{
    m_manager = manager;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/clipblendnode.cpp, line 97, as _ZN13Qt3DAnimation9Animation13ClipBlendNode5blendEN8Qt3DCore7QNodeIdE
namespace Qt3DAnimation::Animation {
inline void ClipBlendNode::blend(Qt3DCore::QNodeId animatorId)
{
    // Obtain the clip results from each of the dependencies
    const QList<Qt3DCore::QNodeId> dependencyNodeIds = currentDependencyIds();
    const qsizetype dependencyCount = dependencyNodeIds.size();
    QList<ClipResults> blendData;
    blendData.reserve(dependencyCount);
    for (const auto &dependencyId : dependencyNodeIds) {
        ClipBlendNode *dependencyNode = clipBlendNodeManager()->lookupNode(dependencyId);
        ClipResults blendDataElement = dependencyNode->clipResults(animatorId);
        blendData.push_back(blendDataElement);
    }

    // Ask the blend node to perform the actual blend operation on the data
    // from the dependencies
    ClipResults blendedResults = doBlend(blendData);
    setClipResults(animatorId, blendedResults);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/clipblendnode.cpp, line 34, as _ZN13Qt3DAnimation9Animation13ClipBlendNode14setClipResultsEN8Qt3DCore7QNodeIdERK5QListIfE
namespace Qt3DAnimation::Animation {
inline void ClipBlendNode::setClipResults(Qt3DCore::QNodeId animatorId, const ClipResults &clipResults)
{
    // Do we already have an entry for this animator?
    const qsizetype animatorIndex = m_animatorIds.indexOf(animatorId);
    if (animatorIndex == -1) {
        // Nope, add it
        m_animatorIds.push_back(animatorId);
        m_clipResults.push_back(clipResults);
    } else {
        m_clipResults[animatorIndex] = clipResults;
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/clipblendnode.cpp, line 47, as _ZNK13Qt3DAnimation9Animation13ClipBlendNode11clipResultsEN8Qt3DCore7QNodeIdE
namespace Qt3DAnimation::Animation {
inline ClipResults ClipBlendNode::clipResults(Qt3DCore::QNodeId animatorId) const
{
    const qsizetype animatorIndex = m_animatorIds.indexOf(animatorId);
    if (animatorIndex != -1)
        return m_clipResults[animatorIndex];
    return ClipResults();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 34, as _ZN13Qt3DAnimation9Animation11BackendNode16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DAnimation::Animation {
inline void BackendNode::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    Q_UNUSED(firstTime);

    d_ptr->setEnabled(frontEnd->isEnabled());
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 13, as _ZN13Qt3DAnimation9Animation11BackendNodeC2EN8Qt3DCore12QBackendNode4ModeE
namespace Qt3DAnimation::Animation {
inline BackendNode::BackendNode(Mode mode)
    : Qt3DCore::QBackendNode(mode)
    , m_handler(nullptr)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 19, as _ZN13Qt3DAnimation9Animation11BackendNodeD2Ev
namespace Qt3DAnimation::Animation {
inline BackendNode::~BackendNode()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/clipblendnode.cpp, line 13, as _ZN13Qt3DAnimation9Animation13ClipBlendNodeC1ENS1_9BlendTypeE
namespace Qt3DAnimation::Animation {
inline ClipBlendNode::ClipBlendNode(BlendType blendType)
    : BackendNode(ReadOnly) // Makes sense for now at least
    , m_manager(nullptr)
    , m_blendType(blendType)
{
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::Animation::ClipBlendNode that Python can take functions over in. Every Qt3DAnimation::Animation::ClipBlendNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<Qt3DCore::QNodeId> * (*CuteQt3DAnimation_Animation_ClipBlendNodeCall0)(const void *, int *);
typedef const QList<Qt3DCore::QNodeId> * (*CuteQt3DAnimation_Animation_ClipBlendNodeCall1)(const void *, int *);
typedef double (*CuteQt3DAnimation_Animation_ClipBlendNodeCall2)(const void *, int *);
typedef const QList<float> * (*CuteQt3DAnimation_Animation_ClipBlendNodeCall3)(const void *, const QList<Qt3DAnimation::Animation::ClipResults> *, int *);
typedef void (*CuteQt3DAnimation_Animation_ClipBlendNodeCall4)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DAnimation_Animation_ClipBlendNode : public Qt3DAnimation::Animation::ClipBlendNode {
public:
  using Qt3DAnimation::Animation::ClipBlendNode::ClipBlendNode;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13Qt3DAnimation9Animation13ClipBlendNode16allDependencyIdsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13Qt3DAnimation9Animation13ClipBlendNode20currentDependencyIdsEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13Qt3DAnimation9Animation13ClipBlendNode8durationEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13Qt3DAnimation9Animation13ClipBlendNode7doBlendERK5QListIS2_IfEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  QList<Qt3DCore::QNodeId>
  //      Qt3DAnimation::Animation::ClipBlendNode::allDependencyIds() const
  QList<Qt3DCore::QNodeId> allDependencyIds() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_Animation_ClipBlendNodeCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_Animation_ClipBlendNodeCall0>(taken[0]);
      const QList<Qt3DCore::QNodeId> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<Qt3DCore::QNodeId>();
  }

  //  QList<Qt3DCore::QNodeId>
  //      Qt3DAnimation::Animation::ClipBlendNode::currentDependencyIds()
  //      const
  QList<Qt3DCore::QNodeId> currentDependencyIds() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_Animation_ClipBlendNodeCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_Animation_ClipBlendNodeCall1>(taken[1]);
      const QList<Qt3DCore::QNodeId> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<Qt3DCore::QNodeId>();
  }

  //  double Qt3DAnimation::Animation::ClipBlendNode::duration() const
  double duration() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_Animation_ClipBlendNodeCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_Animation_ClipBlendNodeCall2>(taken[2]);
      double cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return double();
  }

  //  ClipResults Qt3DAnimation::Animation::ClipBlendNode::doBlend(const
  //      QList<ClipResults> &blendData) const
  Qt3DAnimation::Animation::ClipResults doBlend(
      const QList<Qt3DAnimation::Animation::ClipResults> &blendData) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_Animation_ClipBlendNodeCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_Animation_ClipBlendNodeCall3>(taken[3]);
      const QList<float> * cuteGiven = cuteCall(this, &blendData, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DAnimation::Animation::ClipResults();
  }

  //  void Qt3DAnimation::Animation::BackendNode::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_Animation_ClipBlendNodeCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_Animation_ClipBlendNodeCall4>(taken[4]);
      cuteCall(this, frontEnd, firstTime, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DAnimation::Animation::BackendNode::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DAnimation::Animation::ClipBlendNode::~ClipBlendNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13ClipBlendNodeD1Ev(
    Qt3DAnimation::Animation::ClipBlendNode *self) {
  delete self;
}

//  void Qt3DAnimation::Animation::ClipBlendNode::setClipBlendNodeManager(Cli
//      pBlendNodeManager *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13ClipBlendNode23setClipBlendNodeManagerEPNS0_20ClipBlendNodeManagerE(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    Qt3DAnimation::Animation::ClipBlendNodeManager *manager) {
  self->setClipBlendNodeManager(manager);
}

//  ClipBlendNodeManager
//      *Qt3DAnimation::Animation::ClipBlendNode::clipBlendNodeManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipBlendNodeManager *ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode20clipBlendNodeManagerEv(
    const Qt3DAnimation::Animation::ClipBlendNode *self) {
  return self->clipBlendNodeManager();
}

//  void Qt3DAnimation::Animation::ClipBlendNode::blend(Qt3DCore::QNodeId
//      animatorId)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13ClipBlendNode5blendEN8Qt3DCore7QNodeIdE(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    const Qt3DCore::QNodeId *animatorId) {
  self->blend(*animatorId);
}

//  void
//      Qt3DAnimation::Animation::ClipBlendNode::setClipResults(Qt3DCore::QNo
//      deId animatorId, const ClipResults &clipResults)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13ClipBlendNode14setClipResultsEN8Qt3DCore7QNodeIdERK5QListIfE(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    const Qt3DCore::QNodeId *animatorId,
    const Qt3DAnimation::Animation::ClipResults *clipResults) {
  self->setClipResults(*animatorId, *clipResults);
}

//  ClipResults
//      Qt3DAnimation::Animation::ClipBlendNode::clipResults(Qt3DCore::QNodeI
//      d animatorId) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipResults *ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode11clipResultsEN8Qt3DCore7QNodeIdE(
    const Qt3DAnimation::Animation::ClipBlendNode *self,
    const Qt3DCore::QNodeId *animatorId) {
  return new Qt3DAnimation::Animation::ClipResults(
      self->clipResults(
          *animatorId));
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DAnimation::Animation::ClipBlendNode::allDependencyIds() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode16allDependencyIdsEv(
    const Qt3DAnimation::Animation::ClipBlendNode *self) {
  return new QList<Qt3DCore::QNodeId>(self->allDependencyIds());
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DAnimation::Animation::ClipBlendNode::currentDependencyIds() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode20currentDependencyIdsEv(
    const Qt3DAnimation::Animation::ClipBlendNode *self) {
  return new QList<Qt3DCore::QNodeId>(self->currentDependencyIds());
}

//  double Qt3DAnimation::Animation::ClipBlendNode::duration() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode8durationEv(
    const Qt3DAnimation::Animation::ClipBlendNode *self) {
  return self->duration();
}

//  ClipResults Qt3DAnimation::Animation::ClipBlendNode::doBlend(const
//      QList<ClipResults> &blendData) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipResults *ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode7doBlendERK5QListIS2_IfEE(
    const Qt3DAnimation::Animation::ClipBlendNode *self,
    const QList<Qt3DAnimation::Animation::ClipResults> *blendData) {
  return new Qt3DAnimation::Animation::ClipResults(
      self->doBlend(
          *blendData));
}

//  a Python function taken by a CuteQt3DAnimation_Animation_ClipBlendNode,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_Animation_ClipBlendNode(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_Animation_ClipBlendNode *>(self)->take(key, call);
}

//  a Qt3DAnimation::Animation::ClipResults a ritual of
//      Qt3DAnimation::Animation::ClipBlendNode gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_Animation_ClipBlendNode__Qt3DAnimation_Animation_ClipResults(
    Qt3DAnimation::Animation::ClipResults *self) {
  delete self;
}

//  a QList<Qt3DCore::QNodeId> a ritual of
//      Qt3DAnimation::Animation::ClipBlendNode gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_Animation_ClipBlendNode__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ClipBlendNodeManager *
//      Qt3DAnimation::Animation::ClipBlendNode::m_manager
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipBlendNodeManager *ritual_get_13Qt3DAnimation9Animation13ClipBlendNode9m_manager(
    Qt3DAnimation::Animation::ClipBlendNode *self) {
  return self->m_manager;
}

//  writes the data member ClipBlendNodeManager *
//      Qt3DAnimation::Animation::ClipBlendNode::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13ClipBlendNode9m_manager(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    Qt3DAnimation::Animation::ClipBlendNodeManager *value) {
  self->m_manager = value;
}

//  reads the data member BlendType
//      Qt3DAnimation::Animation::ClipBlendNode::m_blendType
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipBlendNode::BlendType ritual_get_13Qt3DAnimation9Animation13ClipBlendNode11m_blendType(
    Qt3DAnimation::Animation::ClipBlendNode *self) {
  return self->m_blendType;
}

//  writes the data member BlendType
//      Qt3DAnimation::Animation::ClipBlendNode::m_blendType
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13ClipBlendNode11m_blendType(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    Qt3DAnimation::Animation::ClipBlendNode::BlendType value) {
  self->m_blendType = value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DAnimation::Animation::ClipBlendNode::m_animatorIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_13Qt3DAnimation9Animation13ClipBlendNode13m_animatorIds(
    Qt3DAnimation::Animation::ClipBlendNode *self) {
  return &self->m_animatorIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DAnimation::Animation::ClipBlendNode::m_animatorIds
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13ClipBlendNode13m_animatorIds(
    Qt3DAnimation::Animation::ClipBlendNode *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_animatorIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DAnimation::Animation::ClipBlendNode::ClipBlendNode(BlendType
//      blendType)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipBlendNode *ritual_ZN13Qt3DAnimation9Animation13ClipBlendNodeC1ENS1_9BlendTypeE(
    Qt3DAnimation::Animation::ClipBlendNode::BlendType blendType) {
  return new CuteQt3DAnimation_Animation_ClipBlendNode(blendType);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::ClipBlendNode, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_ClipBlendNode() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::ClipBlendNode>());
}
