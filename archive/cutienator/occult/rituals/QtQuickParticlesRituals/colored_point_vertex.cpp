//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickimageparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ColoredPointVertex::~ColoredPointVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN18ColoredPointVertexD1Ev(ColoredPointVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickParticles/private/qquickparticlesystem_p.h>

//  ColoredPointVertex::ColoredPointVertex()
extern "C" Q_DECL_EXPORT
ColoredPointVertex *ritual_ZN18ColoredPointVertexC1Ev() {
  return new ColoredPointVertex();
}

//  ColoredPointVertex::ColoredPointVertex(const ColoredPointVertex &other)
extern "C" Q_DECL_EXPORT
ColoredPointVertex *ritual_ZN18ColoredPointVertexC1ERKS_(
    const ColoredPointVertex *other) {
  return new ColoredPointVertex(*other);
}

//  reads the data member float ColoredPointVertex::x
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex1x(ColoredPointVertex *self) {
  return self->x;
}

//  writes the data member float ColoredPointVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex1x(
    ColoredPointVertex *self,
    float value) {
  self->x = value;
}

//  reads the data member float ColoredPointVertex::y
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex1y(ColoredPointVertex *self) {
  return self->y;
}

//  writes the data member float ColoredPointVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex1y(
    ColoredPointVertex *self,
    float value) {
  self->y = value;
}

//  reads the data member float ColoredPointVertex::t
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex1t(ColoredPointVertex *self) {
  return self->t;
}

//  writes the data member float ColoredPointVertex::t
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex1t(
    ColoredPointVertex *self,
    float value) {
  self->t = value;
}

//  reads the data member float ColoredPointVertex::lifeSpan
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex8lifeSpan(ColoredPointVertex *self) {
  return self->lifeSpan;
}

//  writes the data member float ColoredPointVertex::lifeSpan
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex8lifeSpan(
    ColoredPointVertex *self,
    float value) {
  self->lifeSpan = value;
}

//  reads the data member float ColoredPointVertex::size
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex4size(ColoredPointVertex *self) {
  return self->size;
}

//  writes the data member float ColoredPointVertex::size
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex4size(
    ColoredPointVertex *self,
    float value) {
  self->size = value;
}

//  reads the data member float ColoredPointVertex::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex7endSize(ColoredPointVertex *self) {
  return self->endSize;
}

//  writes the data member float ColoredPointVertex::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex7endSize(
    ColoredPointVertex *self,
    float value) {
  self->endSize = value;
}

//  reads the data member float ColoredPointVertex::vx
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex2vx(ColoredPointVertex *self) {
  return self->vx;
}

//  writes the data member float ColoredPointVertex::vx
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex2vx(
    ColoredPointVertex *self,
    float value) {
  self->vx = value;
}

//  reads the data member float ColoredPointVertex::vy
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex2vy(ColoredPointVertex *self) {
  return self->vy;
}

//  writes the data member float ColoredPointVertex::vy
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex2vy(
    ColoredPointVertex *self,
    float value) {
  self->vy = value;
}

//  reads the data member float ColoredPointVertex::ax
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex2ax(ColoredPointVertex *self) {
  return self->ax;
}

//  writes the data member float ColoredPointVertex::ax
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex2ax(
    ColoredPointVertex *self,
    float value) {
  self->ax = value;
}

//  reads the data member float ColoredPointVertex::ay
extern "C" Q_DECL_EXPORT
float ritual_get_18ColoredPointVertex2ay(ColoredPointVertex *self) {
  return self->ay;
}

//  writes the data member float ColoredPointVertex::ay
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex2ay(
    ColoredPointVertex *self,
    float value) {
  self->ay = value;
}

//  reads the data member Color4ub ColoredPointVertex::color
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_18ColoredPointVertex5color(ColoredPointVertex *self) {
  return &self->color;
}

//  writes the data member Color4ub ColoredPointVertex::color
extern "C" Q_DECL_EXPORT
void ritual_set_18ColoredPointVertex5color(
    ColoredPointVertex *self,
    const Color4ub *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ColoredPointVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ColoredPointVertex() {
  return new QMetaType(QMetaType::fromType<ColoredPointVertex>());
}
