//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtmochelpers.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/QtCore>
#include <QtCore/qtmochelpers.h>

//  QtMocHelpers::NoType::~NoType()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtMocHelpers6NoTypeD1Ev(QtMocHelpers::NoType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMocHelpers::NoType::NoType()
extern "C" Q_DECL_EXPORT
QtMocHelpers::NoType *ritual_ZN12QtMocHelpers6NoTypeC1Ev() {
  return new QtMocHelpers::NoType();
}

//  QtMocHelpers::NoType::NoType(const QtMocHelpers::NoType &other)
extern "C" Q_DECL_EXPORT
QtMocHelpers::NoType *ritual_ZN12QtMocHelpers6NoTypeC1ERKS0_(
    const QtMocHelpers::NoType *other) {
  return new QtMocHelpers::NoType(*other);
}
