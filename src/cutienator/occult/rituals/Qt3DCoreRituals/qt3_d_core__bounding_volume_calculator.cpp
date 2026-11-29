//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qgeometryview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qgeometryview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator()
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeCalculator *ritual_ZN8Qt3DCore24BoundingVolumeCalculatorC1Ev() {
  return new Qt3DCore::BoundingVolumeCalculator();
}

//  const QVector3D Qt3DCore::BoundingVolumeCalculator::min() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore24BoundingVolumeCalculator3minEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return new QVector3D(self->min());
}

//  const QVector3D Qt3DCore::BoundingVolumeCalculator::max() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore24BoundingVolumeCalculator3maxEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return new QVector3D(self->max());
}

//  const QVector3D Qt3DCore::BoundingVolumeCalculator::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore24BoundingVolumeCalculator6centerEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return new QVector3D(self->center());
}

//  float Qt3DCore::BoundingVolumeCalculator::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK8Qt3DCore24BoundingVolumeCalculator6radiusEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return self->radius();
}

//  bool Qt3DCore::BoundingVolumeCalculator::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore24BoundingVolumeCalculator7isValidEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return self->isValid();
}

//  Qt3DCore::BoundingVolumeCalculator::~BoundingVolumeCalculator()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore24BoundingVolumeCalculatorD1Ev(
    Qt3DCore::BoundingVolumeCalculator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator(const
//      Qt3DCore::BoundingVolumeCalculator &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeCalculator *ritual_ZN8Qt3DCore24BoundingVolumeCalculatorC1ERKS0_(
    const Qt3DCore::BoundingVolumeCalculator *other) {
  return new Qt3DCore::BoundingVolumeCalculator(*other);
}

//  reads the data member QVector3D Qt3DCore::BoundingVolumeCalculator::m_min
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore24BoundingVolumeCalculator5m_min(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return &self->m_min;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator5m_min(
    Qt3DCore::BoundingVolumeCalculator *self,
    const QVector3D *value) {
  self->m_min = *value;
}

//  reads the data member QVector3D Qt3DCore::BoundingVolumeCalculator::m_max
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore24BoundingVolumeCalculator5m_max(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return &self->m_max;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator5m_max(
    Qt3DCore::BoundingVolumeCalculator *self,
    const QVector3D *value) {
  self->m_max = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_center
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore24BoundingVolumeCalculator8m_center(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return &self->m_center;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator8m_center(
    Qt3DCore::BoundingVolumeCalculator *self,
    const QVector3D *value) {
  self->m_center = *value;
}

//  reads the data member float Qt3DCore::BoundingVolumeCalculator::m_radius
extern "C" Q_DECL_EXPORT
float ritual_get_8Qt3DCore24BoundingVolumeCalculator8m_radius(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return self->m_radius;
}

//  writes the data member float Qt3DCore::BoundingVolumeCalculator::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator8m_radius(
    Qt3DCore::BoundingVolumeCalculator *self,
    float value) {
  self->m_radius = value;
}
