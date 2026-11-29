//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RadialGradientValues::~RadialGradientValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN20RadialGradientValuesD1Ev(RadialGradientValues *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  RadialGradientValues::RadialGradientValues()
extern "C" Q_DECL_EXPORT
RadialGradientValues *ritual_ZN20RadialGradientValuesC1Ev() {
  return new RadialGradientValues();
}

//  RadialGradientValues::RadialGradientValues(const RadialGradientValues
//      &other)
extern "C" Q_DECL_EXPORT
RadialGradientValues *ritual_ZN20RadialGradientValuesC1ERKS_(
    const RadialGradientValues *other) {
  return new RadialGradientValues(*other);
}

//  reads the data member qreal RadialGradientValues::dx
extern "C" Q_DECL_EXPORT
qreal ritual_get_20RadialGradientValues2dx(RadialGradientValues *self) {
  return self->dx;
}

//  writes the data member qreal RadialGradientValues::dx
extern "C" Q_DECL_EXPORT
void ritual_set_20RadialGradientValues2dx(
    RadialGradientValues *self,
    qreal value) {
  self->dx = value;
}

//  reads the data member qreal RadialGradientValues::dy
extern "C" Q_DECL_EXPORT
qreal ritual_get_20RadialGradientValues2dy(RadialGradientValues *self) {
  return self->dy;
}

//  writes the data member qreal RadialGradientValues::dy
extern "C" Q_DECL_EXPORT
void ritual_set_20RadialGradientValues2dy(
    RadialGradientValues *self,
    qreal value) {
  self->dy = value;
}

//  reads the data member qreal RadialGradientValues::dr
extern "C" Q_DECL_EXPORT
qreal ritual_get_20RadialGradientValues2dr(RadialGradientValues *self) {
  return self->dr;
}

//  writes the data member qreal RadialGradientValues::dr
extern "C" Q_DECL_EXPORT
void ritual_set_20RadialGradientValues2dr(
    RadialGradientValues *self,
    qreal value) {
  self->dr = value;
}

//  reads the data member qreal RadialGradientValues::sqrfr
extern "C" Q_DECL_EXPORT
qreal ritual_get_20RadialGradientValues5sqrfr(RadialGradientValues *self) {
  return self->sqrfr;
}

//  writes the data member qreal RadialGradientValues::sqrfr
extern "C" Q_DECL_EXPORT
void ritual_set_20RadialGradientValues5sqrfr(
    RadialGradientValues *self,
    qreal value) {
  self->sqrfr = value;
}

//  reads the data member qreal RadialGradientValues::a
extern "C" Q_DECL_EXPORT
qreal ritual_get_20RadialGradientValues1a(RadialGradientValues *self) {
  return self->a;
}

//  writes the data member qreal RadialGradientValues::a
extern "C" Q_DECL_EXPORT
void ritual_set_20RadialGradientValues1a(
    RadialGradientValues *self,
    qreal value) {
  self->a = value;
}

//  reads the data member bool RadialGradientValues::extended
extern "C" Q_DECL_EXPORT
bool ritual_get_20RadialGradientValues8extended(RadialGradientValues *self) {
  return self->extended;
}

//  writes the data member bool RadialGradientValues::extended
extern "C" Q_DECL_EXPORT
void ritual_set_20RadialGradientValues8extended(
    RadialGradientValues *self,
    bool value) {
  self->extended = value;
}
