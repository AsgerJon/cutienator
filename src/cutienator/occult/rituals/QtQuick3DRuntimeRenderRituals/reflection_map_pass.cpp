//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderhelpers_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 52, as _ZN14QSSGRenderPassD2Ev
inline QSSGRenderPass::~QSSGRenderPass()
{

}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 258, as _ZN17ReflectionMapPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData
inline void ReflectionMapPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData &data)
{
    Q_UNUSED(renderer);
    Q_UNUSED(data);

    QSSG_ASSERT(!data.renderedCameras.isEmpty(), return);
    QSSGRenderCamera *camera = data.renderedCameras[0];

    ps = data.getPipelineState();
    ps.flags |= { QSSGRhiGraphicsPipelineState::Flag::DepthTestEnabled,
                  QSSGRhiGraphicsPipelineState::Flag::DepthWriteEnabled,
                  QSSGRhiGraphicsPipelineState::Flag::BlendEnabled };

    QSSG_ASSERT(data.reflectionProbesView.size() != 0, return);

    reflectionProbes = { data.reflectionProbesView.begin(), data.reflectionProbesView.end() };
    reflectionMapManager = data.requestReflectionMapManager();

    const auto &sortedOpaqueObjects = data.getSortedOpaqueRenderableObjects(*camera);
    const auto &sortedTransparentObjects = data.getSortedTransparentRenderableObjects(*camera);
    QSSGRenderableObjectList emptyList{};
    const auto &sortedScreenTextureObjects = m_includeSTO ? data.getSortedScreenTextureRenderableObjects(*camera) : emptyList;

    QSSG_ASSERT(reflectionPassObjects.isEmpty(), reflectionPassObjects.clear());

    // NOTE: We should consider keeping track of the reflection casting objects to avoid
    // filtering this list on each prep.
    for (const auto &handles : { &sortedOpaqueObjects, &sortedTransparentObjects, &sortedScreenTextureObjects }) {
        for (const auto &handle : *handles) {
            if (handle.obj->renderableFlags.testFlag(QSSGRenderableObjectFlag::CastsReflections))
                reflectionPassObjects.push_back(handle);
        }
    }
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 326, as _ZN17ReflectionMapPass13resetForFrameEv
inline void ReflectionMapPass::resetForFrame()
{
    ps = {};
    reflectionProbes.clear();
    reflectionPassObjects.clear();
}
//  -----------------------------------------------------------------------

//  void ReflectionMapPass::renderPrep(QSSGRenderer &renderer,
//      QSSGLayerRenderData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ReflectionMapPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    ReflectionMapPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  Type ReflectionMapPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK17ReflectionMapPass8passTypeEv(
    const ReflectionMapPass *self) {
  return self->passType();
}

//  void ReflectionMapPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ReflectionMapPass13resetForFrameEv(ReflectionMapPass *self) {
  self->resetForFrame();
}

//  ReflectionMapPass::~ReflectionMapPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ReflectionMapPassD1Ev(ReflectionMapPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtCore/qlist.h>

//  reads the data member QSSGRenderableObjectList
//      ReflectionMapPass::reflectionPassObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_17ReflectionMapPass21reflectionPassObjects(
    ReflectionMapPass *self) {
  return &self->reflectionPassObjects;
}

//  writes the data member QSSGRenderableObjectList
//      ReflectionMapPass::reflectionPassObjects
extern "C" Q_DECL_EXPORT
void ritual_set_17ReflectionMapPass21reflectionPassObjects(
    ReflectionMapPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->reflectionPassObjects = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState ReflectionMapPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_17ReflectionMapPass2ps(
    ReflectionMapPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState ReflectionMapPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_17ReflectionMapPass2ps(
    ReflectionMapPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member bool ReflectionMapPass::m_includeSTO
extern "C" Q_DECL_EXPORT
bool ritual_get_17ReflectionMapPass12m_includeSTO(ReflectionMapPass *self) {
  return self->m_includeSTO;
}

//  writes the data member bool ReflectionMapPass::m_includeSTO
extern "C" Q_DECL_EXPORT
void ritual_set_17ReflectionMapPass12m_includeSTO(
    ReflectionMapPass *self,
    bool value) {
  self->m_includeSTO = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderreflectionmap_p.h>

//  reads the data member std::shared_ptr<QSSGRenderReflectionMap>
//      ReflectionMapPass::reflectionMapManager
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderReflectionMap> *ritual_get_17ReflectionMapPass20reflectionMapManager(
    ReflectionMapPass *self) {
  return new std::shared_ptr<QSSGRenderReflectionMap>(self->reflectionMapManager);
}

//  writes the data member std::shared_ptr<QSSGRenderReflectionMap>
//      ReflectionMapPass::reflectionMapManager
extern "C" Q_DECL_EXPORT
void ritual_set_17ReflectionMapPass20reflectionMapManager(
    ReflectionMapPass *self,
    const std::shared_ptr<QSSGRenderReflectionMap> *value) {
  self->reflectionMapManager = value ? *value : std::shared_ptr<QSSGRenderReflectionMap>();
}

//  a std::shared_ptr<QSSGRenderReflectionMap> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderReflectionMap *ritual_get_ReflectionMapPass__ssp_QSSGRenderReflectionMap(
    std::shared_ptr<QSSGRenderReflectionMap> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderReflectionMap> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderReflectionMap> *ritual_share_ReflectionMapPass__ssp_QSSGRenderReflectionMap(
    QSSGRenderReflectionMap *self) {
  return new std::shared_ptr<QSSGRenderReflectionMap>(self);
}

//  a std::shared_ptr<QSSGRenderReflectionMap> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_ReflectionMapPass__ssp_QSSGRenderReflectionMap(
    std::shared_ptr<QSSGRenderReflectionMap> *self) {
  delete self;
}
