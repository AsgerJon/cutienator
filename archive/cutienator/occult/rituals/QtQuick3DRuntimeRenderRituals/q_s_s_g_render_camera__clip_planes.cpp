//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCamera::ClipPlanes::ClipPlanes()
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::ClipPlanes *ritual_ZN16QSSGRenderCamera10ClipPlanesC1Ev() {
  return new QSSGRenderCamera::ClipPlanes();
}

//  QSSGRenderCamera::ClipPlanes::ClipPlanes(float n, float f)
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::ClipPlanes *ritual_ZN16QSSGRenderCamera10ClipPlanesC1Eff(
    float n,
    float f) {
  return new QSSGRenderCamera::ClipPlanes(n, f);
}

//  float QSSGRenderCamera::ClipPlanes::clipNear() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSSGRenderCamera10ClipPlanes8clipNearEv(
    const QSSGRenderCamera::ClipPlanes *self) {
  return self->clipNear();
}

//  float QSSGRenderCamera::ClipPlanes::clipFar() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSSGRenderCamera10ClipPlanes7clipFarEv(
    const QSSGRenderCamera::ClipPlanes *self) {
  return self->clipFar();
}

//  void QSSGRenderCamera::ClipPlanes::setClipNear(float n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera10ClipPlanes11setClipNearEf(
    QSSGRenderCamera::ClipPlanes *self,
    float n) {
  self->setClipNear(n);
}

//  void QSSGRenderCamera::ClipPlanes::setClipFar(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera10ClipPlanes10setClipFarEf(
    QSSGRenderCamera::ClipPlanes *self,
    float f) {
  self->setClipFar(f);
}

//  QSSGRenderCamera::ClipPlanes::~ClipPlanes()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera10ClipPlanesD1Ev(
    QSSGRenderCamera::ClipPlanes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderCamera::ClipPlanes::ClipPlanes(const
//      QSSGRenderCamera::ClipPlanes &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::ClipPlanes *ritual_ZN16QSSGRenderCamera10ClipPlanesC1ERKS0_(
    const QSSGRenderCamera::ClipPlanes *other) {
  return new QSSGRenderCamera::ClipPlanes(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCamera::ClipPlanes, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCamera_ClipPlanes() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCamera::ClipPlanes>());
}
