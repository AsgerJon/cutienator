//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGGraphicsPipelineStateKey QSSGGraphicsPipelineStateKey::create(const
//      QSSGRhiGraphicsPipelineState &state, const QRhiRenderPassDescriptor
//      *rpDesc, const QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_ZN28QSSGGraphicsPipelineStateKey6createERK28QSSGRhiGraphicsPipelineStatePK24QRhiRenderPassDescriptorPK26QRhiShaderResourceBindings(
    const QSSGRhiGraphicsPipelineState *state,
    const QRhiRenderPassDescriptor *rpDesc,
    const QRhiShaderResourceBindings *srb) {
  return new QSSGGraphicsPipelineStateKey(
      QSSGGraphicsPipelineStateKey::create(
          *state,
          rpDesc,
          srb));
}

//  QSSGGraphicsPipelineStateKey::~QSSGGraphicsPipelineStateKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGGraphicsPipelineStateKeyD1Ev(
    QSSGGraphicsPipelineStateKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey()
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_ZN28QSSGGraphicsPipelineStateKeyC1Ev() {
  return new QSSGGraphicsPipelineStateKey();
}

//  QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey(const
//      QSSGGraphicsPipelineStateKey &other)
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_ZN28QSSGGraphicsPipelineStateKeyC1ERKS_(
    const QSSGGraphicsPipelineStateKey *other) {
  return new QSSGGraphicsPipelineStateKey(*other);
}

//  reads the data member QSSGRhiGraphicsPipelineState
//      QSSGGraphicsPipelineStateKey::state
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_28QSSGGraphicsPipelineStateKey5state(
    QSSGGraphicsPipelineStateKey *self) {
  return &self->state;
}

//  writes the data member QSSGRhiGraphicsPipelineState
//      QSSGGraphicsPipelineStateKey::state
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGGraphicsPipelineStateKey5state(
    QSSGGraphicsPipelineStateKey *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->state = *value;
}

//  reads the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::renderTargetDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_28QSSGGraphicsPipelineStateKey23renderTargetDescription(
    QSSGGraphicsPipelineStateKey *self) {
  return &self->renderTargetDescription;
}

//  writes the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::renderTargetDescription
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGGraphicsPipelineStateKey23renderTargetDescription(
    QSSGGraphicsPipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->renderTargetDescription = *value;
}

//  reads the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_28QSSGGraphicsPipelineStateKey20srbLayoutDescription(
    QSSGGraphicsPipelineStateKey *self) {
  return &self->srbLayoutDescription;
}

//  writes the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGGraphicsPipelineStateKey20srbLayoutDescription(
    QSSGGraphicsPipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->srbLayoutDescription = *value;
}
