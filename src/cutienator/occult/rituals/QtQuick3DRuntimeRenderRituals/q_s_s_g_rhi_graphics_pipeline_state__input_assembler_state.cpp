//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiGraphicsPipelineState::InputAssemblerState::InputAssemblerState()
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState::InputAssemblerState *ritual_ZN28QSSGRhiGraphicsPipelineState19InputAssemblerStateC1Ev() {
  return new QSSGRhiGraphicsPipelineState::InputAssemblerState();
}

//  reads the data member QRhiVertexInputLayout
//      QSSGRhiGraphicsPipelineState::InputAssemblerState::inputLayout
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_get_28QSSGRhiGraphicsPipelineState19InputAssemblerState11inputLayout(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self) {
  return &self->inputLayout;
}

//  writes the data member QRhiVertexInputLayout
//      QSSGRhiGraphicsPipelineState::InputAssemblerState::inputLayout
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState19InputAssemblerState11inputLayout(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self,
    const QRhiVertexInputLayout *value) {
  self->inputLayout = *value;
}

//  reads the data member QRhiGraphicsPipeline::Topology
//      QSSGRhiGraphicsPipelineState::InputAssemblerState::topology
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::Topology ritual_get_28QSSGRhiGraphicsPipelineState19InputAssemblerState8topology(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self) {
  return self->topology;
}

//  writes the data member QRhiGraphicsPipeline::Topology
//      QSSGRhiGraphicsPipelineState::InputAssemblerState::topology
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState19InputAssemblerState8topology(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self,
    QRhiGraphicsPipeline::Topology value) {
  self->topology = value;
}

//  reads the data member quint8
//      QSSGRhiGraphicsPipelineState::InputAssemblerState::targetCount
extern "C" Q_DECL_EXPORT
quint8 ritual_get_28QSSGRhiGraphicsPipelineState19InputAssemblerState11targetCount(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self) {
  return self->targetCount;
}

//  writes the data member quint8
//      QSSGRhiGraphicsPipelineState::InputAssemblerState::targetCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRhiGraphicsPipelineState19InputAssemblerState11targetCount(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self,
    quint8 value) {
  self->targetCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGRhiGraphicsPipelineState::InputAssemblerState::~InputAssemblerState()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRhiGraphicsPipelineState19InputAssemblerStateD1Ev(
    QSSGRhiGraphicsPipelineState::InputAssemblerState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiGraphicsPipelineState::InputAssemblerState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiGraphicsPipelineState_InputAssemblerState() {
  return new QMetaType(QMetaType::fromType<QSSGRhiGraphicsPipelineState::InputAssemblerState>());
}
