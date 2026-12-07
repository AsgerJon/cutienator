//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContextStats::PerLayerInfo::PerLayerInfo()
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::PerLayerInfo *ritual_ZN19QSSGRhiContextStats12PerLayerInfoC1Ev() {
  return new QSSGRhiContextStats::PerLayerInfo();
}

//  QSSGRhiContextStats::PerLayerInfo::~PerLayerInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats12PerLayerInfoD1Ev(
    QSSGRhiContextStats::PerLayerInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGRhiContextStats::PerLayerInfo::PerLayerInfo(const
//      QSSGRhiContextStats::PerLayerInfo &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::PerLayerInfo *ritual_ZN19QSSGRhiContextStats12PerLayerInfoC1ERKS0_(
    const QSSGRhiContextStats::PerLayerInfo *other) {
  return new QSSGRhiContextStats::PerLayerInfo(*other);
}

//  reads the data member QVector<RenderPassInfo>
//      QSSGRhiContextStats::PerLayerInfo::renderPasses
extern "C" Q_DECL_EXPORT
QList<QSSGRhiContextStats::RenderPassInfo> *ritual_get_19QSSGRhiContextStats12PerLayerInfo12renderPasses(
    QSSGRhiContextStats::PerLayerInfo *self) {
  return &self->renderPasses;
}

//  writes the data member QVector<RenderPassInfo>
//      QSSGRhiContextStats::PerLayerInfo::renderPasses
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats12PerLayerInfo12renderPasses(
    QSSGRhiContextStats::PerLayerInfo *self,
    const QList<QSSGRhiContextStats::RenderPassInfo> *value) {
  self->renderPasses = *value;
}

//  reads the data member RenderPassInfo
//      QSSGRhiContextStats::PerLayerInfo::externalRenderPass
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::RenderPassInfo *ritual_get_19QSSGRhiContextStats12PerLayerInfo18externalRenderPass(
    QSSGRhiContextStats::PerLayerInfo *self) {
  return &self->externalRenderPass;
}

//  writes the data member RenderPassInfo
//      QSSGRhiContextStats::PerLayerInfo::externalRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats12PerLayerInfo18externalRenderPass(
    QSSGRhiContextStats::PerLayerInfo *self,
    const QSSGRhiContextStats::RenderPassInfo *value) {
  self->externalRenderPass = *value;
}

//  reads the data member int
//      QSSGRhiContextStats::PerLayerInfo::currentRenderPassIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGRhiContextStats12PerLayerInfo22currentRenderPassIndex(
    QSSGRhiContextStats::PerLayerInfo *self) {
  return self->currentRenderPassIndex;
}

//  writes the data member int
//      QSSGRhiContextStats::PerLayerInfo::currentRenderPassIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats12PerLayerInfo22currentRenderPassIndex(
    QSSGRhiContextStats::PerLayerInfo *self,
    int value) {
  self->currentRenderPassIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextStats::PerLayerInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextStats_PerLayerInfo() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextStats::PerLayerInfo>());
}
