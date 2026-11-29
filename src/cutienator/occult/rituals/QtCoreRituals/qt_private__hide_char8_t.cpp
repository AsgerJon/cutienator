//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qutf8stringview.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qutf8stringview.h>

//  QtPrivate::hide_char8_t::~hide_char8_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate12hide_char8_tD1Ev(QtPrivate::hide_char8_t *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::hide_char8_t::hide_char8_t()
extern "C" Q_DECL_EXPORT
QtPrivate::hide_char8_t *ritual_ZN9QtPrivate12hide_char8_tC1Ev() {
  return new QtPrivate::hide_char8_t();
}

//  QtPrivate::hide_char8_t::hide_char8_t(const QtPrivate::hide_char8_t
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::hide_char8_t *ritual_ZN9QtPrivate12hide_char8_tC1ERKS0_(
    const QtPrivate::hide_char8_t *other) {
  return new QtPrivate::hide_char8_t(*other);
}
