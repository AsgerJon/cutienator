//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QRhiGraphicsPipeline::StencilOpState, a struct Qt writes inside
//  QRhiGraphicsPipeline: what the stencil test of a pipeline does on the
//  faces of one side: the comparison, and what becomes of the stencil value
//  where the test fails, where the depth test fails and where both pass. Qt
//  declares it in 'rhi/qrhi.h' and gives and takes its objects in
//  'QRhiGraphicsPipeline::stencilFront', 'setStencilFront', 'stencilBack'
//  and 'setStencilBack'. It has data members alone, each read and written by
//  rituals of its own. The dev tooling writes no ritual file for a class of
//  that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiGraphicsPipeline::StencilOpState::StencilOpState(), which the
//      compiler writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_cute_rhi_stencil_op_new() {
  return new QRhiGraphicsPipeline::StencilOpState();
}

//  QRhiGraphicsPipeline::StencilOpState::StencilOpState(const
//      QRhiGraphicsPipeline::StencilOpState &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_cute_rhi_stencil_op_copy(
    const QRhiGraphicsPipeline::StencilOpState *other) {
  return new QRhiGraphicsPipeline::StencilOpState(*other);
}

//  QRhiGraphicsPipeline::StencilOpState::~StencilOpState(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stencil_op_drop(
    QRhiGraphicsPipeline::StencilOpState *self) {
  delete self;
}

//  reads the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::failOp
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_stencil_op_fail_op(
    const QRhiGraphicsPipeline::StencilOpState *self) {
  return static_cast<int>(self->failOp);
}

//  writes the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::failOp
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stencil_op_set_fail_op(
    QRhiGraphicsPipeline::StencilOpState *self,
    int value) {
  self->failOp = static_cast<QRhiGraphicsPipeline::StencilOp>(value);
}

//  reads the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::depthFailOp
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_stencil_op_depth_fail_op(
    const QRhiGraphicsPipeline::StencilOpState *self) {
  return static_cast<int>(self->depthFailOp);
}

//  writes the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::depthFailOp
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stencil_op_set_depth_fail_op(
    QRhiGraphicsPipeline::StencilOpState *self,
    int value) {
  self->depthFailOp = static_cast<QRhiGraphicsPipeline::StencilOp>(value);
}

//  reads the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::passOp
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_stencil_op_pass_op(
    const QRhiGraphicsPipeline::StencilOpState *self) {
  return static_cast<int>(self->passOp);
}

//  writes the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::passOp
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stencil_op_set_pass_op(
    QRhiGraphicsPipeline::StencilOpState *self,
    int value) {
  self->passOp = static_cast<QRhiGraphicsPipeline::StencilOp>(value);
}

//  reads the data member CompareOp
//      QRhiGraphicsPipeline::StencilOpState::compareOp
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_stencil_op_compare_op(
    const QRhiGraphicsPipeline::StencilOpState *self) {
  return static_cast<int>(self->compareOp);
}

//  writes the data member CompareOp
//      QRhiGraphicsPipeline::StencilOpState::compareOp
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stencil_op_set_compare_op(
    QRhiGraphicsPipeline::StencilOpState *self,
    int value) {
  self->compareOp = static_cast<QRhiGraphicsPipeline::CompareOp>(value);
}
