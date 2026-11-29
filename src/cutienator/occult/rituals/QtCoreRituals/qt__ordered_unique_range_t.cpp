//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qflatmap_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qflatmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt::OrderedUniqueRange_t::OrderedUniqueRange_t()
extern "C" Q_DECL_EXPORT
Qt::OrderedUniqueRange_t *ritual_ZN2Qt20OrderedUniqueRange_tC1Ev() {
  return new Qt::OrderedUniqueRange_t();
}

//  Qt::OrderedUniqueRange_t::~OrderedUniqueRange_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt20OrderedUniqueRange_tD1Ev(Qt::OrderedUniqueRange_t *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt::OrderedUniqueRange_t::OrderedUniqueRange_t(const
//      Qt::OrderedUniqueRange_t &other)
extern "C" Q_DECL_EXPORT
Qt::OrderedUniqueRange_t *ritual_ZN2Qt20OrderedUniqueRange_tC1ERKS0_(
    const Qt::OrderedUniqueRange_t *other) {
  return new Qt::OrderedUniqueRange_t(*other);
}
