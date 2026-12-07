//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/calcboundingvolumejob_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/calcboundingvolumejob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  BoundingVolumeComputeData
//      Qt3DCore::BoundingVolumeComputeData::fromView(QGeometryView *view)
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeComputeData *ritual_ZN8Qt3DCore25BoundingVolumeComputeData8fromViewEPNS_13QGeometryViewE(
    Qt3DCore::QGeometryView *view) {
  return new Qt3DCore::BoundingVolumeComputeData(
      Qt3DCore::BoundingVolumeComputeData::fromView(
          view));
}

//  bool Qt3DCore::BoundingVolumeComputeData::valid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore25BoundingVolumeComputeData5validEv(
    const Qt3DCore::BoundingVolumeComputeData *self) {
  return self->valid();
}

//  BoundingVolumeComputeResult
//      Qt3DCore::BoundingVolumeComputeData::compute() const
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeComputeResult *ritual_ZNK8Qt3DCore25BoundingVolumeComputeData7computeEv(
    const Qt3DCore::BoundingVolumeComputeData *self) {
  return new Qt3DCore::BoundingVolumeComputeResult(self->compute());
}

//  Qt3DCore::BoundingVolumeComputeData::~BoundingVolumeComputeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore25BoundingVolumeComputeDataD1Ev(
    Qt3DCore::BoundingVolumeComputeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::BoundingVolumeComputeData::BoundingVolumeComputeData()
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeComputeData *ritual_ZN8Qt3DCore25BoundingVolumeComputeDataC1Ev() {
  return new Qt3DCore::BoundingVolumeComputeData();
}

//  Qt3DCore::BoundingVolumeComputeData::BoundingVolumeComputeData(const
//      Qt3DCore::BoundingVolumeComputeData &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeComputeData *ritual_ZN8Qt3DCore25BoundingVolumeComputeDataC1ERKS0_(
    const Qt3DCore::BoundingVolumeComputeData *other) {
  return new Qt3DCore::BoundingVolumeComputeData(*other);
}

//  reads the data member QEntity *
//      Qt3DCore::BoundingVolumeComputeData::entity
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_8Qt3DCore25BoundingVolumeComputeData6entity(
    Qt3DCore::BoundingVolumeComputeData *self) {
  return self->entity;
}

//  writes the data member QEntity *
//      Qt3DCore::BoundingVolumeComputeData::entity
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore25BoundingVolumeComputeData6entity(
    Qt3DCore::BoundingVolumeComputeData *self,
    Qt3DCore::QEntity *value) {
  self->entity = value;
}

//  reads the data member QBoundingVolume *
//      Qt3DCore::BoundingVolumeComputeData::provider
extern "C" Q_DECL_EXPORT
Qt3DCore::QBoundingVolume *ritual_get_8Qt3DCore25BoundingVolumeComputeData8provider(
    Qt3DCore::BoundingVolumeComputeData *self) {
  return self->provider;
}

//  writes the data member QBoundingVolume *
//      Qt3DCore::BoundingVolumeComputeData::provider
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore25BoundingVolumeComputeData8provider(
    Qt3DCore::BoundingVolumeComputeData *self,
    Qt3DCore::QBoundingVolume *value) {
  self->provider = value;
}

//  reads the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeData::positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_8Qt3DCore25BoundingVolumeComputeData17positionAttribute(
    Qt3DCore::BoundingVolumeComputeData *self) {
  return self->positionAttribute;
}

//  writes the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeData::positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore25BoundingVolumeComputeData17positionAttribute(
    Qt3DCore::BoundingVolumeComputeData *self,
    Qt3DCore::QAttribute *value) {
  self->positionAttribute = value;
}

//  reads the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeData::indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_8Qt3DCore25BoundingVolumeComputeData14indexAttribute(
    Qt3DCore::BoundingVolumeComputeData *self) {
  return self->indexAttribute;
}

//  writes the data member QAttribute *
//      Qt3DCore::BoundingVolumeComputeData::indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore25BoundingVolumeComputeData14indexAttribute(
    Qt3DCore::BoundingVolumeComputeData *self,
    Qt3DCore::QAttribute *value) {
  self->indexAttribute = value;
}

//  reads the data member int
//      Qt3DCore::BoundingVolumeComputeData::vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore25BoundingVolumeComputeData11vertexCount(
    Qt3DCore::BoundingVolumeComputeData *self) {
  return self->vertexCount;
}

//  writes the data member int
//      Qt3DCore::BoundingVolumeComputeData::vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore25BoundingVolumeComputeData11vertexCount(
    Qt3DCore::BoundingVolumeComputeData *self,
    int value) {
  self->vertexCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::BoundingVolumeComputeData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_BoundingVolumeComputeData() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::BoundingVolumeComputeData>());
}
