//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/joint_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/joint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/joint_p.h>
#include <Qt3DRender/private/managers_p.h>
#include <Qt3DCore/QJoint>
#include <Qt3DCore/private/qjoint_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/joint.cpp, line 85, as _ZN10Qt3DRender6Render12JointFunctorC1EPNS0_16AbstractRendererEPNS0_12JointManagerEPNS0_15SkeletonManagerE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline JointFunctor::JointFunctor(AbstractRenderer *renderer,
                           JointManager *jointManager,
                           SkeletonManager *skeletonManager)
    : m_renderer(renderer)
    , m_jointManager(jointManager)
    , m_skeletonManager(skeletonManager)
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/joint.cpp, line 94, as _ZNK10Qt3DRender6Render12JointFunctor6createEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline Qt3DCore::QBackendNode *JointFunctor::create(Qt3DCore::QNodeId id) const
{
    Joint *backend = m_jointManager->getOrCreateResource(id);
    backend->setRenderer(m_renderer);
    backend->setJointManager(m_jointManager);
    backend->setSkeletonManager(m_skeletonManager);
    return backend;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/joint.cpp, line 103, as _ZNK10Qt3DRender6Render12JointFunctor3getEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline Qt3DCore::QBackendNode *JointFunctor::get(Qt3DCore::QNodeId id) const
{
    return m_jointManager->lookupResource(id);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/joint.cpp, line 108, as _ZNK10Qt3DRender6Render12JointFunctor7destroyEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void JointFunctor::destroy(Qt3DCore::QNodeId id) const
{
    m_jointManager->removeDirtyJoint(id);
    m_jointManager->releaseResource(id);
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::JointFunctor::JointFunctor(AbstractRenderer
//      *renderer, JointManager *jointManager, SkeletonManager
//      *skeletonManager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointFunctor *ritual_ZN10Qt3DRender6Render12JointFunctorC1EPNS0_16AbstractRendererEPNS0_12JointManagerEPNS0_15SkeletonManagerE(
    Qt3DRender::Render::AbstractRenderer *renderer,
    Qt3DRender::Render::JointManager *jointManager,
    Qt3DRender::Render::SkeletonManager *skeletonManager) {
  return new Qt3DRender::Render::JointFunctor(
      renderer,
      jointManager,
      skeletonManager);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::JointFunctor::create(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render12JointFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::JointFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::JointFunctor::get(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render12JointFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::JointFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->get(*id);
}

//  void Qt3DRender::Render::JointFunctor::destroy(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10Qt3DRender6Render12JointFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::JointFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->destroy(*id);
}

//  Qt3DRender::Render::JointFunctor::~JointFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12JointFunctorD1Ev(
    Qt3DRender::Render::JointFunctor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::JointFunctor::JointFunctor(const
//      Qt3DRender::Render::JointFunctor &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointFunctor *ritual_ZN10Qt3DRender6Render12JointFunctorC1ERKS1_(
    const Qt3DRender::Render::JointFunctor *other) {
  return new Qt3DRender::Render::JointFunctor(*other);
}

//  reads the data member AbstractRenderer *
//      Qt3DRender::Render::JointFunctor::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender6Render12JointFunctor10m_renderer(
    Qt3DRender::Render::JointFunctor *self) {
  return self->m_renderer;
}

//  writes the data member AbstractRenderer *
//      Qt3DRender::Render::JointFunctor::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12JointFunctor10m_renderer(
    Qt3DRender::Render::JointFunctor *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member JointManager *
//      Qt3DRender::Render::JointFunctor::m_jointManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointManager *ritual_get_10Qt3DRender6Render12JointFunctor14m_jointManager(
    Qt3DRender::Render::JointFunctor *self) {
  return self->m_jointManager;
}

//  writes the data member JointManager *
//      Qt3DRender::Render::JointFunctor::m_jointManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12JointFunctor14m_jointManager(
    Qt3DRender::Render::JointFunctor *self,
    Qt3DRender::Render::JointManager *value) {
  self->m_jointManager = value;
}

//  reads the data member SkeletonManager *
//      Qt3DRender::Render::JointFunctor::m_skeletonManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonManager *ritual_get_10Qt3DRender6Render12JointFunctor17m_skeletonManager(
    Qt3DRender::Render::JointFunctor *self) {
  return self->m_skeletonManager;
}

//  writes the data member SkeletonManager *
//      Qt3DRender::Render::JointFunctor::m_skeletonManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12JointFunctor17m_skeletonManager(
    Qt3DRender::Render::JointFunctor *self,
    Qt3DRender::Render::SkeletonManager *value) {
  self->m_skeletonManager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::JointFunctor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_JointFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::JointFunctor>());
}
