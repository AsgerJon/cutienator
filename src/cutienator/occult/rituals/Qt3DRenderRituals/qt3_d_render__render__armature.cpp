//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/armature_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/armature_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/uniform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::Armature::Armature()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Armature *ritual_ZN10Qt3DRender6Render8ArmatureC1Ev() {
  return new Qt3DRender::Render::Armature();
}

//  void Qt3DRender::Render::Armature::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render8Armature16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Armature *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::Armature::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render8Armature7cleanupEv(
    Qt3DRender::Render::Armature *self) {
  self->cleanup();
}

//  Qt3DCore::QNodeId Qt3DRender::Render::Armature::skeletonId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render8Armature10skeletonIdEv(
    const Qt3DRender::Render::Armature *self) {
  return new Qt3DCore::QNodeId(self->skeletonId());
}

//  UniformValue &Qt3DRender::Render::Armature::skinningPaletteUniform()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UniformValue *ritual_ZN10Qt3DRender6Render8Armature22skinningPaletteUniformEv(
    Qt3DRender::Render::Armature *self) {
  return &(self->skinningPaletteUniform());
}

//  const UniformValue
//      &Qt3DRender::Render::Armature::skinningPaletteUniform() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UniformValue *ritual_ZNK10Qt3DRender6Render8Armature22skinningPaletteUniformEv(
    const Qt3DRender::Render::Armature *self) {
  return new Qt3DRender::Render::UniformValue(
      self->skinningPaletteUniform());
}

//  void Qt3DRender::Render::Armature::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render8Armature16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Armature *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Armature::syncFromFrontEnd(frontEnd, firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Armature::m_skeletonId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render8Armature12m_skeletonId(
    Qt3DRender::Render::Armature *self) {
  return &self->m_skeletonId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Armature::m_skeletonId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render8Armature12m_skeletonId(
    Qt3DRender::Render::Armature *self,
    const Qt3DCore::QNodeId *value) {
  self->m_skeletonId = *value;
}

//  reads the data member UniformValue
//      Qt3DRender::Render::Armature::m_skinningPaletteUniform
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UniformValue *ritual_get_10Qt3DRender6Render8Armature24m_skinningPaletteUniform(
    Qt3DRender::Render::Armature *self) {
  return &self->m_skinningPaletteUniform;
}

//  writes the data member UniformValue
//      Qt3DRender::Render::Armature::m_skinningPaletteUniform
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render8Armature24m_skinningPaletteUniform(
    Qt3DRender::Render::Armature *self,
    const Qt3DRender::Render::UniformValue *value) {
  self->m_skinningPaletteUniform = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Armature, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Armature() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Armature>());
}
