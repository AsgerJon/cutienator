//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGradientData::~QGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGradientDataD1Ev(QGradientData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGradientData::QGradientData()
extern "C" Q_DECL_EXPORT
QGradientData *ritual_ZN13QGradientDataC1Ev() {
  return new QGradientData();
}

//  QGradientData::QGradientData(const QGradientData &other)
extern "C" Q_DECL_EXPORT
QGradientData *ritual_ZN13QGradientDataC1ERKS_(const QGradientData *other) {
  return new QGradientData(*other);
}

//  reads the data member QGradient::Spread QGradientData::spread
extern "C" Q_DECL_EXPORT
QGradient::Spread ritual_get_13QGradientData6spread(QGradientData *self) {
  return self->spread;
}

//  writes the data member QGradient::Spread QGradientData::spread
extern "C" Q_DECL_EXPORT
void ritual_set_13QGradientData6spread(
    QGradientData *self,
    QGradient::Spread value) {
  self->spread = value;
}

#if QT_CONFIG(raster_64bit) || QT_CONFIG(raster_fp)
//  reads the data member const QRgba64 * QGradientData::colorTable64
extern "C" Q_DECL_EXPORT
const QRgba64 *ritual_get_13QGradientData12colorTable64(
    QGradientData *self) {
  return self->colorTable64;
}
#endif  // QT_CONFIG(raster_64bit) || QT_CONFIG(raster_fp)

#if QT_CONFIG(raster_64bit) || QT_CONFIG(raster_fp)
//  writes the data member const QRgba64 * QGradientData::colorTable64
extern "C" Q_DECL_EXPORT
void ritual_set_13QGradientData12colorTable64(
    QGradientData *self,
    const QRgba64 *value) {
  self->colorTable64 = value;
}
#endif  // QT_CONFIG(raster_64bit) || QT_CONFIG(raster_fp)

//  reads the data member const QRgb * QGradientData::colorTable32
extern "C" Q_DECL_EXPORT
const QRgb *ritual_get_13QGradientData12colorTable32(QGradientData *self) {
  return self->colorTable32;
}

//  writes the data member const QRgb * QGradientData::colorTable32
extern "C" Q_DECL_EXPORT
void ritual_set_13QGradientData12colorTable32(
    QGradientData *self,
    const QRgb *value) {
  self->colorTable32 = value;
}

//  reads the data member uint QGradientData::alphaColor
extern "C" Q_DECL_EXPORT
uint ritual_get_13QGradientData10alphaColor(QGradientData *self) {
  return self->alphaColor;
}

//  writes the data member uint QGradientData::alphaColor
extern "C" Q_DECL_EXPORT
void ritual_set_13QGradientData10alphaColor(
    QGradientData *self,
    uint value) {
  self->alphaColor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGradientData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGradientData() {
  return new QMetaType(QMetaType::fromType<QGradientData>());
}
