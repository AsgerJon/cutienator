//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qbrush.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qbrush.h>
#include <QtCore/qmetatype.h>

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

//  QGradient::QGradientData::~QGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient13QGradientDataD1Ev(QGradient::QGradientData *self) {
  delete self;
}

//  the QMetaType of QGradient::QGradientData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGradient_QGradientData() {
  return new QMetaType(QMetaType::fromType<QGradient::QGradientData>());
}
