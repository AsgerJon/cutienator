//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/buffer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/buffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/buffer_p.h>
#include <Qt3DCore/private/qbuffer_p.h>
#include <Qt3DRender/private/buffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/buffer.cpp, line 119, as _ZN10Qt3DRender6Render13BufferFunctorC1EPNS0_16AbstractRendererEPNS0_13BufferManagerE
namespace Qt3DRender::Render {
inline BufferFunctor::BufferFunctor(AbstractRenderer *renderer, BufferManager *manager)
    : m_manager(manager)
    , m_renderer(renderer)
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/buffer.cpp, line 125, as _ZNK10Qt3DRender6Render13BufferFunctor6createEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline Qt3DCore::QBackendNode *BufferFunctor::create(Qt3DCore::QNodeId id) const
{
    Buffer *buffer = m_manager->getOrCreateResource(id);
    buffer->setManager(m_manager);
    buffer->setRenderer(m_renderer);
    return buffer;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/buffer.cpp, line 133, as _ZNK10Qt3DRender6Render13BufferFunctor3getEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline Qt3DCore::QBackendNode *BufferFunctor::get(Qt3DCore::QNodeId id) const
{
    return m_manager->lookupResource(id);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/buffer.cpp, line 138, as _ZNK10Qt3DRender6Render13BufferFunctor7destroyEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline void BufferFunctor::destroy(Qt3DCore::QNodeId id) const
{
    if (m_manager->contains(id)) {
        m_manager->removeBufferReference(id);
        m_manager->releaseResource(id);
    }
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::BufferFunctor::BufferFunctor(AbstractRenderer
//      *renderer, BufferManager *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferFunctor *ritual_ZN10Qt3DRender6Render13BufferFunctorC1EPNS0_16AbstractRendererEPNS0_13BufferManagerE(
    Qt3DRender::Render::AbstractRenderer *renderer,
    Qt3DRender::Render::BufferManager *manager) {
  return new Qt3DRender::Render::BufferFunctor(renderer, manager);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::BufferFunctor::create(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render13BufferFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::BufferFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::BufferFunctor::get(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render13BufferFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::BufferFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->get(*id);
}

//  void Qt3DRender::Render::BufferFunctor::destroy(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10Qt3DRender6Render13BufferFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::BufferFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->destroy(*id);
}

//  Qt3DRender::Render::BufferFunctor::~BufferFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13BufferFunctorD1Ev(
    Qt3DRender::Render::BufferFunctor *self) {
  delete self;
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::BufferFunctor::create(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK10Qt3DRender6Render13BufferFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::BufferFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DRender::Render::BufferFunctor::create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::BufferFunctor::get(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK10Qt3DRender6Render13BufferFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::BufferFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DRender::Render::BufferFunctor::get(*id);
}

//  void Qt3DRender::Render::BufferFunctor::destroy(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK10Qt3DRender6Render13BufferFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::BufferFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->Qt3DRender::Render::BufferFunctor::destroy(*id);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::BufferFunctor::BufferFunctor(const
//      Qt3DRender::Render::BufferFunctor &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferFunctor *ritual_ZN10Qt3DRender6Render13BufferFunctorC1ERKS1_(
    const Qt3DRender::Render::BufferFunctor *other) {
  return new Qt3DRender::Render::BufferFunctor(*other);
}

//  reads the data member BufferManager *
//      Qt3DRender::Render::BufferFunctor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferManager *ritual_get_10Qt3DRender6Render13BufferFunctor9m_manager(
    Qt3DRender::Render::BufferFunctor *self) {
  return self->m_manager;
}

//  writes the data member BufferManager *
//      Qt3DRender::Render::BufferFunctor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13BufferFunctor9m_manager(
    Qt3DRender::Render::BufferFunctor *self,
    Qt3DRender::Render::BufferManager *value) {
  self->m_manager = value;
}

//  reads the data member AbstractRenderer *
//      Qt3DRender::Render::BufferFunctor::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender6Render13BufferFunctor10m_renderer(
    Qt3DRender::Render::BufferFunctor *self) {
  return self->m_renderer;
}

//  writes the data member AbstractRenderer *
//      Qt3DRender::Render::BufferFunctor::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13BufferFunctor10m_renderer(
    Qt3DRender::Render::BufferFunctor *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::BufferFunctor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_BufferFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::BufferFunctor>());
}
