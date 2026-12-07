//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/cameralens_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/cameralens_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/cameralens_p.h>
#include <Qt3DRender/qcameralens.h>
#include <Qt3DRender/qrenderaspect.h>
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/managers_p.h>
#include <Qt3DRender/private/renderlogging_p.h>
#include <Qt3DRender/private/abstractrenderer_p.h>
#include <Qt3DRender/private/entity_p.h>
#include <Qt3DRender/private/sphere_p.h>
#include <Qt3DRender/private/computefilteredboundingvolumejob_p.h>
#include <Qt3DRender/private/renderlogging_p.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DCore/qtransform.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/backend/cameralens.cpp, line 186, as _ZNK10Qt3DRender6Render17CameraLensFunctor6createEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline QBackendNode *CameraLensFunctor::create(const QNodeId id) const
{
    CameraLens *backend = m_manager->getOrCreateResource(id);
    backend->setRenderer(m_renderer);
    backend->setRenderAspect(m_renderAspect);
    return backend;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/cameralens.cpp, line 194, as _ZNK10Qt3DRender6Render17CameraLensFunctor3getEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline QBackendNode *CameraLensFunctor::get(QNodeId id) const
{
    return m_manager->lookupResource(id);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/cameralens.cpp, line 199, as _ZNK10Qt3DRender6Render17CameraLensFunctor7destroyEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void CameraLensFunctor::destroy(QNodeId id) const
{
    m_manager->releaseResource(id);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/cameralens.cpp, line 179, as _ZN10Qt3DRender6Render17CameraLensFunctorC1EPNS0_16AbstractRendererEPNS_13QRenderAspectE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline CameraLensFunctor::CameraLensFunctor(AbstractRenderer *renderer, QRenderAspect *renderAspect)
    : m_manager(renderer->nodeManagers()->manager<CameraLens, CameraManager>())
    , m_renderer(renderer)
    , m_renderAspect(renderAspect)
{
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::CameraLensFunctor::create(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render17CameraLensFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::CameraLensFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::CameraLensFunctor::get(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render17CameraLensFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::CameraLensFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->get(*id);
}

//  void Qt3DRender::Render::CameraLensFunctor::destroy(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10Qt3DRender6Render17CameraLensFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::CameraLensFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->destroy(*id);
}

//  Qt3DRender::Render::CameraLensFunctor::~CameraLensFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render17CameraLensFunctorD1Ev(
    Qt3DRender::Render::CameraLensFunctor *self) {
  delete self;
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::CameraLensFunctor::create(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK10Qt3DRender6Render17CameraLensFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::CameraLensFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DRender::Render::CameraLensFunctor::create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::CameraLensFunctor::get(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK10Qt3DRender6Render17CameraLensFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::CameraLensFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DRender::Render::CameraLensFunctor::get(*id);
}

//  void Qt3DRender::Render::CameraLensFunctor::destroy(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK10Qt3DRender6Render17CameraLensFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::CameraLensFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->Qt3DRender::Render::CameraLensFunctor::destroy(*id);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::CameraLensFunctor::CameraLensFunctor(const
//      Qt3DRender::Render::CameraLensFunctor &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CameraLensFunctor *ritual_ZN10Qt3DRender6Render17CameraLensFunctorC1ERKS1_(
    const Qt3DRender::Render::CameraLensFunctor *other) {
  return new Qt3DRender::Render::CameraLensFunctor(*other);
}

//  reads the data member CameraManager *
//      Qt3DRender::Render::CameraLensFunctor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CameraManager *ritual_get_10Qt3DRender6Render17CameraLensFunctor9m_manager(
    Qt3DRender::Render::CameraLensFunctor *self) {
  return self->m_manager;
}

//  writes the data member CameraManager *
//      Qt3DRender::Render::CameraLensFunctor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17CameraLensFunctor9m_manager(
    Qt3DRender::Render::CameraLensFunctor *self,
    Qt3DRender::Render::CameraManager *value) {
  self->m_manager = value;
}

//  reads the data member AbstractRenderer *
//      Qt3DRender::Render::CameraLensFunctor::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender6Render17CameraLensFunctor10m_renderer(
    Qt3DRender::Render::CameraLensFunctor *self) {
  return self->m_renderer;
}

//  writes the data member AbstractRenderer *
//      Qt3DRender::Render::CameraLensFunctor::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17CameraLensFunctor10m_renderer(
    Qt3DRender::Render::CameraLensFunctor *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member QRenderAspect *
//      Qt3DRender::Render::CameraLensFunctor::m_renderAspect
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_get_10Qt3DRender6Render17CameraLensFunctor14m_renderAspect(
    Qt3DRender::Render::CameraLensFunctor *self) {
  return self->m_renderAspect;
}

//  writes the data member QRenderAspect *
//      Qt3DRender::Render::CameraLensFunctor::m_renderAspect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17CameraLensFunctor14m_renderAspect(
    Qt3DRender::Render::CameraLensFunctor *self,
    Qt3DRender::QRenderAspect *value) {
  self->m_renderAspect = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::CameraLensFunctor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_CameraLensFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::CameraLensFunctor>());
}
