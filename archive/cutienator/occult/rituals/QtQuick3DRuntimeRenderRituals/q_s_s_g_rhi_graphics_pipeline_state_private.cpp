//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGRhiGraphicsPipelineStatePrivate::setShaderPipeline(QSSGRhiGraphi
//      csPipelineState &ps, const QSSGRhiShaderPipeline *pipeline)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QSSGRhiGraphicsPipelineStatePrivate17setShaderPipelineER28QSSGRhiGraphicsPipelineStatePK21QSSGRhiShaderPipeline(
    QSSGRhiGraphicsPipelineState *ps,
    const QSSGRhiShaderPipeline *pipeline) {
  QSSGRhiGraphicsPipelineStatePrivate::setShaderPipeline(*ps, pipeline);
}

//  const QSSGRhiShaderPipeline
//      *QSSGRhiGraphicsPipelineStatePrivate::getShaderPipeline(const
//      QSSGRhiGraphicsPipelineState &ps)
extern "C" Q_DECL_EXPORT
const QSSGRhiShaderPipeline *ritual_ZN35QSSGRhiGraphicsPipelineStatePrivate17getShaderPipelineERK28QSSGRhiGraphicsPipelineState(
    const QSSGRhiGraphicsPipelineState *ps) {
  return QSSGRhiGraphicsPipelineStatePrivate::getShaderPipeline(*ps);
}

//  QSSGRhiGraphicsPipelineStatePrivate::~QSSGRhiGraphicsPipelineStatePrivate
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QSSGRhiGraphicsPipelineStatePrivateD1Ev(
    QSSGRhiGraphicsPipelineStatePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiGraphicsPipelineStatePrivate::QSSGRhiGraphicsPipelineStatePrivate(
//      )
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineStatePrivate *ritual_ZN35QSSGRhiGraphicsPipelineStatePrivateC1Ev() {
  return new QSSGRhiGraphicsPipelineStatePrivate();
}

//  QSSGRhiGraphicsPipelineStatePrivate::QSSGRhiGraphicsPipelineStatePrivate(
//      const QSSGRhiGraphicsPipelineStatePrivate &other)
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineStatePrivate *ritual_ZN35QSSGRhiGraphicsPipelineStatePrivateC1ERKS_(
    const QSSGRhiGraphicsPipelineStatePrivate *other) {
  return new QSSGRhiGraphicsPipelineStatePrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiGraphicsPipelineStatePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiGraphicsPipelineStatePrivate() {
  return new QMetaType(QMetaType::fromType<QSSGRhiGraphicsPipelineStatePrivate>());
}
