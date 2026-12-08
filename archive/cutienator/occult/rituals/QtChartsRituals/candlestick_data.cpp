//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/candlestickdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/candlestickdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  CandlestickData::CandlestickData()
extern "C" Q_DECL_EXPORT
CandlestickData *ritual_ZN15CandlestickDataC1Ev() {
  return new CandlestickData();
}

//  CandlestickData::~CandlestickData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15CandlestickDataD1Ev(CandlestickData *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  CandlestickData::CandlestickData(const CandlestickData &other)
extern "C" Q_DECL_EXPORT
CandlestickData *ritual_ZN15CandlestickDataC1ERKS_(
    const CandlestickData *other) {
  return new CandlestickData(*other);
}

//  reads the data member qreal CandlestickData::m_timestamp
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData11m_timestamp(CandlestickData *self) {
  return self->m_timestamp;
}

//  writes the data member qreal CandlestickData::m_timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData11m_timestamp(
    CandlestickData *self,
    qreal value) {
  self->m_timestamp = value;
}

//  reads the data member qreal CandlestickData::m_open
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData6m_open(CandlestickData *self) {
  return self->m_open;
}

//  writes the data member qreal CandlestickData::m_open
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData6m_open(
    CandlestickData *self,
    qreal value) {
  self->m_open = value;
}

//  reads the data member qreal CandlestickData::m_high
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData6m_high(CandlestickData *self) {
  return self->m_high;
}

//  writes the data member qreal CandlestickData::m_high
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData6m_high(
    CandlestickData *self,
    qreal value) {
  self->m_high = value;
}

//  reads the data member qreal CandlestickData::m_low
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData5m_low(CandlestickData *self) {
  return self->m_low;
}

//  writes the data member qreal CandlestickData::m_low
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData5m_low(CandlestickData *self, qreal value) {
  self->m_low = value;
}

//  reads the data member qreal CandlestickData::m_close
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData7m_close(CandlestickData *self) {
  return self->m_close;
}

//  writes the data member qreal CandlestickData::m_close
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData7m_close(
    CandlestickData *self,
    qreal value) {
  self->m_close = value;
}

//  reads the data member int CandlestickData::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_15CandlestickData7m_index(CandlestickData *self) {
  return self->m_index;
}

//  writes the data member int CandlestickData::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData7m_index(CandlestickData *self, int value) {
  self->m_index = value;
}

//  reads the data member qreal CandlestickData::m_maxX
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData6m_maxX(CandlestickData *self) {
  return self->m_maxX;
}

//  writes the data member qreal CandlestickData::m_maxX
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData6m_maxX(
    CandlestickData *self,
    qreal value) {
  self->m_maxX = value;
}

//  reads the data member qreal CandlestickData::m_minX
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData6m_minX(CandlestickData *self) {
  return self->m_minX;
}

//  writes the data member qreal CandlestickData::m_minX
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData6m_minX(
    CandlestickData *self,
    qreal value) {
  self->m_minX = value;
}

//  reads the data member qreal CandlestickData::m_maxY
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData6m_maxY(CandlestickData *self) {
  return self->m_maxY;
}

//  writes the data member qreal CandlestickData::m_maxY
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData6m_maxY(
    CandlestickData *self,
    qreal value) {
  self->m_maxY = value;
}

//  reads the data member qreal CandlestickData::m_minY
extern "C" Q_DECL_EXPORT
qreal ritual_get_15CandlestickData6m_minY(CandlestickData *self) {
  return self->m_minY;
}

//  writes the data member qreal CandlestickData::m_minY
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData6m_minY(
    CandlestickData *self,
    qreal value) {
  self->m_minY = value;
}

//  reads the data member QCandlestickSeries * CandlestickData::m_series
extern "C" Q_DECL_EXPORT
QCandlestickSeries *ritual_get_15CandlestickData8m_series(
    CandlestickData *self) {
  return self->m_series;
}

//  writes the data member QCandlestickSeries * CandlestickData::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData8m_series(
    CandlestickData *self,
    QCandlestickSeries *value) {
  self->m_series = value;
}

//  reads the data member int CandlestickData::m_seriesIndex
extern "C" Q_DECL_EXPORT
int ritual_get_15CandlestickData13m_seriesIndex(CandlestickData *self) {
  return self->m_seriesIndex;
}

//  writes the data member int CandlestickData::m_seriesIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData13m_seriesIndex(
    CandlestickData *self,
    int value) {
  self->m_seriesIndex = value;
}

//  reads the data member int CandlestickData::m_seriesCount
extern "C" Q_DECL_EXPORT
int ritual_get_15CandlestickData13m_seriesCount(CandlestickData *self) {
  return self->m_seriesCount;
}

//  writes the data member int CandlestickData::m_seriesCount
extern "C" Q_DECL_EXPORT
void ritual_set_15CandlestickData13m_seriesCount(
    CandlestickData *self,
    int value) {
  self->m_seriesCount = value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_candlestick_chart)

//  the QMetaType of CandlestickData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CandlestickData() {
  return new QMetaType(QMetaType::fromType<CandlestickData>());
}

#endif  // QT_CONFIG(charts_candlestick_chart)
