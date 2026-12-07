//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGRhiQuadRenderer::prepareQuad(QSSGRhiContext *rhiCtx,
//      QRhiResourceUpdateBatch *maybeRub)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiQuadRenderer11prepareQuadEP14QSSGRhiContextP23QRhiResourceUpdateBatch(
    QSSGRhiQuadRenderer *self,
    QSSGRhiContext *rhiCtx,
    QRhiResourceUpdateBatch *maybeRub) {
  self->prepareQuad(rhiCtx, maybeRub);
}

//  void QSSGRhiQuadRenderer::recordRenderQuad(QSSGRhiContext *rhiCtx,
//      QSSGRhiGraphicsPipelineState *ps, QRhiShaderResourceBindings *srb,
//      QRhiRenderPassDescriptor *rpDesc, Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiQuadRenderer16recordRenderQuadEP14QSSGRhiContextP28QSSGRhiGraphicsPipelineStateP26QRhiShaderResourceBindingsP24QRhiRenderPassDescriptor6QFlagsINS_4FlagEE(
    QSSGRhiQuadRenderer *self,
    QSSGRhiContext *rhiCtx,
    QSSGRhiGraphicsPipelineState *ps,
    QRhiShaderResourceBindings *srb,
    QRhiRenderPassDescriptor *rpDesc,
    int flags) {
  self->recordRenderQuad(
      rhiCtx,
      ps,
      srb,
      rpDesc,
      QFlags<QSSGRhiQuadRenderer::Flag>::fromInt(flags));
}

//  void QSSGRhiQuadRenderer::recordRenderQuadPass(QSSGRhiContext *rhiCtx,
//      QSSGRhiGraphicsPipelineState *ps, QRhiShaderResourceBindings *srb,
//      QRhiTextureRenderTarget *rt, Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiQuadRenderer20recordRenderQuadPassEP14QSSGRhiContextP28QSSGRhiGraphicsPipelineStateP26QRhiShaderResourceBindingsP23QRhiTextureRenderTarget6QFlagsINS_4FlagEE(
    QSSGRhiQuadRenderer *self,
    QSSGRhiContext *rhiCtx,
    QSSGRhiGraphicsPipelineState *ps,
    QRhiShaderResourceBindings *srb,
    QRhiTextureRenderTarget *rt,
    int flags) {
  self->recordRenderQuadPass(
      rhiCtx,
      ps,
      srb,
      rt,
      QFlags<QSSGRhiQuadRenderer::Flag>::fromInt(flags));
}

//  void QSSGRhiQuadRenderer::ensureBuffers(QSSGRhiContext *rhiCtx,
//      QRhiResourceUpdateBatch *rub)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiQuadRenderer13ensureBuffersEP14QSSGRhiContextP23QRhiResourceUpdateBatch(
    QSSGRhiQuadRenderer *self,
    QSSGRhiContext *rhiCtx,
    QRhiResourceUpdateBatch *rub) {
  self->ensureBuffers(rhiCtx, rub);
}

//  QSSGRhiQuadRenderer::~QSSGRhiQuadRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiQuadRendererD1Ev(QSSGRhiQuadRenderer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiQuadRenderer::QSSGRhiQuadRenderer()
extern "C" Q_DECL_EXPORT
QSSGRhiQuadRenderer *ritual_ZN19QSSGRhiQuadRendererC1Ev() {
  return new QSSGRhiQuadRenderer();
}

//  QSSGRhiQuadRenderer::QSSGRhiQuadRenderer(const QSSGRhiQuadRenderer
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiQuadRenderer *ritual_ZN19QSSGRhiQuadRendererC1ERKS_(
    const QSSGRhiQuadRenderer *other) {
  return new QSSGRhiQuadRenderer(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiBufferPtr QSSGRhiQuadRenderer::m_vbuf
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGRhiQuadRenderer6m_vbuf(
    QSSGRhiQuadRenderer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_vbuf);
}

//  writes the data member QSSGRhiBufferPtr QSSGRhiQuadRenderer::m_vbuf
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiQuadRenderer6m_vbuf(
    QSSGRhiQuadRenderer *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_vbuf = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  reads the data member QSSGRhiBufferPtr QSSGRhiQuadRenderer::m_ibuf
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGRhiQuadRenderer6m_ibuf(
    QSSGRhiQuadRenderer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_ibuf);
}

//  writes the data member QSSGRhiBufferPtr QSSGRhiQuadRenderer::m_ibuf
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiQuadRenderer6m_ibuf(
    QSSGRhiQuadRenderer *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_ibuf = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiBuffer *ritual_get_QSSGRhiQuadRenderer__ssp_QSSGRhiBuffer(
    std::shared_ptr<QSSGRhiBuffer> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_share_QSSGRhiQuadRenderer__ssp_QSSGRhiBuffer(
    QSSGRhiBuffer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self);
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRhiQuadRenderer__ssp_QSSGRhiBuffer(
    std::shared_ptr<QSSGRhiBuffer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiQuadRenderer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiQuadRenderer() {
  return new QMetaType(QMetaType::fromType<QSSGRhiQuadRenderer>());
}
