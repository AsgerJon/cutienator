//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderray_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGRenderRay::HitResult::intersects() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSSGRenderRay9HitResult10intersectsEv(
    const QSSGRenderRay::HitResult *self) {
  return self->intersects();
}

//  QSSGRenderRay::HitResult::~HitResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGRenderRay9HitResultD1Ev(QSSGRenderRay::HitResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderRay::HitResult::HitResult()
extern "C" Q_DECL_EXPORT
QSSGRenderRay::HitResult *ritual_ZN13QSSGRenderRay9HitResultC1Ev() {
  return new QSSGRenderRay::HitResult();
}

//  QSSGRenderRay::HitResult::HitResult(const QSSGRenderRay::HitResult
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderRay::HitResult *ritual_ZN13QSSGRenderRay9HitResultC1ERKS0_(
    const QSSGRenderRay::HitResult *other) {
  return new QSSGRenderRay::HitResult(*other);
}

//  reads the data member float QSSGRenderRay::HitResult::min
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGRenderRay9HitResult3min(
    QSSGRenderRay::HitResult *self) {
  return self->min;
}

//  writes the data member float QSSGRenderRay::HitResult::min
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay9HitResult3min(
    QSSGRenderRay::HitResult *self,
    float value) {
  self->min = value;
}

//  reads the data member float QSSGRenderRay::HitResult::max
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGRenderRay9HitResult3max(
    QSSGRenderRay::HitResult *self) {
  return self->max;
}

//  writes the data member float QSSGRenderRay::HitResult::max
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay9HitResult3max(
    QSSGRenderRay::HitResult *self,
    float value) {
  self->max = value;
}

//  reads the data member const QSSGBounds3 *
//      QSSGRenderRay::HitResult::bounds
extern "C" Q_DECL_EXPORT
const QSSGBounds3 *ritual_get_13QSSGRenderRay9HitResult6bounds(
    QSSGRenderRay::HitResult *self) {
  return self->bounds;
}

//  writes the data member const QSSGBounds3 *
//      QSSGRenderRay::HitResult::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay9HitResult6bounds(
    QSSGRenderRay::HitResult *self,
    const QSSGBounds3 *value) {
  self->bounds = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderRay::HitResult, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderRay_HitResult() {
  return new QMetaType(QMetaType::fromType<QSSGRenderRay::HitResult>());
}
