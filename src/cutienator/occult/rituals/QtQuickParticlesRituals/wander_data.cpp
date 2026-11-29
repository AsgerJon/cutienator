//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickwander_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickwander_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  WanderData::~WanderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10WanderDataD1Ev(WanderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  WanderData::WanderData()
extern "C" Q_DECL_EXPORT
WanderData *ritual_ZN10WanderDataC1Ev() {
  return new WanderData();
}

//  WanderData::WanderData(const WanderData &other)
extern "C" Q_DECL_EXPORT
WanderData *ritual_ZN10WanderDataC1ERKS_(const WanderData *other) {
  return new WanderData(*other);
}

//  reads the data member qreal WanderData::x_vel
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5x_vel(WanderData *self) {
  return self->x_vel;
}

//  writes the data member qreal WanderData::x_vel
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5x_vel(WanderData *self, qreal value) {
  self->x_vel = value;
}

//  reads the data member qreal WanderData::y_vel
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5y_vel(WanderData *self) {
  return self->y_vel;
}

//  writes the data member qreal WanderData::y_vel
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5y_vel(WanderData *self, qreal value) {
  self->y_vel = value;
}

//  reads the data member qreal WanderData::x_peak
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData6x_peak(WanderData *self) {
  return self->x_peak;
}

//  writes the data member qreal WanderData::x_peak
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData6x_peak(WanderData *self, qreal value) {
  self->x_peak = value;
}

//  reads the data member qreal WanderData::x_var
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5x_var(WanderData *self) {
  return self->x_var;
}

//  writes the data member qreal WanderData::x_var
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5x_var(WanderData *self, qreal value) {
  self->x_var = value;
}

//  reads the data member qreal WanderData::y_peak
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData6y_peak(WanderData *self) {
  return self->y_peak;
}

//  writes the data member qreal WanderData::y_peak
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData6y_peak(WanderData *self, qreal value) {
  self->y_peak = value;
}

//  reads the data member qreal WanderData::y_var
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5y_var(WanderData *self) {
  return self->y_var;
}

//  writes the data member qreal WanderData::y_var
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5y_var(WanderData *self, qreal value) {
  self->y_var = value;
}
