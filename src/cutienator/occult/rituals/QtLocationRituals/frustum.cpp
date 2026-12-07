//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeocameratiles_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocameratiles_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Frustum::~Frustum()
extern "C" Q_DECL_EXPORT
void ritual_ZN7FrustumD1Ev(Frustum *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/QtPositioning>
#include <QtPositioning/private/qdoublevector3d_p.h>

//  Frustum::Frustum()
extern "C" Q_DECL_EXPORT
Frustum *ritual_ZN7FrustumC1Ev() {
  return new Frustum();
}

//  Frustum::Frustum(const Frustum &other)
extern "C" Q_DECL_EXPORT
Frustum *ritual_ZN7FrustumC1ERKS_(const Frustum *other) {
  return new Frustum(*other);
}

//  reads the data member QDoubleVector3D Frustum::apex
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum4apex(Frustum *self) {
  return &self->apex;
}

//  writes the data member QDoubleVector3D Frustum::apex
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum4apex(Frustum *self, const QDoubleVector3D *value) {
  self->apex = *value;
}

//  reads the data member QDoubleVector3D Frustum::topLeftNear
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum11topLeftNear(Frustum *self) {
  return &self->topLeftNear;
}

//  writes the data member QDoubleVector3D Frustum::topLeftNear
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum11topLeftNear(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->topLeftNear = *value;
}

//  reads the data member QDoubleVector3D Frustum::topLeftFar
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum10topLeftFar(Frustum *self) {
  return &self->topLeftFar;
}

//  writes the data member QDoubleVector3D Frustum::topLeftFar
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum10topLeftFar(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->topLeftFar = *value;
}

//  reads the data member QDoubleVector3D Frustum::topRightNear
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum12topRightNear(Frustum *self) {
  return &self->topRightNear;
}

//  writes the data member QDoubleVector3D Frustum::topRightNear
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum12topRightNear(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->topRightNear = *value;
}

//  reads the data member QDoubleVector3D Frustum::topRightFar
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum11topRightFar(Frustum *self) {
  return &self->topRightFar;
}

//  writes the data member QDoubleVector3D Frustum::topRightFar
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum11topRightFar(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->topRightFar = *value;
}

//  reads the data member QDoubleVector3D Frustum::bottomLeftNear
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum14bottomLeftNear(Frustum *self) {
  return &self->bottomLeftNear;
}

//  writes the data member QDoubleVector3D Frustum::bottomLeftNear
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum14bottomLeftNear(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->bottomLeftNear = *value;
}

//  reads the data member QDoubleVector3D Frustum::bottomLeftFar
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum13bottomLeftFar(Frustum *self) {
  return &self->bottomLeftFar;
}

//  writes the data member QDoubleVector3D Frustum::bottomLeftFar
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum13bottomLeftFar(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->bottomLeftFar = *value;
}

//  reads the data member QDoubleVector3D Frustum::bottomRightNear
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum15bottomRightNear(Frustum *self) {
  return &self->bottomRightNear;
}

//  writes the data member QDoubleVector3D Frustum::bottomRightNear
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum15bottomRightNear(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->bottomRightNear = *value;
}

//  reads the data member QDoubleVector3D Frustum::bottomRightFar
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_7Frustum14bottomRightFar(Frustum *self) {
  return &self->bottomRightFar;
}

//  writes the data member QDoubleVector3D Frustum::bottomRightFar
extern "C" Q_DECL_EXPORT
void ritual_set_7Frustum14bottomRightFar(
    Frustum *self,
    const QDoubleVector3D *value) {
  self->bottomRightFar = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Frustum, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Frustum() {
  return new QMetaType(QMetaType::fromType<Frustum>());
}
