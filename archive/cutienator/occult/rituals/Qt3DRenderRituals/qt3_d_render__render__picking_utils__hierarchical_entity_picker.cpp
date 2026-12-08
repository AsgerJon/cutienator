//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pickboundingvolumeutils_p.h>
#include <Qt3DRender/private/qray3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QHash>
#include <Qt3DCore/Qt3DCore>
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

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 729, as _ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPickerC1ERKNS_10RayCasting6QRay3DEb
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline HierarchicalEntityPicker::HierarchicalEntityPicker(const QRay3D &ray, bool requireObjectPicker)
    : m_ray(ray)
    , m_objectPickersRequired(requireObjectPicker)
{
}
}  // namespace Qt3DRender::Render::PickingUtils

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 735, as _ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker17setLayerFilterIdsERK5QListIN8Qt3DCore7QNodeIdEE
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline void HierarchicalEntityPicker::setLayerFilterIds(const Qt3DCore::QNodeIdVector &layerFilterIds)
{
    m_layerFilterIds = layerFilterIds;
}
}  // namespace Qt3DRender::Render::PickingUtils

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 740, as _ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker11setLayerIdsERK5QListIN8Qt3DCore7QNodeIdEENS_18QAbstractRayCaster10FilterModeE
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline void HierarchicalEntityPicker::setLayerIds(const Qt3DCore::QNodeIdVector &layerIds,
                                           QAbstractRayCaster::FilterMode mode)
{
    m_layerIds = layerIds;
    m_layerFilterMode = mode;
}
}  // namespace Qt3DRender::Render::PickingUtils

//  from ../qt3d/src/render/jobs/pickboundingvolumeutils.cpp, line 747, as _ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker11collectHitsEPNS0_12NodeManagersEPNS0_6EntityE
namespace Qt3DRender::Render::PickingUtils {
using namespace Qt3DRender::RayCasting;
inline bool HierarchicalEntityPicker::collectHits(NodeManagers *manager, Entity *root)
{
    m_hits.clear();
    m_entities.clear();
    m_entityToPriorityTable.clear();

    QRayCastingService rayCasting;
    struct EntityData {
        Entity* entity;
        bool hasObjectPicker;
        int priority;
    };
    std::vector<EntityData> worklist;
    worklist.push_back({root, !root->componentHandle<ObjectPicker>().isNull(), 0});

    // Record all entities that satisfy layerFiltering. We can then check against
    // that to see if a picked Entity also satisfies the layer filtering

    // Note: PickBoundingVolumeJob filters against LayerFilter nodes (FG) whereas
    // the RayCastingJob filters only against a set of Layers and a filter Mode
    const bool hasLayerFilters = !m_layerFilterIds.empty();
    const bool hasLayers = !m_layerIds.empty();
    const bool hasLayerFiltering = hasLayerFilters || hasLayers;
    std::vector<Entity *> layerFilterEntities;
    FilterLayerEntityJob layerFilterJob;
    layerFilterJob.setManager(manager);

    if (hasLayerFilters) {
        // Note: we expect UpdateEntityLayersJob was called beforehand to handle layer recursivness
        // Filtering against LayerFilters (PickBoundingVolumeJob)
        if (!m_layerFilterIds.empty()) {
            layerFilterJob.setLayerFilters(m_layerFilterIds);
            layerFilterJob.run();
            layerFilterEntities = layerFilterJob.filteredEntities();
        }
    }

    while (!worklist.empty()) {
        EntityData current = worklist.back();
        worklist.pop_back();

        // first pick entry sub-scene-graph
        QCollisionQueryResult::Hit queryResult =
                rayCasting.query(m_ray, current.entity->worldBoundingVolumeWithChildren());
        if (queryResult.m_distance < 0.f)
            continue;

        // if we get a hit, we check again for this specific entity
        queryResult = rayCasting.query(m_ray, current.entity->worldBoundingVolume());

        // Check Entity is in selected Layers if we have LayerIds or LayerFilterIds
        // Note: it's not because a parent doesn't satisfy the layerFiltering that a child might not.
        // Therefore we need to keep traversing children in all cases

        // Are we filtering against layerIds (RayCastingJob)
        if (hasLayers) {
            // QLayerFilter::FilterMode and QAbstractRayCaster::FilterMode are the same
            layerFilterJob.filterEntityAgainstLayers(current.entity, m_layerIds, static_cast<QLayerFilter::FilterMode>(m_layerFilterMode));
            layerFilterEntities = layerFilterJob.filteredEntities();
        }

        const bool isInLayers = !hasLayerFiltering || Qt3DCore::contains(layerFilterEntities, current.entity);

        if (isInLayers && queryResult.m_distance >= 0.f && (current.hasObjectPicker || !m_objectPickersRequired)) {
            m_entities.push_back(current.entity);
            m_hits.push_back(queryResult);
            // Record entry for entity/priority
            m_entityToPriorityTable.insert(current.entity->peerId(), current.priority);
        }

        // and pick children
        const auto &childrenHandles = current.entity->childrenHandles();
        for (const HEntity &handle : childrenHandles) {
            Entity *child = manager->renderNodesManager()->data(handle);
            if (child) {
                ObjectPicker *childPicker = child->renderComponent<ObjectPicker>();
                worklist.push_back({child, current.hasObjectPicker || childPicker,
                                    (childPicker ? childPicker->priority() : current.priority)});
            }
        }
    }

    return !m_hits.empty();
}
}  // namespace Qt3DRender::Render::PickingUtils
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::HierarchicalE
//      ntityPicker(const RayCasting::QRay3D &ray, bool requireObjectPicker)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPickerC1ERKNS_10RayCasting6QRay3DEb(
    const Qt3DRender::RayCasting::QRay3D *ray,
    bool requireObjectPicker) {
  return new Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker(
      *ray,
      requireObjectPicker);
}

