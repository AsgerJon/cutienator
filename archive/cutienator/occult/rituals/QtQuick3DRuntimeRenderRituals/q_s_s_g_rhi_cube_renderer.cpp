//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGRhiCubeRenderer::prepareCube(QSSGRhiContext *rhiCtx,
//      QRhiResourceUpdateBatch *maybeRub)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiCubeRenderer11prepareCubeEP14QSSGRhiContextP23QRhiResourceUpdateBatch(
    QSSGRhiCubeRenderer *self,
    QSSGRhiContext *rhiCtx,
    QRhiResourceUpdateBatch *maybeRub) {
  self->prepareCube(rhiCtx, maybeRub);
}

//  void QSSGRhiCubeRenderer::recordRenderCube(QSSGRhiContext *rhiCtx,
//      QSSGRhiGraphicsPipelineState *ps, QRhiShaderResourceBindings *srb,
//      QRhiRenderPassDescriptor *rpDesc, QSSGRhiQuadRenderer::Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiCubeRenderer16recordRenderCubeEP14QSSGRhiContextP28QSSGRhiGraphicsPipelineStateP26QRhiShaderResourceBindingsP24QRhiRenderPassDescriptor6QFlagsIN19QSSGRhiQuadRenderer4FlagEE(
    QSSGRhiCubeRenderer *self,
    QSSGRhiContext *rhiCtx,
    QSSGRhiGraphicsPipelineState *ps,
    QRhiShaderResourceBindings *srb,
    QRhiRenderPassDescriptor *rpDesc,
    int flags) {
  self->recordRenderCube(
      rhiCtx,
      ps,
      srb,
      rpDesc,
      QFlags<QSSGRhiQuadRenderer::Flag>::fromInt(flags));
}

//  void QSSGRhiCubeRenderer::ensureBuffers(QSSGRhiContext *rhiCtx,
//      QRhiResourceUpdateBatch *rub)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiCubeRenderer13ensureBuffersEP14QSSGRhiContextP23QRhiResourceUpdateBatch(
    QSSGRhiCubeRenderer *self,
    QSSGRhiContext *rhiCtx,
    QRhiResourceUpdateBatch *rub) {
  self->ensureBuffers(rhiCtx, rub);
}

//  QSSGRhiCubeRenderer::~QSSGRhiCubeRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiCubeRendererD1Ev(QSSGRhiCubeRenderer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiCubeRenderer::QSSGRhiCubeRenderer()
extern "C" Q_DECL_EXPORT
QSSGRhiCubeRenderer *ritual_ZN19QSSGRhiCubeRendererC1Ev() {
  return new QSSGRhiCubeRenderer();
}

//  QSSGRhiCubeRenderer::QSSGRhiCubeRenderer(const QSSGRhiCubeRenderer
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiCubeRenderer *ritual_ZN19QSSGRhiCubeRendererC1ERKS_(
    const QSSGRhiCubeRenderer *other) {
  return new QSSGRhiCubeRenderer(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiBufferPtr QSSGRhiCubeRenderer::m_vbuf
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGRhiCubeRenderer6m_vbuf(
    QSSGRhiCubeRenderer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_vbuf);
}

//  writes the data member QSSGRhiBufferPtr QSSGRhiCubeRenderer::m_vbuf
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiCubeRenderer6m_vbuf(
    QSSGRhiCubeRenderer *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_vbuf = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  reads the data member QSSGRhiBufferPtr QSSGRhiCubeRenderer::m_ibuf
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGRhiCubeRenderer6m_ibuf(
    QSSGRhiCubeRenderer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_ibuf);
}

//  writes the data member QSSGRhiBufferPtr QSSGRhiCubeRenderer::m_ibuf
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiCubeRenderer6m_ibuf(
    QSSGRhiCubeRenderer *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_ibuf = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiBuffer *ritual_get_QSSGRhiCubeRenderer__ssp_QSSGRhiBuffer(
    std::shared_ptr<QSSGRhiBuffer> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_share_QSSGRhiCubeRenderer__ssp_QSSGRhiBuffer(
    QSSGRhiBuffer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self);
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRhiCubeRenderer__ssp_QSSGRhiBuffer(
    std::shared_ptr<QSSGRhiBuffer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiCubeRenderer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiCubeRenderer() {
  return new QMetaType(QMetaType::fromType<QSSGRhiCubeRenderer>());
}
