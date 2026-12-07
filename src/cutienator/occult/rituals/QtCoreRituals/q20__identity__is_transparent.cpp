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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(defined(__cpp_lib_ranges))

//  the QMetaType of q20::identity::is_transparent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_q20_identity_is_transparent() {
  return new QMetaType(QMetaType::fromType<q20::identity::is_transparent>());
}

#endif  // !(defined(__cpp_lib_ranges))
