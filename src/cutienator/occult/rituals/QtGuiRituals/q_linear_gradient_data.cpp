//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLinearGradientData::~QLinearGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLinearGradientDataD1Ev(QLinearGradientData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLinearGradientData::QLinearGradientData()
extern "C" Q_DECL_EXPORT
QLinearGradientData *ritual_ZN19QLinearGradientDataC1Ev() {
  return new QLinearGradientData();
}

//  QLinearGradientData::QLinearGradientData(const QLinearGradientData
//      &other)
extern "C" Q_DECL_EXPORT
QLinearGradientData *ritual_ZN19QLinearGradientDataC1ERKS_(
    const QLinearGradientData *other) {
  return new QLinearGradientData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLinearGradientData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLinearGradientData() {
  return new QMetaType(QMetaType::fromType<QLinearGradientData>());
}
