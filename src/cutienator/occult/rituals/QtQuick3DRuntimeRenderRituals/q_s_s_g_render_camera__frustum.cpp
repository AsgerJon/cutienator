//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCamera::Frustum::~Frustum()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera7FrustumD1Ev(
    QSSGRenderCamera::Frustum *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderCamera::Frustum::Frustum()
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::Frustum *ritual_ZN16QSSGRenderCamera7FrustumC1Ev() {
  return new QSSGRenderCamera::Frustum();
}

//  QSSGRenderCamera::Frustum::Frustum(const QSSGRenderCamera::Frustum
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::Frustum *ritual_ZN16QSSGRenderCamera7FrustumC1ERKS0_(
    const QSSGRenderCamera::Frustum *other) {
  return new QSSGRenderCamera::Frustum(*other);
}

//  reads the data member float QSSGRenderCamera::Frustum::top
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGRenderCamera7Frustum3top(
    QSSGRenderCamera::Frustum *self) {
  return self->top;
}

//  writes the data member float QSSGRenderCamera::Frustum::top
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderCamera7Frustum3top(
    QSSGRenderCamera::Frustum *self,
    float value) {
  self->top = value;
}

//  reads the data member float QSSGRenderCamera::Frustum::bottom
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGRenderCamera7Frustum6bottom(
    QSSGRenderCamera::Frustum *self) {
  return self->bottom;
}

//  writes the data member float QSSGRenderCamera::Frustum::bottom
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderCamera7Frustum6bottom(
    QSSGRenderCamera::Frustum *self,
    float value) {
  self->bottom = value;
}

//  reads the data member float QSSGRenderCamera::Frustum::left
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGRenderCamera7Frustum4left(
    QSSGRenderCamera::Frustum *self) {
  return self->left;
}

//  writes the data member float QSSGRenderCamera::Frustum::left
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderCamera7Frustum4left(
    QSSGRenderCamera::Frustum *self,
    float value) {
  self->left = value;
}

//  reads the data member float QSSGRenderCamera::Frustum::right
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGRenderCamera7Frustum5right(
    QSSGRenderCamera::Frustum *self) {
  return self->right;
}

//  writes the data member float QSSGRenderCamera::Frustum::right
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderCamera7Frustum5right(
    QSSGRenderCamera::Frustum *self,
    float value) {
  self->right = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCamera::Frustum, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCamera_Frustum() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCamera::Frustum>());
}
