//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QRhiGraphicsPipeline::TargetBlend, a struct Qt writes inside
//  QRhiGraphicsPipeline: how what a pipeline draws is blended with what one
//  colour attachment of the render target holds, and which of the four
//  channels are written. Qt declares it in 'rhi/qrhi.h' and takes its
//  objects in 'QRhiGraphicsPipeline::setTargetBlends'. It has data members
//  alone, each read and written by rituals of its own. The dev tooling
//  writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiGraphicsPipeline::TargetBlend::TargetBlend(), which the compiler
//      writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_cute_rhi_target_blend_new() {
  return new QRhiGraphicsPipeline::TargetBlend();
}

//  QRhiGraphicsPipeline::TargetBlend::TargetBlend(const
//      QRhiGraphicsPipeline::TargetBlend &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_cute_rhi_target_blend_copy(
    const QRhiGraphicsPipeline::TargetBlend *other) {
  return new QRhiGraphicsPipeline::TargetBlend(*other);
}

//  QRhiGraphicsPipeline::TargetBlend::~TargetBlend(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_drop(
    QRhiGraphicsPipeline::TargetBlend *self) {
  delete self;
}

//  reads the data member ColorMask
//      QRhiGraphicsPipeline::TargetBlend::colorWrite
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_color_write(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->colorWrite.toInt());
}

//  writes the data member ColorMask
//      QRhiGraphicsPipeline::TargetBlend::colorWrite
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_color_write(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->colorWrite = QRhiGraphicsPipeline::ColorMask::fromInt(value);
}

//  reads the data member bool QRhiGraphicsPipeline::TargetBlend::enable
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_target_blend_enable(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return self->enable;
}

//  writes the data member bool QRhiGraphicsPipeline::TargetBlend::enable
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_enable(
    QRhiGraphicsPipeline::TargetBlend *self,
    bool value) {
  self->enable = value;
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcColor
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_src_color(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->srcColor);
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcColor
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_src_color(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->srcColor = static_cast<QRhiGraphicsPipeline::BlendFactor>(value);
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstColor
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_dst_color(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->dstColor);
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstColor
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_dst_color(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->dstColor = static_cast<QRhiGraphicsPipeline::BlendFactor>(value);
}

//  reads the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opColor
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_op_color(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->opColor);
}

//  writes the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opColor
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_op_color(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->opColor = static_cast<QRhiGraphicsPipeline::BlendOp>(value);
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcAlpha
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_src_alpha(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->srcAlpha);
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcAlpha
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_src_alpha(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->srcAlpha = static_cast<QRhiGraphicsPipeline::BlendFactor>(value);
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstAlpha
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_dst_alpha(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->dstAlpha);
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstAlpha
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_dst_alpha(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->dstAlpha = static_cast<QRhiGraphicsPipeline::BlendFactor>(value);
}

//  reads the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opAlpha
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_target_blend_op_alpha(
    const QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->opAlpha);
}

//  writes the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opAlpha
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_target_blend_set_op_alpha(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->opAlpha = static_cast<QRhiGraphicsPipeline::BlendOp>(value);
}
