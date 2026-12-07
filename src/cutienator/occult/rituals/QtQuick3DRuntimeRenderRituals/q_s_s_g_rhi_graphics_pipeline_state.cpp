//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiGraphicsPipelineState::~QSSGRhiGraphicsPipelineState()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRhiGraphicsPipelineStateD1Ev(
    QSSGRhiGraphicsPipelineState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>

//  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_ZN28QSSGRhiGraphicsPipelineStateC1Ev() {
  return new QSSGRhiGraphicsPipelineState();
}

//  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState(const
//      QSSGRhiGraphicsPipelineState &other)
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_ZN28QSSGRhiGraphicsPipelineStateC1ERKS_(
    const QSSGRhiGraphicsPipelineState *other) {
  return new QSSGRhiGraphicsPipelineState(*other);
}

//  reads the data member QRhiGraphicsPipeline::CompareOp
//      QSSGRhiGraphicsPipelineState::depthFunc
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::CompareOp ritual_get_28QSSGRhiGraphicsPipelineState9depthFunc(
    QSSGRhiGraphicsPipelineState *self) {
  return self->depthFunc;
}

//  writes the data member QRhiGraphicsPipeline::CompareOp
//      QSSGRhiGraphicsPipelineState::depthFunc
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState9depthFunc(
    QSSGRhiGraphicsPipelineState *self,
    QRhiGraphicsPipeline::CompareOp value) {
  self->depthFunc = value;
}

//  reads the data member QRhiGraphicsPipeline::CullMode
//      QSSGRhiGraphicsPipelineState::cullMode
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::CullMode ritual_get_28QSSGRhiGraphicsPipelineState8cullMode(
    QSSGRhiGraphicsPipelineState *self) {
  return self->cullMode;
}

//  writes the data member QRhiGraphicsPipeline::CullMode
//      QSSGRhiGraphicsPipelineState::cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState8cullMode(
    QSSGRhiGraphicsPipelineState *self,
    QRhiGraphicsPipeline::CullMode value) {
  self->cullMode = value;
}

//  reads the data member QRhiGraphicsPipeline::PolygonMode
//      QSSGRhiGraphicsPipelineState::polygonMode
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::PolygonMode ritual_get_28QSSGRhiGraphicsPipelineState11polygonMode(
    QSSGRhiGraphicsPipelineState *self) {
  return self->polygonMode;
}

//  writes the data member QRhiGraphicsPipeline::PolygonMode
//      QSSGRhiGraphicsPipelineState::polygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState11polygonMode(
    QSSGRhiGraphicsPipelineState *self,
    QRhiGraphicsPipeline::PolygonMode value) {
  self->polygonMode = value;
}

//  reads the data member QRhiGraphicsPipeline::StencilOpState
//      QSSGRhiGraphicsPipelineState::stencilOpFrontState
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_get_28QSSGRhiGraphicsPipelineState19stencilOpFrontState(
    QSSGRhiGraphicsPipelineState *self) {
  return &self->stencilOpFrontState;
}

//  writes the data member QRhiGraphicsPipeline::StencilOpState
//      QSSGRhiGraphicsPipelineState::stencilOpFrontState
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState19stencilOpFrontState(
    QSSGRhiGraphicsPipelineState *self,
    const QRhiGraphicsPipeline::StencilOpState *value) {
  self->stencilOpFrontState = *value;
}

//  reads the data member quint32
//      QSSGRhiGraphicsPipelineState::stencilWriteMask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_28QSSGRhiGraphicsPipelineState16stencilWriteMask(
    QSSGRhiGraphicsPipelineState *self) {
  return self->stencilWriteMask;
}

//  writes the data member quint32
//      QSSGRhiGraphicsPipelineState::stencilWriteMask
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState16stencilWriteMask(
    QSSGRhiGraphicsPipelineState *self,
    quint32 value) {
  self->stencilWriteMask = value;
}

//  reads the data member quint32 QSSGRhiGraphicsPipelineState::stencilRef
extern "C" Q_DECL_EXPORT
quint32 ritual_get_28QSSGRhiGraphicsPipelineState10stencilRef(
    QSSGRhiGraphicsPipelineState *self) {
  return self->stencilRef;
}

//  writes the data member quint32 QSSGRhiGraphicsPipelineState::stencilRef
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState10stencilRef(
    QSSGRhiGraphicsPipelineState *self,
    quint32 value) {
  self->stencilRef = value;
}

//  reads the data member int QSSGRhiGraphicsPipelineState::depthBias
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRhiGraphicsPipelineState9depthBias(
    QSSGRhiGraphicsPipelineState *self) {
  return self->depthBias;
}

//  writes the data member int QSSGRhiGraphicsPipelineState::depthBias
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState9depthBias(
    QSSGRhiGraphicsPipelineState *self,
    int value) {
  self->depthBias = value;
}

//  reads the data member int QSSGRhiGraphicsPipelineState::samples
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRhiGraphicsPipelineState7samples(
    QSSGRhiGraphicsPipelineState *self) {
  return self->samples;
}

