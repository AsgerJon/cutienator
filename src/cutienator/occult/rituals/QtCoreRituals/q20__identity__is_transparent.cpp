//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/q20functional.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if !(defined(__cpp_lib_ranges))
#include <QtCore/q20functional.h>

//  q20::identity::is_transparent::~is_transparent()
extern "C" Q_DECL_EXPORT
void ritual_ZN3q208identity14is_transparentD1Ev(
    q20::identity::is_transparent *self) {
  delete self;
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(__cpp_lib_ranges))

//  q20::identity::is_transparent::is_transparent()
extern "C" Q_DECL_EXPORT
q20::identity::is_transparent *ritual_ZN3q208identity14is_transparentC1Ev() {
  return new q20::identity::is_transparent();
}

//  q20::identity::is_transparent::is_transparent(const
//      q20::identity::is_transparent &other)
extern "C" Q_DECL_EXPORT
q20::identity::is_transparent *ritual_ZN3q208identity14is_transparentC1ERKS1_(
    const q20::identity::is_transparent *other) {
  return new q20::identity::is_transparent(*other);
}

#endif  // !(defined(__cpp_lib_ranges))
