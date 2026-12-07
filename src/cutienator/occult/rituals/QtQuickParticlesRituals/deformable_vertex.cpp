//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickimageparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  DeformableVertex::~DeformableVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN16DeformableVertexD1Ev(DeformableVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickParticles/private/qquickparticlesystem_p.h>

//  DeformableVertex::DeformableVertex()
extern "C" Q_DECL_EXPORT
DeformableVertex *ritual_ZN16DeformableVertexC1Ev() {
  return new DeformableVertex();
}

//  DeformableVertex::DeformableVertex(const DeformableVertex &other)
extern "C" Q_DECL_EXPORT
DeformableVertex *ritual_ZN16DeformableVertexC1ERKS_(
    const DeformableVertex *other) {
  return new DeformableVertex(*other);
}

//  reads the data member float DeformableVertex::x
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex1x(DeformableVertex *self) {
  return self->x;
}

//  writes the data member float DeformableVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex1x(DeformableVertex *self, float value) {
  self->x = value;
}

//  reads the data member float DeformableVertex::y
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex1y(DeformableVertex *self) {
  return self->y;
}

//  writes the data member float DeformableVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex1y(DeformableVertex *self, float value) {
  self->y = value;
}

//  reads the data member float DeformableVertex::rotation
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex8rotation(DeformableVertex *self) {
  return self->rotation;
}

//  writes the data member float DeformableVertex::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex8rotation(
    DeformableVertex *self,
    float value) {
  self->rotation = value;
}

//  reads the data member float DeformableVertex::rotationVelocity
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex16rotationVelocity(
    DeformableVertex *self) {
  return self->rotationVelocity;
}

//  writes the data member float DeformableVertex::rotationVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex16rotationVelocity(
    DeformableVertex *self,
    float value) {
  self->rotationVelocity = value;
}

//  reads the data member float DeformableVertex::t
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex1t(DeformableVertex *self) {
  return self->t;
}

//  writes the data member float DeformableVertex::t
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex1t(DeformableVertex *self, float value) {
  self->t = value;
}

//  reads the data member float DeformableVertex::lifeSpan
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex8lifeSpan(DeformableVertex *self) {
  return self->lifeSpan;
}

//  writes the data member float DeformableVertex::lifeSpan
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex8lifeSpan(
    DeformableVertex *self,
    float value) {
  self->lifeSpan = value;
}

//  reads the data member float DeformableVertex::size
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex4size(DeformableVertex *self) {
  return self->size;
}

//  writes the data member float DeformableVertex::size
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex4size(
    DeformableVertex *self,
    float value) {
  self->size = value;
}

//  reads the data member float DeformableVertex::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex7endSize(DeformableVertex *self) {
  return self->endSize;
}

//  writes the data member float DeformableVertex::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex7endSize(
    DeformableVertex *self,
    float value) {
  self->endSize = value;
}

//  reads the data member float DeformableVertex::vx
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2vx(DeformableVertex *self) {
  return self->vx;
}

//  writes the data member float DeformableVertex::vx
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2vx(DeformableVertex *self, float value) {
  self->vx = value;
}

//  reads the data member float DeformableVertex::vy
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2vy(DeformableVertex *self) {
  return self->vy;
}

//  writes the data member float DeformableVertex::vy
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2vy(DeformableVertex *self, float value) {
  self->vy = value;
}

//  reads the data member float DeformableVertex::ax
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2ax(DeformableVertex *self) {
  return self->ax;
}

//  writes the data member float DeformableVertex::ax
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2ax(DeformableVertex *self, float value) {
  self->ax = value;
}

//  reads the data member float DeformableVertex::ay
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2ay(DeformableVertex *self) {
  return self->ay;
}

//  writes the data member float DeformableVertex::ay
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2ay(DeformableVertex *self, float value) {
  self->ay = value;
}

//  reads the data member Color4ub DeformableVertex::color
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_16DeformableVertex5color(DeformableVertex *self) {
  return &self->color;
}

//  writes the data member Color4ub DeformableVertex::color
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex5color(
    DeformableVertex *self,
    const Color4ub *value) {
  self->color = *value;
}

//  reads the data member float DeformableVertex::xx
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2xx(DeformableVertex *self) {
  return self->xx;
}

//  writes the data member float DeformableVertex::xx
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2xx(DeformableVertex *self, float value) {
  self->xx = value;
}

//  reads the data member float DeformableVertex::xy
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2xy(DeformableVertex *self) {
  return self->xy;
}

//  writes the data member float DeformableVertex::xy
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2xy(DeformableVertex *self, float value) {
  self->xy = value;
}

//  reads the data member float DeformableVertex::yx
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2yx(DeformableVertex *self) {
  return self->yx;
}

//  writes the data member float DeformableVertex::yx
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2yx(DeformableVertex *self, float value) {
  self->yx = value;
}

//  reads the data member float DeformableVertex::yy
extern "C" Q_DECL_EXPORT
float ritual_get_16DeformableVertex2yy(DeformableVertex *self) {
  return self->yy;
}

//  writes the data member float DeformableVertex::yy
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2yy(DeformableVertex *self, float value) {
  self->yy = value;
}

//  reads the data member uchar DeformableVertex::tx
extern "C" Q_DECL_EXPORT
uchar ritual_get_16DeformableVertex2tx(DeformableVertex *self) {
  return self->tx;
}

//  writes the data member uchar DeformableVertex::tx
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2tx(DeformableVertex *self, uchar value) {
  self->tx = value;
}

//  reads the data member uchar DeformableVertex::ty
extern "C" Q_DECL_EXPORT
uchar ritual_get_16DeformableVertex2ty(DeformableVertex *self) {
  return self->ty;
}

//  writes the data member uchar DeformableVertex::ty
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex2ty(DeformableVertex *self, uchar value) {
  self->ty = value;
}

//  reads the data member uchar DeformableVertex::autoRotate
extern "C" Q_DECL_EXPORT
uchar ritual_get_16DeformableVertex10autoRotate(DeformableVertex *self) {
  return self->autoRotate;
}

//  writes the data member uchar DeformableVertex::autoRotate
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex10autoRotate(
    DeformableVertex *self,
    uchar value) {
  self->autoRotate = value;
}

//  reads the data member uchar DeformableVertex::_padding
extern "C" Q_DECL_EXPORT
uchar ritual_get_16DeformableVertex8_padding(DeformableVertex *self) {
  return self->_padding;
}

//  writes the data member uchar DeformableVertex::_padding
extern "C" Q_DECL_EXPORT
void ritual_set_16DeformableVertex8_padding(
    DeformableVertex *self,
    uchar value) {
  self->_padding = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DeformableVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DeformableVertex() {
  return new QMetaType(QMetaType::fromType<DeformableVertex>());
}
