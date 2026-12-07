//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/rendersettings_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/rendersettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/rendersettings_p.h>
#include <Qt3DRender/QFrameGraphNode>
#include <Qt3DRender/private/abstractrenderer_p.h>
#include <Qt3DRender/private/qrendersettings_p.h>
#include <Qt3DRender/private/qrendercapabilities_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/backend/rendersettings.cpp, line 72, as _ZN10Qt3DRender6Render21RenderSettingsFunctorC1EPNS0_16AbstractRendererE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline RenderSettingsFunctor::RenderSettingsFunctor(AbstractRenderer *renderer)
    : m_renderer(renderer)
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/rendersettings.cpp, line 77, as _ZNK10Qt3DRender6Render21RenderSettingsFunctor6createEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline Qt3DCore::QBackendNode *RenderSettingsFunctor::create(Qt3DCore::QNodeId) const
{
    if (m_renderer->settings() != nullptr) {
        qWarning() << "Renderer settings already exists";
        return nullptr;
    }

    RenderSettings *settings = new RenderSettings;
    settings->setRenderer(m_renderer);
    m_renderer->setSettings(settings);
    return settings;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/rendersettings.cpp, line 90, as _ZNK10Qt3DRender6Render21RenderSettingsFunctor3getEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline Qt3DCore::QBackendNode *RenderSettingsFunctor::get(Qt3DCore::QNodeId id) const
{
    Q_UNUSED(id);
    return m_renderer->settings();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/rendersettings.cpp, line 96, as _ZNK10Qt3DRender6Render21RenderSettingsFunctor7destroyEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void RenderSettingsFunctor::destroy(Qt3DCore::QNodeId id) const
{
    Q_UNUSED(id);
    // Deletes the old settings object
    auto settings = m_renderer->settings();
    if (settings && settings->peerId() == id) {
        m_renderer->setSettings(nullptr);
        delete settings;
    }
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::RenderSettingsFunctor::RenderSettingsFunctor(Abstract
//      Renderer *renderer)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderSettingsFunctor *ritual_ZN10Qt3DRender6Render21RenderSettingsFunctorC1EPNS0_16AbstractRendererE(
    Qt3DRender::Render::AbstractRenderer *renderer) {
  return new Qt3DRender::Render::RenderSettingsFunctor(renderer);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::RenderSettingsFunctor::create(Qt3DCore::QNodeId
//      id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render21RenderSettingsFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::RenderSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::RenderSettingsFunctor::get(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK10Qt3DRender6Render21RenderSettingsFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::RenderSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->get(*id);
}

//  void Qt3DRender::Render::RenderSettingsFunctor::destroy(Qt3DCore::QNodeId
//      id) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10Qt3DRender6Render21RenderSettingsFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::RenderSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->destroy(*id);
}

//  Qt3DRender::Render::RenderSettingsFunctor::~RenderSettingsFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21RenderSettingsFunctorD1Ev(
    Qt3DRender::Render::RenderSettingsFunctor *self) {
  delete self;
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::RenderSettingsFunctor::create(Qt3DCore::QNodeId
//      id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK10Qt3DRender6Render21RenderSettingsFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::RenderSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DRender::Render::RenderSettingsFunctor::create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DRender::Render::RenderSettingsFunctor::get(Qt3DCore::QNodeId id)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK10Qt3DRender6Render21RenderSettingsFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::RenderSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DRender::Render::RenderSettingsFunctor::get(*id);
}

//  void Qt3DRender::Render::RenderSettingsFunctor::destroy(Qt3DCore::QNodeId
//      id) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK10Qt3DRender6Render21RenderSettingsFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::RenderSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->Qt3DRender::Render::RenderSettingsFunctor::destroy(*id);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::RenderSettingsFunctor::RenderSettingsFunctor(const
//      Qt3DRender::Render::RenderSettingsFunctor &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderSettingsFunctor *ritual_ZN10Qt3DRender6Render21RenderSettingsFunctorC1ERKS1_(
    const Qt3DRender::Render::RenderSettingsFunctor *other) {
  return new Qt3DRender::Render::RenderSettingsFunctor(*other);
}

//  reads the data member AbstractRenderer *
//      Qt3DRender::Render::RenderSettingsFunctor::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender6Render21RenderSettingsFunctor10m_renderer(
    Qt3DRender::Render::RenderSettingsFunctor *self) {
  return self->m_renderer;
}

//  writes the data member AbstractRenderer *
//      Qt3DRender::Render::RenderSettingsFunctor::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSettingsFunctor10m_renderer(
    Qt3DRender::Render::RenderSettingsFunctor *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::RenderSettingsFunctor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_RenderSettingsFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::RenderSettingsFunctor>());
}
