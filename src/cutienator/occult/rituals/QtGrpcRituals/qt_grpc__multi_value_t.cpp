//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qtgrpcnamespace.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qtgrpcnamespace.h>

//  QtGrpc::MultiValue_t::MultiValue_t()
extern "C" Q_DECL_EXPORT
QtGrpc::MultiValue_t *ritual_ZN6QtGrpc12MultiValue_tC1Ev() {
  return new QtGrpc::MultiValue_t();
}

//  QtGrpc::MultiValue_t::~MultiValue_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QtGrpc12MultiValue_tD1Ev(QtGrpc::MultiValue_t *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtGrpc::MultiValue_t::MultiValue_t(const QtGrpc::MultiValue_t &other)
extern "C" Q_DECL_EXPORT
QtGrpc::MultiValue_t *ritual_ZN6QtGrpc12MultiValue_tC1ERKS0_(
    const QtGrpc::MultiValue_t *other) {
  return new QtGrpc::MultiValue_t(*other);
}
