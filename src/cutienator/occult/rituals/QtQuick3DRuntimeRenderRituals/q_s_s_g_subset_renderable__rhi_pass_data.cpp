//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSubsetRenderable::RhiPassData::~RhiPassData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGSubsetRenderable11RhiPassDataD1Ev(
    QSSGSubsetRenderable::RhiPassData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSubsetRenderable::RhiPassData::RhiPassData()
extern "C" Q_DECL_EXPORT
QSSGSubsetRenderable::RhiPassData *ritual_ZN20QSSGSubsetRenderable11RhiPassDataC1Ev() {
  return new QSSGSubsetRenderable::RhiPassData();
}

//  QSSGSubsetRenderable::RhiPassData::RhiPassData(const
//      QSSGSubsetRenderable::RhiPassData &other)
extern "C" Q_DECL_EXPORT
QSSGSubsetRenderable::RhiPassData *ritual_ZN20QSSGSubsetRenderable11RhiPassDataC1ERKS0_(
    const QSSGSubsetRenderable::RhiPassData *other) {
  return new QSSGSubsetRenderable::RhiPassData(*other);
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGSubsetRenderable::RhiPassData::pipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_20QSSGSubsetRenderable11RhiPassData8pipeline(
    QSSGSubsetRenderable::RhiPassData *self) {
  return self->pipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGSubsetRenderable::RhiPassData::pipeline
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable11RhiPassData8pipeline(
    QSSGSubsetRenderable::RhiPassData *self,
    QRhiGraphicsPipeline *value) {
  self->pipeline = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGSubsetRenderable::RhiPassData::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_20QSSGSubsetRenderable11RhiPassData3srb(
    QSSGSubsetRenderable::RhiPassData *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGSubsetRenderable::RhiPassData::srb
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable11RhiPassData3srb(
    QSSGSubsetRenderable::RhiPassData *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSubsetRenderable::RhiPassData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSubsetRenderable_RhiPassData() {
  return new QMetaType(QMetaType::fromType<QSSGSubsetRenderable::RhiPassData>());
}
