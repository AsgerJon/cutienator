//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qnamespace.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qnamespace.h>

//  Qt::Disambiguated_t::Disambiguated_t()
extern "C" Q_DECL_EXPORT
Qt::Disambiguated_t *ritual_ZN2Qt15Disambiguated_tC1Ev() {
  return new Qt::Disambiguated_t();
}

//  Qt::Disambiguated_t::~Disambiguated_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt15Disambiguated_tD1Ev(Qt::Disambiguated_t *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt::Disambiguated_t::Disambiguated_t(const Qt::Disambiguated_t &other)
extern "C" Q_DECL_EXPORT
Qt::Disambiguated_t *ritual_ZN2Qt15Disambiguated_tC1ERKS0_(
    const Qt::Disambiguated_t *other) {
  return new Qt::Disambiguated_t(*other);
}
