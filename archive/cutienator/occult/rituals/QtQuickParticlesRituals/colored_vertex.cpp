//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickimageparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ColoredVertex::~ColoredVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN13ColoredVertexD1Ev(ColoredVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickParticles/private/qquickparticlesystem_p.h>

//  ColoredVertex::ColoredVertex()
extern "C" Q_DECL_EXPORT
ColoredVertex *ritual_ZN13ColoredVertexC1Ev() {
  return new ColoredVertex();
}

//  ColoredVertex::ColoredVertex(const ColoredVertex &other)
extern "C" Q_DECL_EXPORT
ColoredVertex *ritual_ZN13ColoredVertexC1ERKS_(const ColoredVertex *other) {
  return new ColoredVertex(*other);
}

//  reads the data member float ColoredVertex::x
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex1x(ColoredVertex *self) {
  return self->x;
}

//  writes the data member float ColoredVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex1x(ColoredVertex *self, float value) {
  self->x = value;
}

//  reads the data member float ColoredVertex::y
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex1y(ColoredVertex *self) {
  return self->y;
}

//  writes the data member float ColoredVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex1y(ColoredVertex *self, float value) {
  self->y = value;
}

//  reads the data member float ColoredVertex::t
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex1t(ColoredVertex *self) {
  return self->t;
}

//  writes the data member float ColoredVertex::t
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex1t(ColoredVertex *self, float value) {
  self->t = value;
}

//  reads the data member float ColoredVertex::lifeSpan
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex8lifeSpan(ColoredVertex *self) {
  return self->lifeSpan;
}

//  writes the data member float ColoredVertex::lifeSpan
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex8lifeSpan(ColoredVertex *self, float value) {
  self->lifeSpan = value;
}

//  reads the data member float ColoredVertex::size
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex4size(ColoredVertex *self) {
  return self->size;
}

//  writes the data member float ColoredVertex::size
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex4size(ColoredVertex *self, float value) {
  self->size = value;
}

//  reads the data member float ColoredVertex::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex7endSize(ColoredVertex *self) {
  return self->endSize;
}

//  writes the data member float ColoredVertex::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex7endSize(ColoredVertex *self, float value) {
  self->endSize = value;
}

//  reads the data member float ColoredVertex::vx
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex2vx(ColoredVertex *self) {
  return self->vx;
}

//  writes the data member float ColoredVertex::vx
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex2vx(ColoredVertex *self, float value) {
  self->vx = value;
}

//  reads the data member float ColoredVertex::vy
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex2vy(ColoredVertex *self) {
  return self->vy;
}

//  writes the data member float ColoredVertex::vy
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex2vy(ColoredVertex *self, float value) {
  self->vy = value;
}

//  reads the data member float ColoredVertex::ax
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex2ax(ColoredVertex *self) {
  return self->ax;
}

//  writes the data member float ColoredVertex::ax
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex2ax(ColoredVertex *self, float value) {
  self->ax = value;
}

//  reads the data member float ColoredVertex::ay
extern "C" Q_DECL_EXPORT
float ritual_get_13ColoredVertex2ay(ColoredVertex *self) {
  return self->ay;
}

//  writes the data member float ColoredVertex::ay
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex2ay(ColoredVertex *self, float value) {
  self->ay = value;
}

//  reads the data member Color4ub ColoredVertex::color
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_13ColoredVertex5color(ColoredVertex *self) {
  return &self->color;
}

//  writes the data member Color4ub ColoredVertex::color
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex5color(
    ColoredVertex *self,
    const Color4ub *value) {
  self->color = *value;
}

//  reads the data member uchar ColoredVertex::tx
extern "C" Q_DECL_EXPORT
uchar ritual_get_13ColoredVertex2tx(ColoredVertex *self) {
  return self->tx;
}

//  writes the data member uchar ColoredVertex::tx
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex2tx(ColoredVertex *self, uchar value) {
  self->tx = value;
}

//  reads the data member uchar ColoredVertex::ty
extern "C" Q_DECL_EXPORT
uchar ritual_get_13ColoredVertex2ty(ColoredVertex *self) {
  return self->ty;
}

//  writes the data member uchar ColoredVertex::ty
extern "C" Q_DECL_EXPORT
void ritual_set_13ColoredVertex2ty(ColoredVertex *self, uchar value) {
  self->ty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ColoredVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ColoredVertex() {
  return new QMetaType(QMetaType::fromType<ColoredVertex>());
}
