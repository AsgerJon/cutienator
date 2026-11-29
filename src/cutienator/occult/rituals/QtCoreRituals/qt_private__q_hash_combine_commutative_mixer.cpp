//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qhashfunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qhashfunctions.h>

//  QtPrivate::QHashCombineCommutativeMixer::~QHashCombineCommutativeMixer()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate28QHashCombineCommutativeMixerD1Ev(
    QtPrivate::QHashCombineCommutativeMixer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QHashCombineCommutativeMixer::QHashCombineCommutativeMixer()
extern "C" Q_DECL_EXPORT
QtPrivate::QHashCombineCommutativeMixer *ritual_ZN9QtPrivate28QHashCombineCommutativeMixerC1Ev() {
  return new QtPrivate::QHashCombineCommutativeMixer();
}

//  QtPrivate::QHashCombineCommutativeMixer::QHashCombineCommutativeMixer(con
//      st QtPrivate::QHashCombineCommutativeMixer &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QHashCombineCommutativeMixer *ritual_ZN9QtPrivate28QHashCombineCommutativeMixerC1ERKS0_(
    const QtPrivate::QHashCombineCommutativeMixer *other) {
  return new QtPrivate::QHashCombineCommutativeMixer(*other);
}
