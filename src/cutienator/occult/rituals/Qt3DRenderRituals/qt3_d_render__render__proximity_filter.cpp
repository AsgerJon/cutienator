//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/proximityfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/proximityfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::Render::ProximityFilter::ProximityFilter()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ProximityFilter *ritual_ZN10Qt3DRender6Render15ProximityFilterC1Ev() {
  return new Qt3DRender::Render::ProximityFilter();
}

//  void Qt3DRender::Render::ProximityFilter::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15ProximityFilter16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ProximityFilter *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  float Qt3DRender::Render::ProximityFilter::distanceThreshold() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render15ProximityFilter17distanceThresholdEv(
    const Qt3DRender::Render::ProximityFilter *self) {
  return self->distanceThreshold();
}

//  Qt3DCore::QNodeId Qt3DRender::Render::ProximityFilter::entityId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render15ProximityFilter8entityIdEv(
    const Qt3DRender::Render::ProximityFilter *self) {
  return new Qt3DCore::QNodeId(self->entityId());
}

//  void Qt3DRender::Render::ProximityFilter::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render15ProximityFilter16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ProximityFilter *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::ProximityFilter::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float
//      Qt3DRender::Render::ProximityFilter::m_distanceThreshold
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render15ProximityFilter19m_distanceThreshold(
    Qt3DRender::Render::ProximityFilter *self) {
  return self->m_distanceThreshold;
}

//  writes the data member float
//      Qt3DRender::Render::ProximityFilter::m_distanceThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15ProximityFilter19m_distanceThreshold(
    Qt3DRender::Render::ProximityFilter *self,
    float value) {
  self->m_distanceThreshold = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::ProximityFilter::m_entityId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render15ProximityFilter10m_entityId(
    Qt3DRender::Render::ProximityFilter *self) {
  return &self->m_entityId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::ProximityFilter::m_entityId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15ProximityFilter10m_entityId(
    Qt3DRender::Render::ProximityFilter *self,
    const Qt3DCore::QNodeId *value) {
  self->m_entityId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ProximityFilter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ProximityFilter() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ProximityFilter>());
}
