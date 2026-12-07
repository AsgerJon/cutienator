//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/techniquefilternode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/techniquefilternode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>

//  Qt3DRender::Render::TechniqueFilter::TechniqueFilter()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TechniqueFilter *ritual_ZN10Qt3DRender6Render15TechniqueFilterC1Ev() {
  return new Qt3DRender::Render::TechniqueFilter();
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::TechniqueFilter::parameters() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render15TechniqueFilter10parametersEv(
    const Qt3DRender::Render::TechniqueFilter *self) {
  return new QList<Qt3DCore::QNodeId>(self->parameters());
}

//  QList<Qt3DCore::QNodeId> Qt3DRender::Render::TechniqueFilter::filters()
//      const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render15TechniqueFilter7filtersEv(
    const Qt3DRender::Render::TechniqueFilter *self) {
  return new QList<Qt3DCore::QNodeId>(self->filters());
}

//  void Qt3DRender::Render::TechniqueFilter::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15TechniqueFilter16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::TechniqueFilter *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::TechniqueFilter::appendFilter(Qt3DCore::QNodeId
//      criterionId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15TechniqueFilter12appendFilterEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::TechniqueFilter *self,
    const Qt3DCore::QNodeId *criterionId) {
  self->appendFilter(*criterionId);
}

//  void Qt3DRender::Render::TechniqueFilter::removeFilter(Qt3DCore::QNodeId
//      criterionId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15TechniqueFilter12removeFilterEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::TechniqueFilter *self,
    const Qt3DCore::QNodeId *criterionId) {
  self->removeFilter(*criterionId);
}

//  void Qt3DRender::Render::TechniqueFilter::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render15TechniqueFilter16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::TechniqueFilter *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::TechniqueFilter::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  a QList<Qt3DCore::QNodeId> a ritual of
//      Qt3DRender::Render::TechniqueFilter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_TechniqueFilter__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/parameterpack_p.h>

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::TechniqueFilter::m_filters
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render15TechniqueFilter9m_filters(
    Qt3DRender::Render::TechniqueFilter *self) {
  return &self->m_filters;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::TechniqueFilter::m_filters
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15TechniqueFilter9m_filters(
    Qt3DRender::Render::TechniqueFilter *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_filters = *value;
}

//  reads the data member ParameterPack
//      Qt3DRender::Render::TechniqueFilter::m_parameterPack
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ParameterPack *ritual_get_10Qt3DRender6Render15TechniqueFilter15m_parameterPack(
    Qt3DRender::Render::TechniqueFilter *self) {
  return &self->m_parameterPack;
}

//  writes the data member ParameterPack
//      Qt3DRender::Render::TechniqueFilter::m_parameterPack
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15TechniqueFilter15m_parameterPack(
    Qt3DRender::Render::TechniqueFilter *self,
    const Qt3DRender::Render::ParameterPack *value) {
  self->m_parameterPack = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::TechniqueFilter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_TechniqueFilter() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::TechniqueFilter>());
}
