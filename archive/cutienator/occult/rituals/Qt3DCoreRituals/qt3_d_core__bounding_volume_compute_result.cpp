//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/calcboundingvolumejob_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/calcboundingvolumejob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool Qt3DCore::BoundingVolumeComputeResult::valid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore27BoundingVolumeComputeResult5validEv(
    const Qt3DCore::BoundingVolumeComputeResult *self) {
  return self->valid();
}

//  Qt3DCore::BoundingVolumeComputeResult::~BoundingVolumeComputeResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore27BoundingVolumeComputeResultD1Ev(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  Qt3DCore::BoundingVolumeComputeResult::BoundingVolumeComputeResult()
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeComputeResult *ritual_ZN8Qt3DCore27BoundingVolumeComputeResultC1Ev() {
  return new Qt3DCore::BoundingVolumeComputeResult();
}

//  Qt3DCore::BoundingVolumeComputeResult::BoundingVolumeComputeResult(const
//      Qt3DCore::BoundingVolumeComputeResult &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeComputeResult *ritual_ZN8Qt3DCore27BoundingVolumeComputeResultC1ERKS0_(
    const Qt3DCore::BoundingVolumeComputeResult *other) {
  return new Qt3DCore::BoundingVolumeComputeResult(*other);
}

//  reads the data member QEntity *
//      Qt3DCore::BoundingVolumeComputeResult::entity
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_8Qt3DCore27BoundingVolumeComputeResult6entity(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return self->entity;
}

//  writes the data member QEntity *
//      Qt3DCore::BoundingVolumeComputeResult::entity
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult6entity(
    Qt3DCore::BoundingVolumeComputeResult *self,
    Qt3DCore::QEntity *value) {
  self->entity = value;
}

//  reads the data member QBoundingVolume *
//      Qt3DCore::BoundingVolumeComputeResult::provider
extern "C" Q_DECL_EXPORT
Qt3DCore::QBoundingVolume *ritual_get_8Qt3DCore27BoundingVolumeComputeResult8provider(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return self->provider;
}

//  writes the data member QBoundingVolume *
//      Qt3DCore::BoundingVolumeComputeResult::provider
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult8provider(
    Qt3DCore::BoundingVolumeComputeResult *self,
    Qt3DCore::QBoundingVolume *value) {
  self->provider = value;
}

//  reads the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeResult::positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_8Qt3DCore27BoundingVolumeComputeResult17positionAttribute(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return self->positionAttribute;
}

//  writes the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeResult::positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult17positionAttribute(
    Qt3DCore::BoundingVolumeComputeResult *self,
    Qt3DCore::QAttribute *value) {
  self->positionAttribute = value;
}

//  reads the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeResult::indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_8Qt3DCore27BoundingVolumeComputeResult14indexAttribute(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return self->indexAttribute;
}

//  writes the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeResult::indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult14indexAttribute(
    Qt3DCore::BoundingVolumeComputeResult *self,
    Qt3DCore::QAttribute *value) {
  self->indexAttribute = value;
}

//  reads the data member QVector3D
//      Qt3DCore::BoundingVolumeComputeResult::m_min
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore27BoundingVolumeComputeResult5m_min(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return &self->m_min;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeComputeResult::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult5m_min(
    Qt3DCore::BoundingVolumeComputeResult *self,
    const QVector3D *value) {
  self->m_min = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::BoundingVolumeComputeResult::m_max
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore27BoundingVolumeComputeResult5m_max(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return &self->m_max;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeComputeResult::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult5m_max(
    Qt3DCore::BoundingVolumeComputeResult *self,
    const QVector3D *value) {
  self->m_max = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::BoundingVolumeComputeResult::m_center
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore27BoundingVolumeComputeResult8m_center(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return &self->m_center;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeComputeResult::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult8m_center(
    Qt3DCore::BoundingVolumeComputeResult *self,
    const QVector3D *value) {
  self->m_center = *value;
}

//  reads the data member float
//      Qt3DCore::BoundingVolumeComputeResult::m_radius
extern "C" Q_DECL_EXPORT
float ritual_get_8Qt3DCore27BoundingVolumeComputeResult8m_radius(
    Qt3DCore::BoundingVolumeComputeResult *self) {
  return self->m_radius;
}

//  writes the data member float
//      Qt3DCore::BoundingVolumeComputeResult::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27BoundingVolumeComputeResult8m_radius(
    Qt3DCore::BoundingVolumeComputeResult *self,
    float value) {
  self->m_radius = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::BoundingVolumeComputeResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_BoundingVolumeComputeResult() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::BoundingVolumeComputeResult>());
}
