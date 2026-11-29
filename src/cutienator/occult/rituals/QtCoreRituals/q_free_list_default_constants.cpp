//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfreelist_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfreelist_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFreeListDefaultConstants::~QFreeListDefaultConstants()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QFreeListDefaultConstantsD1Ev(
    QFreeListDefaultConstants *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFreeListDefaultConstants::QFreeListDefaultConstants()
extern "C" Q_DECL_EXPORT
QFreeListDefaultConstants *ritual_ZN25QFreeListDefaultConstantsC1Ev() {
  return new QFreeListDefaultConstants();
}

//  QFreeListDefaultConstants::QFreeListDefaultConstants(const
//      QFreeListDefaultConstants &other)
extern "C" Q_DECL_EXPORT
QFreeListDefaultConstants *ritual_ZN25QFreeListDefaultConstantsC1ERKS_(
    const QFreeListDefaultConstants *other) {
  return new QFreeListDefaultConstants(*other);
}
