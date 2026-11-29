//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  LinearGradientValues::~LinearGradientValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN20LinearGradientValuesD1Ev(LinearGradientValues *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  LinearGradientValues::LinearGradientValues()
extern "C" Q_DECL_EXPORT
LinearGradientValues *ritual_ZN20LinearGradientValuesC1Ev() {
  return new LinearGradientValues();
}

//  LinearGradientValues::LinearGradientValues(const LinearGradientValues
//      &other)
extern "C" Q_DECL_EXPORT
LinearGradientValues *ritual_ZN20LinearGradientValuesC1ERKS_(
    const LinearGradientValues *other) {
  return new LinearGradientValues(*other);
}

//  reads the data member qreal LinearGradientValues::dx
extern "C" Q_DECL_EXPORT
qreal ritual_get_20LinearGradientValues2dx(LinearGradientValues *self) {
  return self->dx;
}

//  writes the data member qreal LinearGradientValues::dx
extern "C" Q_DECL_EXPORT
void ritual_set_20LinearGradientValues2dx(
    LinearGradientValues *self,
    qreal value) {
  self->dx = value;
}

//  reads the data member qreal LinearGradientValues::dy
extern "C" Q_DECL_EXPORT
qreal ritual_get_20LinearGradientValues2dy(LinearGradientValues *self) {
  return self->dy;
}

//  writes the data member qreal LinearGradientValues::dy
extern "C" Q_DECL_EXPORT
void ritual_set_20LinearGradientValues2dy(
    LinearGradientValues *self,
    qreal value) {
  self->dy = value;
}

//  reads the data member qreal LinearGradientValues::l
extern "C" Q_DECL_EXPORT
qreal ritual_get_20LinearGradientValues1l(LinearGradientValues *self) {
  return self->l;
}

//  writes the data member qreal LinearGradientValues::l
extern "C" Q_DECL_EXPORT
void ritual_set_20LinearGradientValues1l(
    LinearGradientValues *self,
    qreal value) {
  self->l = value;
}

//  reads the data member qreal LinearGradientValues::off
extern "C" Q_DECL_EXPORT
qreal ritual_get_20LinearGradientValues3off(LinearGradientValues *self) {
  return self->off;
}

//  writes the data member qreal LinearGradientValues::off
extern "C" Q_DECL_EXPORT
void ritual_set_20LinearGradientValues3off(
    LinearGradientValues *self,
    qreal value) {
  self->off = value;
}
