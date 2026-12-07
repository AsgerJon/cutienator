//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/renderviewjobutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/renderviewjobutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::RenderPassParameterData::~RenderPassParameterData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render23RenderPassParameterDataD1Ev(
    Qt3DRender::Render::RenderPassParameterData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DRender::Render::RenderPassParameterData::RenderPassParameterData()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderPassParameterData *ritual_ZN10Qt3DRender6Render23RenderPassParameterDataC1Ev() {
  return new Qt3DRender::Render::RenderPassParameterData();
}

//  Qt3DRender::Render::RenderPassParameterData::RenderPassParameterData(cons
//      t Qt3DRender::Render::RenderPassParameterData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderPassParameterData *ritual_ZN10Qt3DRender6Render23RenderPassParameterDataC1ERKS1_(
    const Qt3DRender::Render::RenderPassParameterData *other) {
  return new Qt3DRender::Render::RenderPassParameterData(*other);
}

//  reads the data member RenderPass *
//      Qt3DRender::Render::RenderPassParameterData::pass
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderPass *ritual_get_10Qt3DRender6Render23RenderPassParameterData4pass(
    Qt3DRender::Render::RenderPassParameterData *self) {
  return self->pass;
}

//  writes the data member RenderPass *
//      Qt3DRender::Render::RenderPassParameterData::pass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render23RenderPassParameterData4pass(
    Qt3DRender::Render::RenderPassParameterData *self,
    Qt3DRender::Render::RenderPass *value) {
  self->pass = value;
}

//  reads the data member ParameterInfoList
//      Qt3DRender::Render::RenderPassParameterData::parameterInfo
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::ParameterInfo> *ritual_get_10Qt3DRender6Render23RenderPassParameterData13parameterInfo(
    Qt3DRender::Render::RenderPassParameterData *self) {
  return &self->parameterInfo;
}

//  writes the data member ParameterInfoList
//      Qt3DRender::Render::RenderPassParameterData::parameterInfo
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render23RenderPassParameterData13parameterInfo(
    Qt3DRender::Render::RenderPassParameterData *self,
    const QList<Qt3DRender::Render::ParameterInfo> *value) {
  self->parameterInfo = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::RenderPassParameterData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_RenderPassParameterData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::RenderPassParameterData>());
}
