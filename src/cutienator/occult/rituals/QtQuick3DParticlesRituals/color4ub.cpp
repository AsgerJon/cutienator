//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Color4ub::~Color4ub()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Color4ubD1Ev(Color4ub *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Color4ub::Color4ub()
extern "C" Q_DECL_EXPORT
Color4ub *ritual_ZN8Color4ubC1Ev() {
  return new Color4ub();
}

//  Color4ub::Color4ub(const Color4ub &other)
extern "C" Q_DECL_EXPORT
Color4ub *ritual_ZN8Color4ubC1ERKS_(const Color4ub *other) {
  return new Color4ub(*other);
}

//  reads the data member uchar Color4ub::r
extern "C" Q_DECL_EXPORT
uchar ritual_get_8Color4ub1r(Color4ub *self) {
  return self->r;
}

//  writes the data member uchar Color4ub::r
extern "C" Q_DECL_EXPORT
void ritual_set_8Color4ub1r(Color4ub *self, uchar value) {
  self->r = value;
}

//  reads the data member uchar Color4ub::g
extern "C" Q_DECL_EXPORT
uchar ritual_get_8Color4ub1g(Color4ub *self) {
  return self->g;
}

//  writes the data member uchar Color4ub::g
extern "C" Q_DECL_EXPORT
void ritual_set_8Color4ub1g(Color4ub *self, uchar value) {
  self->g = value;
}

//  reads the data member uchar Color4ub::b
extern "C" Q_DECL_EXPORT
uchar ritual_get_8Color4ub1b(Color4ub *self) {
  return self->b;
}

//  writes the data member uchar Color4ub::b
extern "C" Q_DECL_EXPORT
void ritual_set_8Color4ub1b(Color4ub *self, uchar value) {
  self->b = value;
}

//  reads the data member uchar Color4ub::a
extern "C" Q_DECL_EXPORT
uchar ritual_get_8Color4ub1a(Color4ub *self) {
  return self->a;
}

//  writes the data member uchar Color4ub::a
extern "C" Q_DECL_EXPORT
void ritual_set_8Color4ub1a(Color4ub *self, uchar value) {
  self->a = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Color4ub, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Color4ub() {
  return new QMetaType(QMetaType::fromType<Color4ub>());
}
