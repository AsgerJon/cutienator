//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Vector3b::~Vector3b()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Vector3bD1Ev(Vector3b *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Vector3b::Vector3b()
extern "C" Q_DECL_EXPORT
Vector3b *ritual_ZN8Vector3bC1Ev() {
  return new Vector3b();
}

//  Vector3b::Vector3b(const Vector3b &other)
extern "C" Q_DECL_EXPORT
Vector3b *ritual_ZN8Vector3bC1ERKS_(const Vector3b *other) {
  return new Vector3b(*other);
}

//  reads the data member qint8 Vector3b::x
extern "C" Q_DECL_EXPORT
qint8 ritual_get_8Vector3b1x(Vector3b *self) {
  return self->x;
}

//  writes the data member qint8 Vector3b::x
extern "C" Q_DECL_EXPORT
void ritual_set_8Vector3b1x(Vector3b *self, qint8 value) {
  self->x = value;
}

//  reads the data member qint8 Vector3b::y
extern "C" Q_DECL_EXPORT
qint8 ritual_get_8Vector3b1y(Vector3b *self) {
  return self->y;
}

//  writes the data member qint8 Vector3b::y
extern "C" Q_DECL_EXPORT
void ritual_set_8Vector3b1y(Vector3b *self, qint8 value) {
  self->y = value;
}

//  reads the data member qint8 Vector3b::z
extern "C" Q_DECL_EXPORT
qint8 ritual_get_8Vector3b1z(Vector3b *self) {
  return self->z;
}

//  writes the data member qint8 Vector3b::z
extern "C" Q_DECL_EXPORT
void ritual_set_8Vector3b1z(Vector3b *self, qint8 value) {
  self->z = value;
}
