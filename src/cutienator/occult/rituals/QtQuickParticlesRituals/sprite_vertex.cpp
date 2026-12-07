//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickimageparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  SpriteVertex::~SpriteVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN12SpriteVertexD1Ev(SpriteVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickParticles/private/qquickparticlesystem_p.h>

//  SpriteVertex::SpriteVertex()
extern "C" Q_DECL_EXPORT
SpriteVertex *ritual_ZN12SpriteVertexC1Ev() {
  return new SpriteVertex();
}

//  SpriteVertex::SpriteVertex(const SpriteVertex &other)
extern "C" Q_DECL_EXPORT
SpriteVertex *ritual_ZN12SpriteVertexC1ERKS_(const SpriteVertex *other) {
  return new SpriteVertex(*other);
}

//  reads the data member float SpriteVertex::x
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex1x(SpriteVertex *self) {
  return self->x;
}

//  writes the data member float SpriteVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex1x(SpriteVertex *self, float value) {
  self->x = value;
}

//  reads the data member float SpriteVertex::y
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex1y(SpriteVertex *self) {
  return self->y;
}

//  writes the data member float SpriteVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex1y(SpriteVertex *self, float value) {
  self->y = value;
}

//  reads the data member float SpriteVertex::rotation
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex8rotation(SpriteVertex *self) {
  return self->rotation;
}

//  writes the data member float SpriteVertex::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex8rotation(SpriteVertex *self, float value) {
  self->rotation = value;
}

//  reads the data member float SpriteVertex::rotationVelocity
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex16rotationVelocity(SpriteVertex *self) {
  return self->rotationVelocity;
}

//  writes the data member float SpriteVertex::rotationVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex16rotationVelocity(
    SpriteVertex *self,
    float value) {
  self->rotationVelocity = value;
}

//  reads the data member float SpriteVertex::t
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex1t(SpriteVertex *self) {
  return self->t;
}

//  writes the data member float SpriteVertex::t
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex1t(SpriteVertex *self, float value) {
  self->t = value;
}

//  reads the data member float SpriteVertex::lifeSpan
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex8lifeSpan(SpriteVertex *self) {
  return self->lifeSpan;
}

//  writes the data member float SpriteVertex::lifeSpan
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex8lifeSpan(SpriteVertex *self, float value) {
  self->lifeSpan = value;
}

//  reads the data member float SpriteVertex::size
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex4size(SpriteVertex *self) {
  return self->size;
}

//  writes the data member float SpriteVertex::size
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex4size(SpriteVertex *self, float value) {
  self->size = value;
}

//  reads the data member float SpriteVertex::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex7endSize(SpriteVertex *self) {
  return self->endSize;
}

//  writes the data member float SpriteVertex::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex7endSize(SpriteVertex *self, float value) {
  self->endSize = value;
}

//  reads the data member float SpriteVertex::vx
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2vx(SpriteVertex *self) {
  return self->vx;
}

//  writes the data member float SpriteVertex::vx
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2vx(SpriteVertex *self, float value) {
  self->vx = value;
}

//  reads the data member float SpriteVertex::vy
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2vy(SpriteVertex *self) {
  return self->vy;
}

//  writes the data member float SpriteVertex::vy
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2vy(SpriteVertex *self, float value) {
  self->vy = value;
}

//  reads the data member float SpriteVertex::ax
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2ax(SpriteVertex *self) {
  return self->ax;
}

//  writes the data member float SpriteVertex::ax
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2ax(SpriteVertex *self, float value) {
  self->ax = value;
}

//  reads the data member float SpriteVertex::ay
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2ay(SpriteVertex *self) {
  return self->ay;
}

//  writes the data member float SpriteVertex::ay
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2ay(SpriteVertex *self, float value) {
  self->ay = value;
}

//  reads the data member Color4ub SpriteVertex::color
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_12SpriteVertex5color(SpriteVertex *self) {
  return &self->color;
}

//  writes the data member Color4ub SpriteVertex::color
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex5color(
    SpriteVertex *self,
    const Color4ub *value) {
  self->color = *value;
}

//  reads the data member float SpriteVertex::xx
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2xx(SpriteVertex *self) {
  return self->xx;
}

