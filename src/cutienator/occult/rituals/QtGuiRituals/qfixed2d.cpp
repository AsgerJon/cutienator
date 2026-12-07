//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstroker_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if (!(defined QFIXED_IS_26_6)) && (!(defined QFIXED_IS_32_32)) && (!(defined QFIXED_IS_16_16))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstroker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool qfixed2d::isFinite()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8qfixed2d8isFiniteEv(qfixed2d *self) {
  return self->isFinite();
}

//  bool qfixed2d::operator==(const qfixed2d &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8qfixed2deqERKS_(
    const qfixed2d *self,
    const qfixed2d *other) {
  return self->operator==(*other);
}

//  qfixed2d::~qfixed2d()
extern "C" Q_DECL_EXPORT
void ritual_ZN8qfixed2dD1Ev(qfixed2d *self) {
  delete self;
}

#endif  // (!(defined QFIXED_IS_26_6)) && (!(defined QFIXED_IS_32_32)) && (!(defined QFIXED_IS_16_16))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (!(defined QFIXED_IS_26_6)) && (!(defined QFIXED_IS_32_32)) && (!(defined QFIXED_IS_16_16))

//  qfixed2d::qfixed2d()
extern "C" Q_DECL_EXPORT
qfixed2d *ritual_ZN8qfixed2dC1Ev() {
  return new qfixed2d();
}

//  qfixed2d::qfixed2d(const qfixed2d &other)
extern "C" Q_DECL_EXPORT
qfixed2d *ritual_ZN8qfixed2dC1ERKS_(const qfixed2d *other) {
  return new qfixed2d(*other);
}

//  reads the data member qfixed qfixed2d::x
extern "C" Q_DECL_EXPORT
qfixed ritual_get_8qfixed2d1x(qfixed2d *self) {
  return self->x;
}

//  writes the data member qfixed qfixed2d::x
extern "C" Q_DECL_EXPORT
void ritual_set_8qfixed2d1x(qfixed2d *self, qfixed value) {
  self->x = value;
}

//  reads the data member qfixed qfixed2d::y
extern "C" Q_DECL_EXPORT
qfixed ritual_get_8qfixed2d1y(qfixed2d *self) {
  return self->y;
}

//  writes the data member qfixed qfixed2d::y
extern "C" Q_DECL_EXPORT
void ritual_set_8qfixed2d1y(qfixed2d *self, qfixed value) {
  self->y = value;
}

#endif  // (!(defined QFIXED_IS_26_6)) && (!(defined QFIXED_IS_32_32)) && (!(defined QFIXED_IS_16_16))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (!(defined QFIXED_IS_26_6)) && (!(defined QFIXED_IS_32_32)) && (!(defined QFIXED_IS_16_16))

//  the QMetaType of qfixed2d, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qfixed2d() {
  return new QMetaType(QMetaType::fromType<qfixed2d>());
}

#endif  // (!(defined QFIXED_IS_26_6)) && (!(defined QFIXED_IS_32_32)) && (!(defined QFIXED_IS_16_16))
