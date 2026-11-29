//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRadialGradientData::~QRadialGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRadialGradientDataD1Ev(QRadialGradientData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRadialGradientData::QRadialGradientData()
extern "C" Q_DECL_EXPORT
QRadialGradientData *ritual_ZN19QRadialGradientDataC1Ev() {
  return new QRadialGradientData();
}

//  QRadialGradientData::QRadialGradientData(const QRadialGradientData
//      &other)
extern "C" Q_DECL_EXPORT
QRadialGradientData *ritual_ZN19QRadialGradientDataC1ERKS_(
    const QRadialGradientData *other) {
  return new QRadialGradientData(*other);
}