//  writes the data member float SpriteVertex::xx
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2xx(SpriteVertex *self, float value) {
  self->xx = value;
}

//  reads the data member float SpriteVertex::xy
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2xy(SpriteVertex *self) {
  return self->xy;
}

//  writes the data member float SpriteVertex::xy
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2xy(SpriteVertex *self, float value) {
  self->xy = value;
}

//  reads the data member float SpriteVertex::yx
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2yx(SpriteVertex *self) {
  return self->yx;
}

//  writes the data member float SpriteVertex::yx
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2yx(SpriteVertex *self, float value) {
  self->yx = value;
}

//  reads the data member float SpriteVertex::yy
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex2yy(SpriteVertex *self) {
  return self->yy;
}

//  writes the data member float SpriteVertex::yy
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2yy(SpriteVertex *self, float value) {
  self->yy = value;
}

//  reads the data member uchar SpriteVertex::tx
extern "C" Q_DECL_EXPORT
uchar ritual_get_12SpriteVertex2tx(SpriteVertex *self) {
  return self->tx;
}

//  writes the data member uchar SpriteVertex::tx
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2tx(SpriteVertex *self, uchar value) {
  self->tx = value;
}

//  reads the data member uchar SpriteVertex::ty
extern "C" Q_DECL_EXPORT
uchar ritual_get_12SpriteVertex2ty(SpriteVertex *self) {
  return self->ty;
}

//  writes the data member uchar SpriteVertex::ty
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex2ty(SpriteVertex *self, uchar value) {
  self->ty = value;
}

//  reads the data member uchar SpriteVertex::autoRotate
extern "C" Q_DECL_EXPORT
uchar ritual_get_12SpriteVertex10autoRotate(SpriteVertex *self) {
  return self->autoRotate;
}

//  writes the data member uchar SpriteVertex::autoRotate
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex10autoRotate(SpriteVertex *self, uchar value) {
  self->autoRotate = value;
}

//  reads the data member uchar SpriteVertex::_padding
extern "C" Q_DECL_EXPORT
uchar ritual_get_12SpriteVertex8_padding(SpriteVertex *self) {
  return self->_padding;
}

//  writes the data member uchar SpriteVertex::_padding
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex8_padding(SpriteVertex *self, uchar value) {
  self->_padding = value;
}

//  reads the data member float SpriteVertex::animW
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex5animW(SpriteVertex *self) {
  return self->animW;
}

//  writes the data member float SpriteVertex::animW
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex5animW(SpriteVertex *self, float value) {
  self->animW = value;
}

//  reads the data member float SpriteVertex::animH
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex5animH(SpriteVertex *self) {
  return self->animH;
}

//  writes the data member float SpriteVertex::animH
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex5animH(SpriteVertex *self, float value) {
  self->animH = value;
}

//  reads the data member float SpriteVertex::animProgress
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex12animProgress(SpriteVertex *self) {
  return self->animProgress;
}

//  writes the data member float SpriteVertex::animProgress
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex12animProgress(
    SpriteVertex *self,
    float value) {
  self->animProgress = value;
}

//  reads the data member float SpriteVertex::animX1
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex6animX1(SpriteVertex *self) {
  return self->animX1;
}

//  writes the data member float SpriteVertex::animX1
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex6animX1(SpriteVertex *self, float value) {
  self->animX1 = value;
}

//  reads the data member float SpriteVertex::animY1
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex6animY1(SpriteVertex *self) {
  return self->animY1;
}

//  writes the data member float SpriteVertex::animY1
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex6animY1(SpriteVertex *self, float value) {
  self->animY1 = value;
}

//  reads the data member float SpriteVertex::animX2
extern "C" Q_DECL_EXPORT
float ritual_get_12SpriteVertex6animX2(SpriteVertex *self) {
  return self->animX2;
}

//  writes the data member float SpriteVertex::animX2
extern "C" Q_DECL_EXPORT
void ritual_set_12SpriteVertex6animX2(SpriteVertex *self, float value) {
  self->animX2 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of SpriteVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SpriteVertex() {
  return new QMetaType(QMetaType::fromType<SpriteVertex>());
}