//  writes the data member int QSSGRhiGraphicsPipelineState::samples
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState7samples(
    QSSGRhiGraphicsPipelineState *self,
    int value) {
  self->samples = value;
}

//  reads the data member int
//      QSSGRhiGraphicsPipelineState::colorAttachmentCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRhiGraphicsPipelineState20colorAttachmentCount(
    QSSGRhiGraphicsPipelineState *self) {
  return self->colorAttachmentCount;
}

//  writes the data member int
//      QSSGRhiGraphicsPipelineState::colorAttachmentCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState20colorAttachmentCount(
    QSSGRhiGraphicsPipelineState *self,
    int value) {
  self->colorAttachmentCount = value;
}

//  reads the data member int QSSGRhiGraphicsPipelineState::viewCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRhiGraphicsPipelineState9viewCount(
    QSSGRhiGraphicsPipelineState *self) {
  return self->viewCount;
}

//  writes the data member int QSSGRhiGraphicsPipelineState::viewCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState9viewCount(
    QSSGRhiGraphicsPipelineState *self,
    int value) {
  self->viewCount = value;
}

//  reads the data member float
//      QSSGRhiGraphicsPipelineState::slopeScaledDepthBias
extern "C" Q_DECL_EXPORT
float ritual_get_28QSSGRhiGraphicsPipelineState20slopeScaledDepthBias(
    QSSGRhiGraphicsPipelineState *self) {
  return self->slopeScaledDepthBias;
}

//  writes the data member float
//      QSSGRhiGraphicsPipelineState::slopeScaledDepthBias
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState20slopeScaledDepthBias(
    QSSGRhiGraphicsPipelineState *self,
    float value) {
  self->slopeScaledDepthBias = value;
}

//  reads the data member float QSSGRhiGraphicsPipelineState::lineWidth
extern "C" Q_DECL_EXPORT
float ritual_get_28QSSGRhiGraphicsPipelineState9lineWidth(
    QSSGRhiGraphicsPipelineState *self) {
  return self->lineWidth;
}

//  writes the data member float QSSGRhiGraphicsPipelineState::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState9lineWidth(
    QSSGRhiGraphicsPipelineState *self,
    float value) {
  self->lineWidth = value;
}

//  reads the data member Flags QSSGRhiGraphicsPipelineState::flags
extern "C" Q_DECL_EXPORT
int ritual_get_28QSSGRhiGraphicsPipelineState5flags(
    QSSGRhiGraphicsPipelineState *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Flags QSSGRhiGraphicsPipelineState::flags
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState5flags(
    QSSGRhiGraphicsPipelineState *self,
    int value) {
  self->flags = QFlags<QSSGRhiGraphicsPipelineState::Flag>::fromInt(value);
}

//  reads the data member QRhiViewport QSSGRhiGraphicsPipelineState::viewport
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_get_28QSSGRhiGraphicsPipelineState8viewport(
    QSSGRhiGraphicsPipelineState *self) {
  return &self->viewport;
}

//  writes the data member QRhiViewport
//      QSSGRhiGraphicsPipelineState::viewport
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState8viewport(
    QSSGRhiGraphicsPipelineState *self,
    const QRhiViewport *value) {
  self->viewport = *value;
}

//  reads the data member QRhiScissor QSSGRhiGraphicsPipelineState::scissor
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_get_28QSSGRhiGraphicsPipelineState7scissor(
    QSSGRhiGraphicsPipelineState *self) {
  return &self->scissor;
}

//  writes the data member QRhiScissor QSSGRhiGraphicsPipelineState::scissor
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState7scissor(
    QSSGRhiGraphicsPipelineState *self,
    const QRhiScissor *value) {
  self->scissor = *value;
}

//  reads the data member bool QSSGRhiGraphicsPipelineState::userSetCullMode
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGRhiGraphicsPipelineState15userSetCullMode(
    QSSGRhiGraphicsPipelineState *self) {
  return self->userSetCullMode;
}

//  writes the data member bool QSSGRhiGraphicsPipelineState::userSetCullMode
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState15userSetCullMode(
    QSSGRhiGraphicsPipelineState *self,
    bool value) {
  self->userSetCullMode = value;
}

//  reads the data member const QSSGRhiShaderPipeline *
//      QSSGRhiGraphicsPipelineState::shaderPipeline
extern "C" Q_DECL_EXPORT
const QSSGRhiShaderPipeline *ritual_get_28QSSGRhiGraphicsPipelineState14shaderPipeline(
    QSSGRhiGraphicsPipelineState *self) {
  return self->shaderPipeline;
}

//  writes the data member const QSSGRhiShaderPipeline *
//      QSSGRhiGraphicsPipelineState::shaderPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState14shaderPipeline(
    QSSGRhiGraphicsPipelineState *self,
    const QSSGRhiShaderPipeline *value) {
  self->shaderPipeline = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiGraphicsPipelineState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiGraphicsPipelineState() {
  return new QMetaType(QMetaType::fromType<QSSGRhiGraphicsPipelineState>());
}
