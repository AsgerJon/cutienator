//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCameraData::~QSSGRenderCameraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRenderCameraDataD1Ev(QSSGRenderCameraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>
#include <QtGui/qvectornd.h>

//  QSSGRenderCameraData::QSSGRenderCameraData()
extern "C" Q_DECL_EXPORT
QSSGRenderCameraData *ritual_ZN20QSSGRenderCameraDataC1Ev() {
  return new QSSGRenderCameraData();
}

//  QSSGRenderCameraData::QSSGRenderCameraData(const QSSGRenderCameraData
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraData *ritual_ZN20QSSGRenderCameraDataC1ERKS_(
    const QSSGRenderCameraData *other) {
  return new QSSGRenderCameraData(*other);
}

//  reads the data member QMatrix4x4 QSSGRenderCameraData::viewProjection
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_20QSSGRenderCameraData14viewProjection(
    QSSGRenderCameraData *self) {
  return &self->viewProjection;
}

//  writes the data member QMatrix4x4 QSSGRenderCameraData::viewProjection
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderCameraData14viewProjection(
    QSSGRenderCameraData *self,
    const QMatrix4x4 *value) {
  self->viewProjection = *value;
}

//  reads the data member QVector3D QSSGRenderCameraData::direction
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderCameraData9direction(
    QSSGRenderCameraData *self) {
  return &self->direction;
}

//  writes the data member QVector3D QSSGRenderCameraData::direction
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderCameraData9direction(
    QSSGRenderCameraData *self,
    const QVector3D *value) {
  self->direction = *value;
}

//  reads the data member QVector3D QSSGRenderCameraData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderCameraData8position(
    QSSGRenderCameraData *self) {
  return &self->position;
}

//  writes the data member QVector3D QSSGRenderCameraData::position
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderCameraData8position(
    QSSGRenderCameraData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrenderclippingfrustum_p.h>

//  reads the data member std::optional<QSSGClippingFrustum>
//      QSSGRenderCameraData::clippingFrustum
extern "C" Q_DECL_EXPORT
QSSGClippingFrustum *ritual_get_20QSSGRenderCameraData15clippingFrustum(
    QSSGRenderCameraData *self) {
  return [](std::optional<QSSGClippingFrustum> given) -> QSSGClippingFrustum * {
    return given ? new QSSGClippingFrustum(std::move(*given)) : nullptr;
  }(self->clippingFrustum);
}

//  writes the data member std::optional<QSSGClippingFrustum>
//      QSSGRenderCameraData::clippingFrustum
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderCameraData15clippingFrustum(
    QSSGRenderCameraData *self,
    const QSSGClippingFrustum *value) {
  self->clippingFrustum = value ? std::optional<QSSGClippingFrustum>(*value) : std::optional<QSSGClippingFrustum>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCameraData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCameraData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCameraData>());
}
