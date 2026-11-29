//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QEventPointDerived::~QEventPointDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QEventPointDerivedD1Ev(QEventPointDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QEventPointDerived::QEventPointDerived()
extern "C" Q_DECL_EXPORT
QEventPointDerived *ritual_ZN18QEventPointDerivedC1Ev() {
  return new QEventPointDerived();
}

//  QEventPointDerived::QEventPointDerived(const QEventPointDerived &other)
extern "C" Q_DECL_EXPORT
QEventPointDerived *ritual_ZN18QEventPointDerivedC1ERKS_(
    const QEventPointDerived *other) {
  return new QEventPointDerived(*other);
}
