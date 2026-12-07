//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qbrush.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qbrush.h>

//  QGradient::QGradientData::~QGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient13QGradientDataD1Ev(QGradient::QGradientData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGradient::QGradientData::QGradientData()
extern "C" Q_DECL_EXPORT
QGradient::QGradientData *ritual_ZN9QGradient13QGradientDataC1Ev() {
  return new QGradient::QGradientData();
}

//  QGradient::QGradientData::QGradientData(const QGradient::QGradientData
//      &other)
extern "C" Q_DECL_EXPORT
QGradient::QGradientData *ritual_ZN9QGradient13QGradientDataC1ERKS0_(
    const QGradient::QGradientData *other) {
  return new QGradient::QGradientData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGradient::QGradientData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGradient_QGradientData() {
  return new QMetaType(QMetaType::fromType<QGradient::QGradientData>());
}
