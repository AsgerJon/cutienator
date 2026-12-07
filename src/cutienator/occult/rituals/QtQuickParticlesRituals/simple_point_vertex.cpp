//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickimageparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  SimplePointVertex::~SimplePointVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN17SimplePointVertexD1Ev(SimplePointVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  SimplePointVertex::SimplePointVertex()
extern "C" Q_DECL_EXPORT
SimplePointVertex *ritual_ZN17SimplePointVertexC1Ev() {
  return new SimplePointVertex();
}

//  SimplePointVertex::SimplePointVertex(const SimplePointVertex &other)
extern "C" Q_DECL_EXPORT
SimplePointVertex *ritual_ZN17SimplePointVertexC1ERKS_(
    const SimplePointVertex *other) {
  return new SimplePointVertex(*other);
}

//  reads the data member float SimplePointVertex::x
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex1x(SimplePointVertex *self) {
  return self->x;
}

//  writes the data member float SimplePointVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex1x(SimplePointVertex *self, float value) {
  self->x = value;
}

//  reads the data member float SimplePointVertex::y
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex1y(SimplePointVertex *self) {
  return self->y;
}

//  writes the data member float SimplePointVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex1y(SimplePointVertex *self, float value) {
  self->y = value;
}

//  reads the data member float SimplePointVertex::t
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex1t(SimplePointVertex *self) {
  return self->t;
}

//  writes the data member float SimplePointVertex::t
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex1t(SimplePointVertex *self, float value) {
  self->t = value;
}

//  reads the data member float SimplePointVertex::lifeSpan
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex8lifeSpan(SimplePointVertex *self) {
  return self->lifeSpan;
}

//  writes the data member float SimplePointVertex::lifeSpan
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex8lifeSpan(
    SimplePointVertex *self,
    float value) {
  self->lifeSpan = value;
}

//  reads the data member float SimplePointVertex::size
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex4size(SimplePointVertex *self) {
  return self->size;
}

//  writes the data member float SimplePointVertex::size
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex4size(
    SimplePointVertex *self,
    float value) {
  self->size = value;
}

//  reads the data member float SimplePointVertex::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex7endSize(SimplePointVertex *self) {
  return self->endSize;
}

//  writes the data member float SimplePointVertex::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex7endSize(
    SimplePointVertex *self,
    float value) {
  self->endSize = value;
}

//  reads the data member float SimplePointVertex::vx
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex2vx(SimplePointVertex *self) {
  return self->vx;
}

//  writes the data member float SimplePointVertex::vx
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex2vx(
    SimplePointVertex *self,
    float value) {
  self->vx = value;
}

//  reads the data member float SimplePointVertex::vy
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex2vy(SimplePointVertex *self) {
  return self->vy;
}

//  writes the data member float SimplePointVertex::vy
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex2vy(
    SimplePointVertex *self,
    float value) {
  self->vy = value;
}

//  reads the data member float SimplePointVertex::ax
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex2ax(SimplePointVertex *self) {
  return self->ax;
}

//  writes the data member float SimplePointVertex::ax
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex2ax(
    SimplePointVertex *self,
    float value) {
  self->ax = value;
}

//  reads the data member float SimplePointVertex::ay
extern "C" Q_DECL_EXPORT
float ritual_get_17SimplePointVertex2ay(SimplePointVertex *self) {
  return self->ay;
}

//  writes the data member float SimplePointVertex::ay
extern "C" Q_DECL_EXPORT
void ritual_set_17SimplePointVertex2ay(
    SimplePointVertex *self,
    float value) {
  self->ay = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of SimplePointVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SimplePointVertex() {
  return new QMetaType(QMetaType::fromType<SimplePointVertex>());
}
