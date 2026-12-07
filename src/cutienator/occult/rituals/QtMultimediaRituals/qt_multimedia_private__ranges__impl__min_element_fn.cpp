//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if !(defined(__cpp_lib_ranges))
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmultimedia_ranges_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::ranges::impl::min_element_fn::~min_element_fn()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate6ranges4impl14min_element_fnD1Ev(
    QtMultimediaPrivate::ranges::impl::min_element_fn *self) {
  delete self;
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(__cpp_lib_ranges))

//  QtMultimediaPrivate::ranges::impl::min_element_fn::min_element_fn()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::ranges::impl::min_element_fn *ritual_ZN19QtMultimediaPrivate6ranges4impl14min_element_fnC1Ev() {
  return new QtMultimediaPrivate::ranges::impl::min_element_fn();
}

//  QtMultimediaPrivate::ranges::impl::min_element_fn::min_element_fn(const
//      QtMultimediaPrivate::ranges::impl::min_element_fn &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::ranges::impl::min_element_fn *ritual_ZN19QtMultimediaPrivate6ranges4impl14min_element_fnC1ERKS2_(
    const QtMultimediaPrivate::ranges::impl::min_element_fn *other) {
  return new QtMultimediaPrivate::ranges::impl::min_element_fn(*other);
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(defined(__cpp_lib_ranges))

//  the QMetaType of QtMultimediaPrivate::ranges::impl::min_element_fn, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_ranges_impl_min_element_fn() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::ranges::impl::min_element_fn>());
}

#endif  // !(defined(__cpp_lib_ranges))
