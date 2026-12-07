//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: added by hand, instances of
//  templates of the class: 2. Kept as it is when the generator runs again.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if !(defined(__cpp_lib_ranges))
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmultimedia_ranges_p.h>
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <functional>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::ranges::impl::upper_bound_fn::~upper_bound_fn()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate6ranges4impl14upper_bound_fnD1Ev(
    QtMultimediaPrivate::ranges::impl::upper_bound_fn *self) {
  delete self;
}

//  auto QtMultimediaPrivate::ranges::impl::upper_bound_fn::operator()<QList<int>&,
//      int, std::less<void> >(QList<int>&, int const&,
//      std::less<void>) const
extern "C" Q_DECL_EXPORT
QList<int>::iterator *ritual_ZNK19QtMultimediaPrivate6ranges4impl14upper_bound_fnclIR5QListIiEEiSt4lessIvEEEDaOT_RKT0_T1_(
    const QtMultimediaPrivate::ranges::impl::upper_bound_fn *self,
    QList<int> *range,
    int value) {
  return new QList<int>::iterator((*self)(*range, value));
}

//  auto QtMultimediaPrivate::ranges::impl::upper_bound_fn::operator()<QList<double>&,
//      double, std::less<void> >(QList<double>&, double const&,
//      std::less<void>) const
extern "C" Q_DECL_EXPORT
QList<double>::iterator *ritual_ZNK19QtMultimediaPrivate6ranges4impl14upper_bound_fnclIR5QListIdEEdSt4lessIvEEEDaOT_RKT0_T1_(
    const QtMultimediaPrivate::ranges::impl::upper_bound_fn *self,
    QList<double> *range,
    double value) {
  return new QList<double>::iterator((*self)(*range, value));
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(__cpp_lib_ranges))

//  QtMultimediaPrivate::ranges::impl::upper_bound_fn::upper_bound_fn()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::ranges::impl::upper_bound_fn *ritual_ZN19QtMultimediaPrivate6ranges4impl14upper_bound_fnC1Ev() {
  return new QtMultimediaPrivate::ranges::impl::upper_bound_fn();
}

//  QtMultimediaPrivate::ranges::impl::upper_bound_fn::upper_bound_fn(const
//      QtMultimediaPrivate::ranges::impl::upper_bound_fn &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::ranges::impl::upper_bound_fn *ritual_ZN19QtMultimediaPrivate6ranges4impl14upper_bound_fnC1ERKS2_(
    const QtMultimediaPrivate::ranges::impl::upper_bound_fn *other) {
  return new QtMultimediaPrivate::ranges::impl::upper_bound_fn(*other);
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(defined(__cpp_lib_ranges))

//  the QMetaType of QtMultimediaPrivate::ranges::impl::upper_bound_fn, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_ranges_impl_upper_bound_fn() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::ranges::impl::upper_bound_fn>());
}

#endif  // !(defined(__cpp_lib_ranges))
