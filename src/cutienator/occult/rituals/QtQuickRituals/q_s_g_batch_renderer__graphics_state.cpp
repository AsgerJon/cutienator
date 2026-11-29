//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::GraphicsState::~GraphicsState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13GraphicsStateD1Ev(
    QSGBatchRenderer::GraphicsState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::GraphicsState::GraphicsState()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::GraphicsState *ritual_ZN16QSGBatchRenderer13GraphicsStateC1Ev() {
  return new QSGBatchRenderer::GraphicsState();
}

//  QSGBatchRenderer::GraphicsState::GraphicsState(const
//      QSGBatchRenderer::GraphicsState &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::GraphicsState *ritual_ZN16QSGBatchRenderer13GraphicsStateC1ERKS0_(
    const QSGBatchRenderer::GraphicsState *other) {
  return new QSGBatchRenderer::GraphicsState(*other);
}

//  reads the data member bool QSGBatchRenderer::GraphicsState::depthTest
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer13GraphicsState9depthTest(
    QSGBatchRenderer::GraphicsState *self) {
  return self->depthTest;
}

//  writes the data member bool QSGBatchRenderer::GraphicsState::depthTest
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState9depthTest(
    QSGBatchRenderer::GraphicsState *self,
    bool value) {
  self->depthTest = value;
}

//  reads the data member bool QSGBatchRenderer::GraphicsState::depthWrite
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer13GraphicsState10depthWrite(
    QSGBatchRenderer::GraphicsState *self) {
  return self->depthWrite;
}

//  writes the data member bool QSGBatchRenderer::GraphicsState::depthWrite
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState10depthWrite(
    QSGBatchRenderer::GraphicsState *self,
    bool value) {
  self->depthWrite = value;
}

//  reads the data member QRhiGraphicsPipeline::CompareOp
//      QSGBatchRenderer::GraphicsState::depthFunc
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::CompareOp ritual_get_16QSGBatchRenderer13GraphicsState9depthFunc(
    QSGBatchRenderer::GraphicsState *self) {
  return self->depthFunc;
}

//  writes the data member QRhiGraphicsPipeline::CompareOp
//      QSGBatchRenderer::GraphicsState::depthFunc
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState9depthFunc(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::CompareOp value) {
  self->depthFunc = value;
}

//  reads the data member bool QSGBatchRenderer::GraphicsState::blending
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer13GraphicsState8blending(
    QSGBatchRenderer::GraphicsState *self) {
  return self->blending;
}

