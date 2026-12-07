//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/pieslicedata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/pieslicedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  PieSliceData::PieSliceData()
extern "C" Q_DECL_EXPORT
PieSliceData *ritual_ZN12PieSliceDataC1Ev() {
  return new PieSliceData();
}

//  bool PieSliceData::operator!=(const PieSliceData &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12PieSliceDataneERKS_(
    const PieSliceData *self,
    const PieSliceData *other) {
  return self->operator!=(*other);
}

//  PieSliceData::~PieSliceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12PieSliceDataD1Ev(PieSliceData *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  PieSliceData::PieSliceData(const PieSliceData &other)
extern "C" Q_DECL_EXPORT
PieSliceData *ritual_ZN12PieSliceDataC1ERKS_(const PieSliceData *other) {
  return new PieSliceData(*other);
}

//  reads the data member qreal PieSliceData::m_value
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData7m_value(PieSliceData *self) {
  return self->m_value;
}

//  writes the data member qreal PieSliceData::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData7m_value(PieSliceData *self, qreal value) {
  self->m_value = value;
}

//  reads the data member bool PieSliceData::m_isExploded
extern "C" Q_DECL_EXPORT
bool ritual_get_12PieSliceData12m_isExploded(PieSliceData *self) {
  return self->m_isExploded;
}

//  writes the data member bool PieSliceData::m_isExploded
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData12m_isExploded(
    PieSliceData *self,
    bool value) {
  self->m_isExploded = value;
}

//  reads the data member qreal PieSliceData::m_explodeDistanceFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData23m_explodeDistanceFactor(
    PieSliceData *self) {
  return self->m_explodeDistanceFactor;
}

//  writes the data member qreal PieSliceData::m_explodeDistanceFactor
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData23m_explodeDistanceFactor(
    PieSliceData *self,
    qreal value) {
  self->m_explodeDistanceFactor = value;
}

//  reads the data member bool PieSliceData::m_isLabelVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_12PieSliceData16m_isLabelVisible(PieSliceData *self) {
  return self->m_isLabelVisible;
}

//  writes the data member bool PieSliceData::m_isLabelVisible
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData16m_isLabelVisible(
    PieSliceData *self,
    bool value) {
  self->m_isLabelVisible = value;
}

//  reads the data member QString PieSliceData::m_labelText
extern "C" Q_DECL_EXPORT
QString *ritual_get_12PieSliceData11m_labelText(PieSliceData *self) {
  return new QString(self->m_labelText);
}

//  writes the data member QString PieSliceData::m_labelText
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData11m_labelText(
    PieSliceData *self,
    const QString *value) {
  self->m_labelText = *value;
}

//  reads the data member QPieSlice::LabelPosition
//      PieSliceData::m_labelPosition
extern "C" Q_DECL_EXPORT
QPieSlice::LabelPosition ritual_get_12PieSliceData15m_labelPosition(
    PieSliceData *self) {
  return self->m_labelPosition;
}

//  writes the data member QPieSlice::LabelPosition
//      PieSliceData::m_labelPosition
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData15m_labelPosition(
    PieSliceData *self,
    QPieSlice::LabelPosition value) {
  self->m_labelPosition = value;
}

//  reads the data member qreal PieSliceData::m_labelArmLengthFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData22m_labelArmLengthFactor(PieSliceData *self) {
  return self->m_labelArmLengthFactor;
}

//  writes the data member qreal PieSliceData::m_labelArmLengthFactor
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData22m_labelArmLengthFactor(
    PieSliceData *self,
    qreal value) {
  self->m_labelArmLengthFactor = value;
}

//  reads the data member qreal PieSliceData::m_percentage
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData12m_percentage(PieSliceData *self) {
  return self->m_percentage;
}

//  writes the data member qreal PieSliceData::m_percentage
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData12m_percentage(
    PieSliceData *self,
    qreal value) {
  self->m_percentage = value;
}

//  reads the data member QPointF PieSliceData::m_center
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_12PieSliceData8m_center(PieSliceData *self) {
  return &self->m_center;
}

//  writes the data member QPointF PieSliceData::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData8m_center(
    PieSliceData *self,
    const QPointF *value) {
  self->m_center = *value;
}

//  reads the data member qreal PieSliceData::m_radius
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData8m_radius(PieSliceData *self) {
  return self->m_radius;
}

//  writes the data member qreal PieSliceData::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData8m_radius(PieSliceData *self, qreal value) {
  self->m_radius = value;
}

//  reads the data member qreal PieSliceData::m_startAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData12m_startAngle(PieSliceData *self) {
  return self->m_startAngle;
}

//  writes the data member qreal PieSliceData::m_startAngle
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData12m_startAngle(
    PieSliceData *self,
    qreal value) {
  self->m_startAngle = value;
}

//  reads the data member qreal PieSliceData::m_angleSpan
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData11m_angleSpan(PieSliceData *self) {
  return self->m_angleSpan;
}

//  writes the data member qreal PieSliceData::m_angleSpan
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData11m_angleSpan(
    PieSliceData *self,
    qreal value) {
  self->m_angleSpan = value;
}

//  reads the data member qreal PieSliceData::m_holeRadius
extern "C" Q_DECL_EXPORT
qreal ritual_get_12PieSliceData12m_holeRadius(PieSliceData *self) {
  return self->m_holeRadius;
}

//  writes the data member qreal PieSliceData::m_holeRadius
extern "C" Q_DECL_EXPORT
void ritual_set_12PieSliceData12m_holeRadius(
    PieSliceData *self,
    qreal value) {
  self->m_holeRadius = value;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_pie_chart)

//  the QMetaType of PieSliceData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_PieSliceData() {
  return new QMetaType(QMetaType::fromType<PieSliceData>());
}

#endif  // QT_CONFIG(charts_pie_chart)
