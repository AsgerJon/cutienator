//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderray_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderRay::RayData::~RayData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGRenderRay7RayDataD1Ev(QSSGRenderRay::RayData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>
#include <QtGui/qvectornd.h>

//  QSSGRenderRay::RayData::RayData(const QSSGRenderRay::RayData &other)
extern "C" Q_DECL_EXPORT
QSSGRenderRay::RayData *ritual_ZN13QSSGRenderRay7RayDataC1ERKS0_(
    const QSSGRenderRay::RayData *other) {
  return new QSSGRenderRay::RayData(*other);
}

//  reads the data member const QMatrix4x4 &
//      QSSGRenderRay::RayData::globalTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_13QSSGRenderRay7RayData15globalTransform(
    QSSGRenderRay::RayData *self) {
  return new QMatrix4x4(self->globalTransform);
}

//  reads the data member const QSSGRenderRay & QSSGRenderRay::RayData::ray
extern "C" Q_DECL_EXPORT
QSSGRenderRay *ritual_get_13QSSGRenderRay7RayData3ray(
    QSSGRenderRay::RayData *self) {
  return new QSSGRenderRay(self->ray);
}

//  reads the data member const QVector3D QSSGRenderRay::RayData::origin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay7RayData6origin(
    QSSGRenderRay::RayData *self) {
  return new QVector3D(self->origin);
}

//  reads the data member const QVector3D
//      QSSGRenderRay::RayData::directionInvers
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay7RayData15directionInvers(
    QSSGRenderRay::RayData *self) {
  return new QVector3D(self->directionInvers);
}

//  reads the data member const QVector3D QSSGRenderRay::RayData::direction
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay7RayData9direction(
    QSSGRenderRay::RayData *self) {
  return new QVector3D(self->direction);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderRay::RayData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderRay_RayData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderRay::RayData>());
}
