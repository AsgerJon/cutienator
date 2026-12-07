//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGraphicsPipeline::StencilOpState::~StencilOpState()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRhiGraphicsPipeline14StencilOpStateD1Ev(
    QRhiGraphicsPipeline::StencilOpState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiGraphicsPipeline::StencilOpState::StencilOpState()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_ZN20QRhiGraphicsPipeline14StencilOpStateC1Ev() {
  return new QRhiGraphicsPipeline::StencilOpState();
}

//  QRhiGraphicsPipeline::StencilOpState::StencilOpState(const
//      QRhiGraphicsPipeline::StencilOpState &other)
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_ZN20QRhiGraphicsPipeline14StencilOpStateC1ERKS0_(
    const QRhiGraphicsPipeline::StencilOpState *other) {
  return new QRhiGraphicsPipeline::StencilOpState(*other);
}

//  reads the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::failOp
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOp ritual_get_20QRhiGraphicsPipeline14StencilOpState6failOp(
    QRhiGraphicsPipeline::StencilOpState *self) {
  return self->failOp;
}

//  writes the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::failOp
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline14StencilOpState6failOp(
    QRhiGraphicsPipeline::StencilOpState *self,
    QRhiGraphicsPipeline::StencilOp value) {
  self->failOp = value;
}

//  reads the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::depthFailOp
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOp ritual_get_20QRhiGraphicsPipeline14StencilOpState11depthFailOp(
    QRhiGraphicsPipeline::StencilOpState *self) {
  return self->depthFailOp;
}

//  writes the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::depthFailOp
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline14StencilOpState11depthFailOp(
    QRhiGraphicsPipeline::StencilOpState *self,
    QRhiGraphicsPipeline::StencilOp value) {
  self->depthFailOp = value;
}

//  reads the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::passOp
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOp ritual_get_20QRhiGraphicsPipeline14StencilOpState6passOp(
    QRhiGraphicsPipeline::StencilOpState *self) {
  return self->passOp;
}

//  writes the data member StencilOp
//      QRhiGraphicsPipeline::StencilOpState::passOp
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline14StencilOpState6passOp(
    QRhiGraphicsPipeline::StencilOpState *self,
    QRhiGraphicsPipeline::StencilOp value) {
  self->passOp = value;
}

//  reads the data member CompareOp
//      QRhiGraphicsPipeline::StencilOpState::compareOp
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::CompareOp ritual_get_20QRhiGraphicsPipeline14StencilOpState9compareOp(
    QRhiGraphicsPipeline::StencilOpState *self) {
  return self->compareOp;
}

//  writes the data member CompareOp
//      QRhiGraphicsPipeline::StencilOpState::compareOp
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline14StencilOpState9compareOp(
    QRhiGraphicsPipeline::StencilOpState *self,
    QRhiGraphicsPipeline::CompareOp value) {
  self->compareOp = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiGraphicsPipeline::StencilOpState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGraphicsPipeline_StencilOpState() {
  return new QMetaType(QMetaType::fromType<QRhiGraphicsPipeline::StencilOpState>());
}
