//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: added by hand, instances of
//  templates of the class: 3. Kept as it is when the generator runs again.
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

//  QtMultimediaPrivate::ranges::impl::min_fn::~min_fn()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate6ranges4impl6min_fnD1Ev(
    QtMultimediaPrivate::ranges::impl::min_fn *self) {
  delete self;
}

//  auto QtMultimediaPrivate::ranges::impl::min_fn::operator()<QList<int>&>(QList<int>&) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QtMultimediaPrivate6ranges4impl6min_fnclIR5QListIiEEEDaOT_(
    const QtMultimediaPrivate::ranges::impl::min_fn *self,
    QList<int> *range) {
  return (*self)(*range);
}

//  auto QtMultimediaPrivate::ranges::impl::min_fn::operator()<QList<double>&>(QList<double>&) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK19QtMultimediaPrivate6ranges4impl6min_fnclIR5QListIdEEEDaOT_(
    const QtMultimediaPrivate::ranges::impl::min_fn *self,
    QList<double> *range) {
  return (*self)(*range);
}

//  auto QtMultimediaPrivate::ranges::impl::min_fn::operator()<QList<QString>&>(QList<QString>&) const
extern "C" Q_DECL_EXPORT
QString * ritual_ZNK19QtMultimediaPrivate6ranges4impl6min_fnclIR5QListI7QStringEEEDaOT_(
    const QtMultimediaPrivate::ranges::impl::min_fn *self,
    QList<QString> *range) {
  return new QString((*self)(*range));
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(__cpp_lib_ranges))

//  QtMultimediaPrivate::ranges::impl::min_fn::min_fn()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::ranges::impl::min_fn *ritual_ZN19QtMultimediaPrivate6ranges4impl6min_fnC1Ev() {
  return new QtMultimediaPrivate::ranges::impl::min_fn();
}

//  QtMultimediaPrivate::ranges::impl::min_fn::min_fn(const
//      QtMultimediaPrivate::ranges::impl::min_fn &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::ranges::impl::min_fn *ritual_ZN19QtMultimediaPrivate6ranges4impl6min_fnC1ERKS2_(
    const QtMultimediaPrivate::ranges::impl::min_fn *other) {
  return new QtMultimediaPrivate::ranges::impl::min_fn(*other);
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(defined(__cpp_lib_ranges))

//  the QMetaType of QtMultimediaPrivate::ranges::impl::min_fn, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_ranges_impl_min_fn() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::ranges::impl::min_fn>());
}

#endif  // !(defined(__cpp_lib_ranges))
