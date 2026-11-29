//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>

//  QtPrivate::FunctorCallBase::~FunctorCallBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate15FunctorCallBaseD1Ev(
    QtPrivate::FunctorCallBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::FunctorCallBase::FunctorCallBase()
extern "C" Q_DECL_EXPORT
QtPrivate::FunctorCallBase *ritual_ZN9QtPrivate15FunctorCallBaseC1Ev() {
  return new QtPrivate::FunctorCallBase();
}

//  QtPrivate::FunctorCallBase::FunctorCallBase(const
//      QtPrivate::FunctorCallBase &other)
extern "C" Q_DECL_EXPORT
QtPrivate::FunctorCallBase *ritual_ZN9QtPrivate15FunctorCallBaseC1ERKS0_(
    const QtPrivate::FunctorCallBase *other) {
  return new QtPrivate::FunctorCallBase(*other);
}
