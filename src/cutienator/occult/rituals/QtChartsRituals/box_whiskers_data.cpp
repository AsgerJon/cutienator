//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/boxwhiskersdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/boxwhiskersdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  BoxWhiskersData::BoxWhiskersData()
extern "C" Q_DECL_EXPORT
BoxWhiskersData *ritual_ZN15BoxWhiskersDataC1Ev() {
  return new BoxWhiskersData();
}

//  BoxWhiskersData::~BoxWhiskersData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15BoxWhiskersDataD1Ev(BoxWhiskersData *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)

//  BoxWhiskersData::BoxWhiskersData(const BoxWhiskersData &other)
extern "C" Q_DECL_EXPORT
BoxWhiskersData *ritual_ZN15BoxWhiskersDataC1ERKS_(
    const BoxWhiskersData *other) {
  return new BoxWhiskersData(*other);
}

//  reads the data member qreal BoxWhiskersData::m_lowerExtreme
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData14m_lowerExtreme(BoxWhiskersData *self) {
  return self->m_lowerExtreme;
}

//  writes the data member qreal BoxWhiskersData::m_lowerExtreme
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData14m_lowerExtreme(
    BoxWhiskersData *self,
    qreal value) {
  self->m_lowerExtreme = value;
}

//  reads the data member qreal BoxWhiskersData::m_lowerQuartile
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData15m_lowerQuartile(BoxWhiskersData *self) {
  return self->m_lowerQuartile;
}

//  writes the data member qreal BoxWhiskersData::m_lowerQuartile
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData15m_lowerQuartile(
    BoxWhiskersData *self,
    qreal value) {
  self->m_lowerQuartile = value;
}

//  reads the data member qreal BoxWhiskersData::m_median
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData8m_median(BoxWhiskersData *self) {
  return self->m_median;
}

//  writes the data member qreal BoxWhiskersData::m_median
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData8m_median(
    BoxWhiskersData *self,
    qreal value) {
  self->m_median = value;
}

//  reads the data member qreal BoxWhiskersData::m_upperQuartile
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData15m_upperQuartile(BoxWhiskersData *self) {
  return self->m_upperQuartile;
}

//  writes the data member qreal BoxWhiskersData::m_upperQuartile
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData15m_upperQuartile(
    BoxWhiskersData *self,
    qreal value) {
  self->m_upperQuartile = value;
}

//  reads the data member qreal BoxWhiskersData::m_upperExtreme
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData14m_upperExtreme(BoxWhiskersData *self) {
  return self->m_upperExtreme;
}

//  writes the data member qreal BoxWhiskersData::m_upperExtreme
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData14m_upperExtreme(
    BoxWhiskersData *self,
    qreal value) {
  self->m_upperExtreme = value;
}

//  reads the data member int BoxWhiskersData::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_15BoxWhiskersData7m_index(BoxWhiskersData *self) {
  return self->m_index;
}

//  writes the data member int BoxWhiskersData::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData7m_index(BoxWhiskersData *self, int value) {
  self->m_index = value;
}

//  reads the data member int BoxWhiskersData::m_boxItems
extern "C" Q_DECL_EXPORT
int ritual_get_15BoxWhiskersData10m_boxItems(BoxWhiskersData *self) {
  return self->m_boxItems;
}

//  writes the data member int BoxWhiskersData::m_boxItems
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData10m_boxItems(
    BoxWhiskersData *self,
    int value) {
  self->m_boxItems = value;
}

//  reads the data member qreal BoxWhiskersData::m_maxX
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData6m_maxX(BoxWhiskersData *self) {
  return self->m_maxX;
}

//  writes the data member qreal BoxWhiskersData::m_maxX
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData6m_maxX(
    BoxWhiskersData *self,
    qreal value) {
  self->m_maxX = value;
}

//  reads the data member qreal BoxWhiskersData::m_minX
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData6m_minX(BoxWhiskersData *self) {
  return self->m_minX;
}

//  writes the data member qreal BoxWhiskersData::m_minX
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData6m_minX(
    BoxWhiskersData *self,
    qreal value) {
  self->m_minX = value;
}

//  reads the data member qreal BoxWhiskersData::m_maxY
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData6m_maxY(BoxWhiskersData *self) {
  return self->m_maxY;
}

//  writes the data member qreal BoxWhiskersData::m_maxY
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData6m_maxY(
    BoxWhiskersData *self,
    qreal value) {
  self->m_maxY = value;
}

//  reads the data member qreal BoxWhiskersData::m_minY
extern "C" Q_DECL_EXPORT
qreal ritual_get_15BoxWhiskersData6m_minY(BoxWhiskersData *self) {
  return self->m_minY;
}

//  writes the data member qreal BoxWhiskersData::m_minY
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData6m_minY(
    BoxWhiskersData *self,
    qreal value) {
  self->m_minY = value;
}

//  reads the data member int BoxWhiskersData::m_seriesIndex
extern "C" Q_DECL_EXPORT
int ritual_get_15BoxWhiskersData13m_seriesIndex(BoxWhiskersData *self) {
  return self->m_seriesIndex;
}

//  writes the data member int BoxWhiskersData::m_seriesIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData13m_seriesIndex(
    BoxWhiskersData *self,
    int value) {
  self->m_seriesIndex = value;
}

//  reads the data member int BoxWhiskersData::m_seriesCount
extern "C" Q_DECL_EXPORT
int ritual_get_15BoxWhiskersData13m_seriesCount(BoxWhiskersData *self) {
  return self->m_seriesCount;
}

//  writes the data member int BoxWhiskersData::m_seriesCount
extern "C" Q_DECL_EXPORT
void ritual_set_15BoxWhiskersData13m_seriesCount(
    BoxWhiskersData *self,
    int value) {
  self->m_seriesCount = value;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_boxplot_chart)

//  the QMetaType of BoxWhiskersData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BoxWhiskersData() {
  return new QMetaType(QMetaType::fromType<BoxWhiskersData>());
}

#endif  // QT_CONFIG(charts_boxplot_chart)
