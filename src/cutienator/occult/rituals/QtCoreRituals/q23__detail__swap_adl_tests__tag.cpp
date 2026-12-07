//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qexpected_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !(defined(_MSC_VER) && _MSC_VER <= 1900)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qexpected_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  q23::detail::swap_adl_tests::tag::~tag()
extern "C" Q_DECL_EXPORT
void ritual_ZN3q236detail14swap_adl_tests3tagD1Ev(
    q23::detail::swap_adl_tests::tag *self) {
  delete self;
}

#endif  // !(defined(_MSC_VER) && _MSC_VER <= 1900)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(_MSC_VER) && _MSC_VER <= 1900)

//  q23::detail::swap_adl_tests::tag::tag()
extern "C" Q_DECL_EXPORT
q23::detail::swap_adl_tests::tag *ritual_ZN3q236detail14swap_adl_tests3tagC1Ev() {
  return new q23::detail::swap_adl_tests::tag();
}

//  q23::detail::swap_adl_tests::tag::tag(const
//      q23::detail::swap_adl_tests::tag &other)
extern "C" Q_DECL_EXPORT
q23::detail::swap_adl_tests::tag *ritual_ZN3q236detail14swap_adl_tests3tagC1ERKS2_(
    const q23::detail::swap_adl_tests::tag *other) {
  return new q23::detail::swap_adl_tests::tag(*other);
}

#endif  // !(defined(_MSC_VER) && _MSC_VER <= 1900)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(defined(_MSC_VER) && _MSC_VER <= 1900)

//  the QMetaType of q23::detail::swap_adl_tests::tag, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_q23_detail_swap_adl_tests_tag() {
  return new QMetaType(QMetaType::fromType<q23::detail::swap_adl_tests::tag>());
}

#endif  // !(defined(_MSC_VER) && _MSC_VER <= 1900)
