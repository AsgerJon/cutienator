//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
//  6.12.0. Changes made here are lost, save
//  ritual_cute_collision_gatherer_compute_hits,
//  ritual_cute_collision_hit_list_size and
//  ritual_cute_collision_hit_list_at, written by hand on 2026-12-06, and
//  ritual_cute_collision_hit_list_sorted, written by hand on 2026-12-07,
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pickboundingvolumeutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pickboundingvolumeutils_p.h>
#include <Qt3DRender/private/geometryrenderer_p.h>
#include <Qt3DRender/private/framegraphnode_p.h>
#include <Qt3DRender/private/cameralens_p.h>
#include <Qt3DRender/private/cameraselectornode_p.h>
#include <Qt3DRender/private/viewportnode_p.h>
#include <Qt3DRender/private/rendersurfaceselector_p.h>
#include <Qt3DRender/private/triangleboundingvolume_p.h>
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/sphere_p.h>
#include <Qt3DRender/private/entity_p.h>
#include <Qt3DRender/private/trianglesvisitor_p.h>
#include <Qt3DRender/private/segmentsvisitor_p.h>
#include <Qt3DRender/private/pointsvisitor_p.h>
#include <Qt3DRender/private/layer_p.h>
#include <Qt3DRender/private/layerfilternode_p.h>
#include <Qt3DRender/private/rendersettings_p.h>
#include <Qt3DRender/private/filterlayerentityjob_p.h>
#include <vector>
#include <algorithm>
#include <functional>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 477, as _ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor13rayHitsEntityEPKNS0_6EntityE
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline bool AbstractCollisionGathererFunctor::rayHitsEntity(const Entity *entity) const
{
    QRayCastingService rayCasting;
    const QCollisionQueryResult::Hit queryResult = rayCasting.query(m_ray, entity->worldBoundingVolume());
    return queryResult.m_distance >= 0.f;
}
}  // namespace Qt3DRender::Render::PickingUtils

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 484, as _ZN10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor8sortHitsERSt6vectorINS_10RayCasting21QCollisionQueryResult3HitESaIS6_EE
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline void AbstractCollisionGathererFunctor::sortHits(HitList &results)
{
    auto compareHitsDistance = [](const HitList::value_type &a,
                                  const HitList::value_type &b) {
        return a.m_distance < b.m_distance;
    };
    std::sort(results.begin(), results.end(), compareHitsDistance);
}
}  // namespace Qt3DRender::Render::PickingUtils

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 454, as _ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctorclEPKNS0_6EntityE
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline HitList AbstractCollisionGathererFunctor::operator ()(const Entity *entity) const
{
    if (m_objectPickersRequired) {
        HObjectPicker objectPickerHandle = entity->componentHandle<ObjectPicker>();

        // If the Entity which actually received the hit doesn't have
        // an object picker component, we need to check the parent if it has one ...
        auto parentEntity = entity;
        while (objectPickerHandle.isNull() && parentEntity != nullptr) {
            parentEntity = parentEntity->parent();
            if (parentEntity != nullptr)
                objectPickerHandle = parentEntity->componentHandle<ObjectPicker>();
        }

        ObjectPicker *objectPicker = m_manager->objectPickerManager()->data(objectPickerHandle);
        if (objectPicker == nullptr || !objectPicker->isEnabled())
            return {};   // don't bother picking entities that don't
                         // have an object picker, or if it's disabled
    }

    return pick(entity);
}
}  // namespace Qt3DRender::Render::PickingUtils
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::~Abst
//      ractCollisionGathererFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctorD1Ev(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self) {
  delete self;
}

//  HitList Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFuncto
//      r::computeHits(const std::vector<Entity *> &entities,
//      Qt3DRender::QPickingSettings::PickResultMode mode)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZN10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor11computeHitsERKSt6vectorIPNS0_6EntityESaIS5_EENS_16QPickingSettings14PickResultModeE(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    const std::vector<Qt3DRender::Render::Entity *> *entities,
    Qt3DRender::QPickingSettings::PickResultMode mode) {
  return new Qt3DRender::Render::PickingUtils::HitList(
      self->computeHits(
          *entities,
          mode));
}

//  HitList Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFuncto
//      r::pick(const Entity *entity) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor4pickEPKNS0_6EntityE(
    const Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    const Qt3DRender::Render::Entity *entity) {
  return new Qt3DRender::Render::PickingUtils::HitList(self->pick(entity));
}

//  bool Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
//      rayHitsEntity(const Entity *entity) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor13rayHitsEntityEPKNS0_6EntityE(
    const Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    const Qt3DRender::Render::Entity *entity) {
  return self->rayHitsEntity(entity);
}