//  writes the data member bool QSGBatchRenderer::GraphicsState::blending
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8blending(
    QSGBatchRenderer::GraphicsState *self,
    bool value) {
  self->blending = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::srcColor
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_16QSGBatchRenderer13GraphicsState8srcColor(
    QSGBatchRenderer::GraphicsState *self) {
  return self->srcColor;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::srcColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8srcColor(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->srcColor = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::dstColor
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_16QSGBatchRenderer13GraphicsState8dstColor(
    QSGBatchRenderer::GraphicsState *self) {
  return self->dstColor;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::dstColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8dstColor(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->dstColor = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::srcAlpha
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_16QSGBatchRenderer13GraphicsState8srcAlpha(
    QSGBatchRenderer::GraphicsState *self) {
  return self->srcAlpha;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::srcAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8srcAlpha(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->srcAlpha = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::dstAlpha
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_16QSGBatchRenderer13GraphicsState8dstAlpha(
    QSGBatchRenderer::GraphicsState *self) {
  return self->dstAlpha;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSGBatchRenderer::GraphicsState::dstAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8dstAlpha(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->dstAlpha = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendOp
//      QSGBatchRenderer::GraphicsState::opColor
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendOp ritual_get_16QSGBatchRenderer13GraphicsState7opColor(
    QSGBatchRenderer::GraphicsState *self) {
  return self->opColor;
}

//  writes the data member QRhiGraphicsPipeline::BlendOp
//      QSGBatchRenderer::GraphicsState::opColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState7opColor(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::BlendOp value) {
  self->opColor = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendOp
//      QSGBatchRenderer::GraphicsState::opAlpha
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendOp ritual_get_16QSGBatchRenderer13GraphicsState7opAlpha(
    QSGBatchRenderer::GraphicsState *self) {
  return self->opAlpha;
}

//  writes the data member QRhiGraphicsPipeline::BlendOp
//      QSGBatchRenderer::GraphicsState::opAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState7opAlpha(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::BlendOp value) {
  self->opAlpha = value;
}

//  reads the data member QRhiGraphicsPipeline::ColorMask
//      QSGBatchRenderer::GraphicsState::colorWrite
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer13GraphicsState10colorWrite(
    QSGBatchRenderer::GraphicsState *self) {
  return static_cast<int>(self->colorWrite.toInt());
}

//  writes the data member QRhiGraphicsPipeline::ColorMask
//      QSGBatchRenderer::GraphicsState::colorWrite
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState10colorWrite(
    QSGBatchRenderer::GraphicsState *self,
    int value) {
  self->colorWrite = QFlags<QRhiGraphicsPipeline::ColorMaskComponent>::fromInt(value);
}

//  reads the data member QRhiGraphicsPipeline::CullMode
//      QSGBatchRenderer::GraphicsState::cullMode
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::CullMode ritual_get_16QSGBatchRenderer13GraphicsState8cullMode(
    QSGBatchRenderer::GraphicsState *self) {
  return self->cullMode;
}

//  writes the data member QRhiGraphicsPipeline::CullMode
//      QSGBatchRenderer::GraphicsState::cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8cullMode(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::CullMode value) {
  self->cullMode = value;
}

//  reads the data member bool QSGBatchRenderer::GraphicsState::usesScissor
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer13GraphicsState11usesScissor(
    QSGBatchRenderer::GraphicsState *self) {
  return self->usesScissor;
}

//  writes the data member bool QSGBatchRenderer::GraphicsState::usesScissor
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState11usesScissor(
    QSGBatchRenderer::GraphicsState *self,
    bool value) {
  self->usesScissor = value;
}

//  reads the data member bool QSGBatchRenderer::GraphicsState::stencilTest
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer13GraphicsState11stencilTest(
    QSGBatchRenderer::GraphicsState *self) {
  return self->stencilTest;
}

//  writes the data member bool QSGBatchRenderer::GraphicsState::stencilTest
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState11stencilTest(
    QSGBatchRenderer::GraphicsState *self,
    bool value) {
  self->stencilTest = value;
}

//  reads the data member int QSGBatchRenderer::GraphicsState::sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer13GraphicsState11sampleCount(
    QSGBatchRenderer::GraphicsState *self) {
  return self->sampleCount;
}

//  writes the data member int QSGBatchRenderer::GraphicsState::sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState11sampleCount(
    QSGBatchRenderer::GraphicsState *self,
    int value) {
  self->sampleCount = value;
}

//  reads the data member QSGGeometry::DrawingMode
//      QSGBatchRenderer::GraphicsState::drawMode
extern "C" Q_DECL_EXPORT
QSGGeometry::DrawingMode ritual_get_16QSGBatchRenderer13GraphicsState8drawMode(
    QSGBatchRenderer::GraphicsState *self) {
  return self->drawMode;
}

//  writes the data member QSGGeometry::DrawingMode
//      QSGBatchRenderer::GraphicsState::drawMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState8drawMode(
    QSGBatchRenderer::GraphicsState *self,
    QSGGeometry::DrawingMode value) {
  self->drawMode = value;
}

//  reads the data member float QSGBatchRenderer::GraphicsState::lineWidth
extern "C" Q_DECL_EXPORT
float ritual_get_16QSGBatchRenderer13GraphicsState9lineWidth(
    QSGBatchRenderer::GraphicsState *self) {
  return self->lineWidth;
}

//  writes the data member float QSGBatchRenderer::GraphicsState::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState9lineWidth(
    QSGBatchRenderer::GraphicsState *self,
    float value) {
  self->lineWidth = value;
}

//  reads the data member QRhiGraphicsPipeline::PolygonMode
//      QSGBatchRenderer::GraphicsState::polygonMode
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::PolygonMode ritual_get_16QSGBatchRenderer13GraphicsState11polygonMode(
    QSGBatchRenderer::GraphicsState *self) {
  return self->polygonMode;
}

//  writes the data member QRhiGraphicsPipeline::PolygonMode
//      QSGBatchRenderer::GraphicsState::polygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState11polygonMode(
    QSGBatchRenderer::GraphicsState *self,
    QRhiGraphicsPipeline::PolygonMode value) {
  self->polygonMode = value;
}

//  reads the data member int QSGBatchRenderer::GraphicsState::multiViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer13GraphicsState14multiViewCount(
    QSGBatchRenderer::GraphicsState *self) {
  return self->multiViewCount;
}

//  writes the data member int
//      QSGBatchRenderer::GraphicsState::multiViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13GraphicsState14multiViewCount(
    QSGBatchRenderer::GraphicsState *self,
    int value) {
  self->multiViewCount = value;
}
