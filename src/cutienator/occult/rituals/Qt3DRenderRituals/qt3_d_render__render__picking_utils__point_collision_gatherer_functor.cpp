//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  HitList Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor::
//      computeHits(const std::vector<Entity *> &entities,
//      Qt3DRender::QPickingSettings::PickResultMode mode)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZN10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctor11computeHitsERKSt6vectorIPNS0_6EntityESaIS5_EENS_16QPickingSettings14PickResultModeE(
    Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *self,
    const std::vector<Qt3DRender::Render::Entity *> *entities,
    Qt3DRender::QPickingSettings::PickResultMode mode) {
  return new Qt3DRender::Render::PickingUtils::HitList(
      self->computeHits(
          *entities,
          mode));
}

//  HitList Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor::
//      pick(const Entity *entity) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZNK10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctor4pickEPKNS0_6EntityE(
    const Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *self,
    const Qt3DRender::Render::Entity *entity) {
  return new Qt3DRender::Render::PickingUtils::HitList(self->pick(entity));
}

//  Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor::~PointCo
//      llisionGathererFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctorD1Ev(
    Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *self) {
  delete self;
}

//  a Qt3DRender::Render::PickingUtils::HitList a ritual of
//      Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickingUtils_PointCollisionGathererFunctor__Qt3DRender_Render_PickingUtils_HitList(
    Qt3DRender::Render::PickingUtils::HitList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor::PointCol
//      lisionGathererFunctor()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *ritual_ZN10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctorC1Ev() {
  return new Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor();
}

//  Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor::PointCol
//      lisionGathererFunctor(const
//      Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *ritual_ZN10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctorC1ERKS2_(
    const Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *other) {
  return new Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor(
      *other);
}

//  reads the data member float Qt3DRender::Render::PickingUtils::PointCollis
//      ionGathererFunctor::m_pickWorldSpaceTolerance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctor25m_pickWorldSpaceTolerance(
    Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *self) {
  return self->m_pickWorldSpaceTolerance;
}

//  writes the data member float Qt3DRender::Render::PickingUtils::PointColli
//      sionGathererFunctor::m_pickWorldSpaceTolerance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils29PointCollisionGathererFunctor25m_pickWorldSpaceTolerance(
    Qt3DRender::Render::PickingUtils::PointCollisionGathererFunctor *self,
    float value) {
  self->m_pickWorldSpaceTolerance = value;
}