//  void Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
//      sortHits(HitList &results)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor8sortHitsERSt6vectorINS_10RayCasting21QCollisionQueryResult3HitESaIS6_EE(
    Qt3DRender::Render::PickingUtils::HitList *results) {
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::sortHits(
      *results);
}

//  a Qt3DRender::Render::PickingUtils::HitList a ritual of
//      Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickingUtils_AbstractCollisionGathererFunctor__Qt3DRender_Render_PickingUtils_HitList(
    Qt3DRender::Render::PickingUtils::HitList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qray3d_p.h>

//  reads the data member bool Qt3DRender::Render::PickingUtils::AbstractColl
//      isionGathererFunctor::m_objectPickersRequired
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor23m_objectPickersRequired(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self) {
  return self->m_objectPickersRequired;
}

//  writes the data member bool Qt3DRender::Render::PickingUtils::AbstractCol
//      lisionGathererFunctor::m_objectPickersRequired
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor23m_objectPickersRequired(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    bool value) {
  self->m_objectPickersRequired = value;
}

//  reads the data member NodeManagers * Qt3DRender::Render::PickingUtils::Ab
//      stractCollisionGathererFunctor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor9m_manager(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers * Qt3DRender::Render::PickingUtils::A
//      bstractCollisionGathererFunctor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor9m_manager(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member RayCasting::QRay3D
//      Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m
//      _ray
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_get_10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor5m_ray(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self) {
  return &self->m_ray;
}

//  writes the data member RayCasting::QRay3D
//      Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m
//      _ray
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctor5m_ray(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    const Qt3DRender::RayCasting::QRay3D *value) {
  self->m_ray = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  HitList Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFuncto
//      r::operator()(const Entity *entity) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGathererFunctorclEPKNS0_6EntityE(
    const Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    const Qt3DRender::Render::Entity *entity) {
  return new Qt3DRender::Render::PickingUtils::HitList(
      self->operator()(
          entity));
}

//  Written by hand on 2026-12-06, for
//  AbstractCollisionGathererFunctor.computeHits: Qt's 'HitList
//  computeHits(const std::vector<Entity *> &entities,
//  QPickingSettings::PickResultMode mode)' with the std::vector made here
//  of the addresses of the entities Python hands over, as an array, and
//  their count. Python takes the list Qt gives back by the two rituals
//  below and removes it by the ritual of RitualGenerator that drops a
//  HitList.
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *
ritual_cute_collision_gatherer_compute_hits(
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor *self,
    Qt3DRender::Render::Entity *const *items,
    qsizetype count,
    int mode) {
  const std::vector<Qt3DRender::Render::Entity *> entities(
      items, items + count);
  return new Qt3DRender::Render::PickingUtils::HitList(self->computeHits(
      entities, Qt3DRender::QPickingSettings::PickResultMode(mode)));
}

//  Written by hand on 2026-12-06, for
//  AbstractCollisionGathererFunctor.computeHits: how many hits a HitList
//  holds.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_collision_hit_list_size(
    const Qt3DRender::Render::PickingUtils::HitList *hits) {
  return qsizetype(hits->size());
}

//  Written by hand on 2026-12-06, for
//  AbstractCollisionGathererFunctor.computeHits: a new copy of one hit of
//  a HitList, which Python owns and removes by the destructor ritual of
//  QCollisionQueryResult::Hit.
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit *
ritual_cute_collision_hit_list_at(
    const Qt3DRender::Render::PickingUtils::HitList *hits,
    qsizetype index) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult::Hit(
      hits->at(std::size_t(index)));
}

//  Written by hand on 2026-12-07, for
//  AbstractCollisionGathererFunctor.sortHits: Qt's 'static void
//  sortHits(HitList &results)' on a HitList made here of copies of the hits
//  Python hands over, as an array of their addresses, and their count. Qt
//  sorts that list in place; Python takes the sorted hits by the two
//  rituals above and removes the list by the ritual of RitualGenerator that
//  drops a HitList. A list is made here, as Python's own list of cute hits
//  is no std::vector Qt could sort.
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *
ritual_cute_collision_hit_list_sorted(
    const Qt3DRender::RayCasting::QCollisionQueryResult::Hit *const *items,
    qsizetype count) {
  using namespace Qt3DRender::Render::PickingUtils;
  auto *hits = new HitList();
  hits->reserve(std::size_t(count));
  for (qsizetype index = 0; index < count; ++index)
    hits->push_back(*items[index]);
  AbstractCollisionGathererFunctor::sortHits(*hits);
  return hits;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PickingUtils_AbstractCollisionGathererFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor>());
}
