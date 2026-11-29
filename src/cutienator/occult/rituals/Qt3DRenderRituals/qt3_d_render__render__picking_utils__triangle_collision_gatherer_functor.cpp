//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  HitList Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFuncto
//      r::computeHits(const std::vector<Entity *> &entities,
//      Qt3DRender::QPickingSettings::PickResultMode mode)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctor11computeHitsERKSt6vectorIPNS0_6EntityESaIS5_EENS_16QPickingSettings14PickResultModeE(
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self,
    const std::vector<Qt3DRender::Render::Entity *> *entities,
    Qt3DRender::QPickingSettings::PickResultMode mode) {
  return new Qt3DRender::Render::PickingUtils::HitList(
      self->computeHits(
          *entities,
          mode));
}

//  HitList Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFuncto
//      r::pick(const Entity *entity) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZNK10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctor4pickEPKNS0_6EntityE(
    const Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self,
    const Qt3DRender::Render::Entity *entity) {
  return new Qt3DRender::Render::PickingUtils::HitList(self->pick(entity));
}

//  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::~Tria
//      ngleCollisionGathererFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctorD1Ev(
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self) {
  delete self;
}

//  a Qt3DRender::Render::PickingUtils::HitList a ritual of
//      Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickingUtils_TriangleCollisionGathererFunctor__Qt3DRender_Render_PickingUtils_HitList(
    Qt3DRender::Render::PickingUtils::HitList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::Trian
//      gleCollisionGathererFunctor()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctorC1Ev() {
  return new Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor();
}

//  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::Trian
//      gleCollisionGathererFunctor(const
//      Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctorC1ERKS2_(
    const Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *other) {
  return new Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor(
      *other);
}

//  reads the data member bool Qt3DRender::Render::PickingUtils::TriangleColl
//      isionGathererFunctor::m_frontFaceRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctor20m_frontFaceRequested(
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self) {
  return self->m_frontFaceRequested;
}

//  writes the data member bool Qt3DRender::Render::PickingUtils::TriangleCol
//      lisionGathererFunctor::m_frontFaceRequested
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctor20m_frontFaceRequested(
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self,
    bool value) {
  self->m_frontFaceRequested = value;
}

//  reads the data member bool Qt3DRender::Render::PickingUtils::TriangleColl
//      isionGathererFunctor::m_backFaceRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctor19m_backFaceRequested(
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self) {
  return self->m_backFaceRequested;
}

//  writes the data member bool Qt3DRender::Render::PickingUtils::TriangleCol
//      lisionGathererFunctor::m_backFaceRequested
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctor19m_backFaceRequested(
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor *self,
    bool value) {
  self->m_backFaceRequested = value;
}
