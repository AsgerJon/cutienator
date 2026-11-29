//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if !(defined(__cpp_lib_ranges))
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::views::impl::values_tag::~values_tag()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate5views4impl10values_tagD1Ev(
    QtMultimediaPrivate::views::impl::values_tag *self) {
  delete self;
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(__cpp_lib_ranges))

//  QtMultimediaPrivate::views::impl::values_tag::values_tag()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::views::impl::values_tag *ritual_ZN19QtMultimediaPrivate5views4impl10values_tagC1Ev() {
  return new QtMultimediaPrivate::views::impl::values_tag();
}

//  QtMultimediaPrivate::views::impl::values_tag::values_tag(const
//      QtMultimediaPrivate::views::impl::values_tag &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::views::impl::values_tag *ritual_ZN19QtMultimediaPrivate5views4impl10values_tagC1ERKS2_(
    const QtMultimediaPrivate::views::impl::values_tag *other) {
  return new QtMultimediaPrivate::views::impl::values_tag(*other);
}

#endif  // !(defined(__cpp_lib_ranges))
