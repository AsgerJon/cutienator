//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLayerRenderData::GlobalRenderProperties::~GlobalRenderProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGLayerRenderData22GlobalRenderPropertiesD1Ev(
    QSSGLayerRenderData::GlobalRenderProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGLayerRenderData::GlobalRenderProperties::GlobalRenderProperties()
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::GlobalRenderProperties *ritual_ZN19QSSGLayerRenderData22GlobalRenderPropertiesC1Ev() {
  return new QSSGLayerRenderData::GlobalRenderProperties();
}

//  QSSGLayerRenderData::GlobalRenderProperties::GlobalRenderProperties(const
//      QSSGLayerRenderData::GlobalRenderProperties &other)
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::GlobalRenderProperties *ritual_ZN19QSSGLayerRenderData22GlobalRenderPropertiesC1ERKS0_(
    const QSSGLayerRenderData::GlobalRenderProperties *other) {
  return new QSSGLayerRenderData::GlobalRenderProperties(*other);
}

//  reads the data member bool
//      QSSGLayerRenderData::GlobalRenderProperties::isYUpInFramebuffer
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGLayerRenderData22GlobalRenderProperties18isYUpInFramebuffer(
    QSSGLayerRenderData::GlobalRenderProperties *self) {
  return self->isYUpInFramebuffer;
}

//  writes the data member bool
//      QSSGLayerRenderData::GlobalRenderProperties::isYUpInFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData22GlobalRenderProperties18isYUpInFramebuffer(
    QSSGLayerRenderData::GlobalRenderProperties *self,
    bool value) {
  self->isYUpInFramebuffer = value;
}

//  reads the data member bool
//      QSSGLayerRenderData::GlobalRenderProperties::isYUpInNDC
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGLayerRenderData22GlobalRenderProperties10isYUpInNDC(
    QSSGLayerRenderData::GlobalRenderProperties *self) {
  return self->isYUpInNDC;
}

//  writes the data member bool
//      QSSGLayerRenderData::GlobalRenderProperties::isYUpInNDC
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData22GlobalRenderProperties10isYUpInNDC(
    QSSGLayerRenderData::GlobalRenderProperties *self,
    bool value) {
  self->isYUpInNDC = value;
}

//  reads the data member bool
//      QSSGLayerRenderData::GlobalRenderProperties::isClipDepthZeroToOne
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGLayerRenderData22GlobalRenderProperties20isClipDepthZeroToOne(
    QSSGLayerRenderData::GlobalRenderProperties *self) {
  return self->isClipDepthZeroToOne;
}

//  writes the data member bool
//      QSSGLayerRenderData::GlobalRenderProperties::isClipDepthZeroToOne
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData22GlobalRenderProperties20isClipDepthZeroToOne(
    QSSGLayerRenderData::GlobalRenderProperties *self,
    bool value) {
  self->isClipDepthZeroToOne = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLayerRenderData::GlobalRenderProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLayerRenderData_GlobalRenderProperties() {
  return new QMetaType(QMetaType::fromType<QSSGLayerRenderData::GlobalRenderProperties>());
}