//  void Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::setLayer
//      FilterIds(const Qt3DCore::QNodeIdVector &layerFilterIds)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker17setLayerFilterIdsERK5QListIN8Qt3DCore7QNodeIdEE(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    const Qt3DCore::QNodeIdVector *layerFilterIds) {
  self->setLayerFilterIds(*layerFilterIds);
}

//  void Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::setLayer
//      Ids(const Qt3DCore::QNodeIdVector &layerIds,
//      QAbstractRayCaster::FilterMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker11setLayerIdsERK5QListIN8Qt3DCore7QNodeIdEENS_18QAbstractRayCaster10FilterModeE(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    const Qt3DCore::QNodeIdVector *layerIds,
    Qt3DRender::QAbstractRayCaster::FilterMode mode) {
  self->setLayerIds(*layerIds, mode);
}

//  HitList
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::hits()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HitList *ritual_ZNK10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker4hitsEv(
    const Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return new Qt3DRender::Render::PickingUtils::HitList(self->hits());
}

//  const std::vector<Entity *>
//      &Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::entities
//      () const
extern "C" Q_DECL_EXPORT
const std::vector<Qt3DRender::Render::Entity *> *ritual_ZNK10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker8entitiesEv(
    const Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return &(self->entities());
}

//  QHash<Qt3DCore::QNodeId, int> Qt3DRender::Render::PickingUtils::Hierarchi
//      calEntityPicker::entityToPriorityTable() const
extern "C" Q_DECL_EXPORT
QHash<Qt3DCore::QNodeId, int> *ritual_ZNK10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker21entityToPriorityTableEv(
    const Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return new QHash<Qt3DCore::QNodeId, int>(self->entityToPriorityTable());
}

//  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::~Hierarchical
//      EntityPicker()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPickerD1Ev(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  delete self;
}

//  a Qt3DRender::Render::PickingUtils::HitList a ritual of
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickingUtils_HierarchicalEntityPicker__Qt3DRender_Render_PickingUtils_HitList(
    Qt3DRender::Render::PickingUtils::HitList *self) {
  delete self;
}

//  a QHash<Qt3DCore::QNodeId, int> a ritual of
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickingUtils_HierarchicalEntityPicker__QHash_Qt3DCore_QNodeId_int(
    QHash<Qt3DCore::QNodeId, int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::HierarchicalE
//      ntityPicker(const
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPickerC1ERKS2_(
    const Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *other) {
  return new Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker(
      *other);
}

//  reads the data member RayCasting::QRay3D
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_ray
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker5m_ray(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return &self->m_ray;
}

//  writes the data member RayCasting::QRay3D
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_ray
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker5m_ray(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    const Qt3DRender::RayCasting::QRay3D *value) {
  self->m_ray = *value;
}

//  reads the data member bool Qt3DRender::Render::PickingUtils::Hierarchical
//      EntityPicker::m_objectPickersRequired
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker23m_objectPickersRequired(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return self->m_objectPickersRequired;
}

//  writes the data member bool Qt3DRender::Render::PickingUtils::Hierarchica
//      lEntityPicker::m_objectPickersRequired
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker23m_objectPickersRequired(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    bool value) {
  self->m_objectPickersRequired = value;
}

//  reads the data member Qt3DCore::QNodeIdVector Qt3DRender::Render::Picking
//      Utils::HierarchicalEntityPicker::m_layerFilterIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker16m_layerFilterIds(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return &self->m_layerFilterIds;
}

//  writes the data member Qt3DCore::QNodeIdVector Qt3DRender::Render::Pickin
//      gUtils::HierarchicalEntityPicker::m_layerFilterIds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker16m_layerFilterIds(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_layerFilterIds = *value;
}

//  reads the data member Qt3DCore::QNodeIdVector
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerId
//      s
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker10m_layerIds(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return &self->m_layerIds;
}

//  writes the data member Qt3DCore::QNodeIdVector
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerId
//      s
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker10m_layerIds(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_layerIds = *value;
}

//  reads the data member QAbstractRayCaster::FilterMode Qt3DRender::Render::
//      PickingUtils::HierarchicalEntityPicker::m_layerFilterMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::FilterMode ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker17m_layerFilterMode(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self) {
  return self->m_layerFilterMode;
}

//  writes the data member QAbstractRayCaster::FilterMode Qt3DRender::Render:
//      :PickingUtils::HierarchicalEntityPicker::m_layerFilterMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker17m_layerFilterMode(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    Qt3DRender::QAbstractRayCaster::FilterMode value) {
  self->m_layerFilterMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::collectH
//      its(NodeManagers *manager, Entity *root)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPicker11collectHitsEPNS0_12NodeManagersEPNS0_6EntityE(
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker *self,
    Qt3DRender::Render::NodeManagers *manager,
    Qt3DRender::Render::Entity *root) {
  return self->collectHits(manager, root);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PickingUtils_HierarchicalEntityPicker() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker>());
}
