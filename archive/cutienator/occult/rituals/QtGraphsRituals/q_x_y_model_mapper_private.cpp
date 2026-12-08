//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qxymodelmapper_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qxymodelmapper.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qxymodelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QAbstractItemModel>
#include <QtGraphs/QXYModelMapper>
#include <QtGraphs/QXYSeries>
#include <QtGraphs/private/qxymodelmapper_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 461, as _ZN21QXYModelMapperPrivateD1Ev
inline QXYModelMapperPrivate::~QXYModelMapperPrivate() {}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 459, as _ZN21QXYModelMapperPrivateC1Ev
inline QXYModelMapperPrivate::QXYModelMapperPrivate() {}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 637, as _ZN21QXYModelMapperPrivate16onModelRowsAddedE11QModelIndexxx
inline void QXYModelMapperPrivate::onModelRowsAdded(QModelIndex parent, qsizetype start, qsizetype end)
{
    Q_UNUSED(parent);
    if (m_modelSignalsBlock)
        return;

    blockSeriesSignals();
    if (m_orientation == Qt::Vertical) {
        insertData(start, end);
    } else if (start <= m_xSection || start <= m_ySection) {
        // if the changes affect the map - reinitialize the xy
        initializeXYFromModel();
    }
    blockSeriesSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 653, as _ZN21QXYModelMapperPrivate18onModelRowsRemovedE11QModelIndexxx
inline void QXYModelMapperPrivate::onModelRowsRemoved(QModelIndex parent, qsizetype start, qsizetype end)
{
    Q_UNUSED(parent);
    if (m_modelSignalsBlock)
        return;

    blockSeriesSignals();
    if (m_orientation == Qt::Vertical) {
        removeData(start, end);
    } else if (start <= m_xSection || start <= m_ySection) {
        // if the changes affect the map - reinitialize the xy
        initializeXYFromModel();
    }
    blockSeriesSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 669, as _ZN21QXYModelMapperPrivate19onModelColumnsAddedE11QModelIndexxx
inline void QXYModelMapperPrivate::onModelColumnsAdded(QModelIndex parent, qsizetype start, qsizetype end)
{
    Q_UNUSED(parent);
    if (m_modelSignalsBlock)
        return;

    blockSeriesSignals();
    if (m_orientation == Qt::Horizontal) {
        insertData(start, end);
    } else if (start <= m_xSection || start <= m_ySection) {
        // if the changes affect the map - reinitialize the xy
        initializeXYFromModel();
    }
    blockSeriesSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 685, as _ZN21QXYModelMapperPrivate21onModelColumnsRemovedE11QModelIndexxx
inline void QXYModelMapperPrivate::onModelColumnsRemoved(QModelIndex parent, qsizetype start, qsizetype end)
{
    Q_UNUSED(parent);
    if (m_modelSignalsBlock)
        return;

    blockSeriesSignals();
    if (m_orientation == Qt::Horizontal) {
        removeData(start, end);
    } else if (start <= m_xSection || start <= m_ySection) {
        // if the changes affect the map - reinitialize the xy
        initializeXYFromModel();
    }
    blockSeriesSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 701, as _ZN21QXYModelMapperPrivate20handleModelDestroyedEv
inline void QXYModelMapperPrivate::handleModelDestroyed()
{
    m_model = 0;
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 521, as _ZN21QXYModelMapperPrivate12onPointAddedEx
inline void QXYModelMapperPrivate::onPointAdded(qsizetype pointIndex)
{
    if (m_seriesSignalsBlock)
        return;

    if (m_count != -1)
        m_count += 1;

    blockModelSignals();
    if (m_orientation == Qt::Vertical)
        m_model->insertRows(int(pointIndex) + m_first, 1);
    else
        m_model->insertColumns(int(pointIndex) + m_first, 1);

    setValueToModel(xModelIndex(pointIndex), m_series->points().at(pointIndex).x());
    setValueToModel(yModelIndex(pointIndex), m_series->points().at(pointIndex).y());
    blockModelSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 540, as _ZN21QXYModelMapperPrivate14onPointRemovedEx
inline void QXYModelMapperPrivate::onPointRemoved(qsizetype pointIndex)
{
    if (m_seriesSignalsBlock)
        return;

    if (m_count != -1)
        m_count -= 1;

    blockModelSignals();
    if (m_orientation == Qt::Vertical)
        m_model->removeRow(int(pointIndex) + m_first);
    else
        m_model->removeColumn(int(pointIndex) + m_first);
    blockModelSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 556, as _ZN21QXYModelMapperPrivate15onPointsRemovedExx
inline void QXYModelMapperPrivate::onPointsRemoved(qsizetype pointIndex, qsizetype count)
{
    if (m_seriesSignalsBlock)
        return;

    m_count -= count;

    if (m_count < -1)
        m_count = -1;

    blockModelSignals();
    if (m_orientation == Qt::Vertical)
        m_model->removeRows(int(pointIndex) + m_first, int(count));
    else
        m_model->removeColumns(int(pointIndex) + m_first, int(count));
    blockModelSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 574, as _ZN21QXYModelMapperPrivate15onPointReplacedEx
inline void QXYModelMapperPrivate::onPointReplaced(qsizetype pointIndex)
{
    if (m_seriesSignalsBlock)
        return;

    blockModelSignals();
    setValueToModel(xModelIndex(pointIndex), m_series->points().at(pointIndex).x());
    setValueToModel(yModelIndex(pointIndex), m_series->points().at(pointIndex).y());
    blockModelSignals(false);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 585, as _ZN21QXYModelMapperPrivate21handleSeriesDestroyedEv
inline void QXYModelMapperPrivate::handleSeriesDestroyed()
{
    m_series = 0;
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 473, as _ZN21QXYModelMapperPrivate11xModelIndexEx
inline QModelIndex QXYModelMapperPrivate::xModelIndex(qsizetype xIndex)
{
    if (m_count != -1 && xIndex >= m_count)
        return QModelIndex(); // invalid
    if (m_orientation == Qt::Vertical)
        return m_model->index(int(xIndex) + m_first, m_xSection);
    else
        return m_model->index(m_xSection, int(xIndex) + m_first);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 483, as _ZN21QXYModelMapperPrivate11yModelIndexEx
inline QModelIndex QXYModelMapperPrivate::yModelIndex(qsizetype yIndex)
{
    if (m_count != -1 && yIndex >= m_count)
        return QModelIndex(); // invalid
    if (m_orientation == Qt::Vertical)
        return m_model->index(int(yIndex) + m_first, m_ySection);
    else
        return m_model->index(m_ySection, int(yIndex) + m_first);
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 463, as _ZN21QXYModelMapperPrivate17blockModelSignalsEb
inline void QXYModelMapperPrivate::blockModelSignals(bool block)
{
    m_modelSignalsBlock = block;
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 468, as _ZN21QXYModelMapperPrivate18blockSeriesSignalsEb
inline void QXYModelMapperPrivate::blockSeriesSignals(bool block)
{
    m_seriesSignalsBlock = block;
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 493, as _ZN21QXYModelMapperPrivate14valueFromModelE11QModelIndex
inline qreal QXYModelMapperPrivate::valueFromModel(QModelIndex index)
{
    QVariant value = m_model->data(index, Qt::DisplayRole);
    switch (value.metaType().id()) {
    case QMetaType::QDateTime:
        return value.toDateTime().toMSecsSinceEpoch();
    case QMetaType::QDate:
        return value.toDate().startOfDay().toMSecsSinceEpoch();
    default:
        return value.toReal();
    }
}

//  from ../qtgraphs/src/graphs2d/xychart/qxymodelmapper.cpp, line 506, as _ZN21QXYModelMapperPrivate15setValueToModelE11QModelIndexd
inline void QXYModelMapperPrivate::setValueToModel(QModelIndex index, qreal value)
{
    QVariant oldValue = m_model->data(index, Qt::DisplayRole);
    switch (oldValue.metaType().id()) {
    case QMetaType::QDateTime:
        m_model->setData(index, QDateTime::fromMSecsSinceEpoch(value));
        break;
    case QMetaType::QDate:
        m_model->setData(index, QDateTime::fromMSecsSinceEpoch(value).date());
        break;
    default:
        m_model->setData(index, value);
    }
}
//  -----------------------------------------------------------------------

//  A QXYModelMapperPrivate that Python can take functions over in. Every QXYModelMapperPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQXYModelMapperPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQXYModelMapperPrivate : public QXYModelMapperPrivate {
public:
  using QXYModelMapperPrivate::QXYModelMapperPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQXYModelMapperPrivateCall0 cuteCall = reinterpret_cast<CuteQXYModelMapperPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QXYModelMapper *QXYModelMapperPrivate::q_func()
extern "C" Q_DECL_EXPORT
QXYModelMapper *ritual_ZN21QXYModelMapperPrivate6q_funcEv(
    QXYModelMapperPrivate *self) {
  return self->q_func();
}

//  const QXYModelMapper *QXYModelMapperPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QXYModelMapper *ritual_ZNK21QXYModelMapperPrivate6q_funcEv(
    const QXYModelMapperPrivate *self) {
  return self->q_func();
}

//  QXYModelMapperPrivate::QXYModelMapperPrivate()
extern "C" Q_DECL_EXPORT
QXYModelMapperPrivate *ritual_ZN21QXYModelMapperPrivateC1Ev() {
  return new CuteQXYModelMapperPrivate();
}

//  QXYModelMapperPrivate::~QXYModelMapperPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivateD1Ev(QXYModelMapperPrivate *self) {
  delete self;
}

//  void QXYModelMapperPrivate::onModelRowsAdded(QModelIndex parent,
//      qsizetype start, qsizetype end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate16onModelRowsAddedE11QModelIndexxx(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    qsizetype start,
    qsizetype end) {
  self->onModelRowsAdded(*parent, start, end);
}

//  void QXYModelMapperPrivate::onModelRowsRemoved(QModelIndex parent,
//      qsizetype start, qsizetype end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate18onModelRowsRemovedE11QModelIndexxx(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    qsizetype start,
    qsizetype end) {
  self->onModelRowsRemoved(*parent, start, end);
}

//  void QXYModelMapperPrivate::onModelColumnsAdded(QModelIndex parent,
//      qsizetype start, qsizetype end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate19onModelColumnsAddedE11QModelIndexxx(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    qsizetype start,
    qsizetype end) {
  self->onModelColumnsAdded(*parent, start, end);
}

//  void QXYModelMapperPrivate::onModelColumnsRemoved(QModelIndex parent,
//      qsizetype start, qsizetype end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate21onModelColumnsRemovedE11QModelIndexxx(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    qsizetype start,
    qsizetype end) {
  self->onModelColumnsRemoved(*parent, start, end);
}

//  void QXYModelMapperPrivate::handleModelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate20handleModelDestroyedEv(
    QXYModelMapperPrivate *self) {
  self->handleModelDestroyed();
}

//  void QXYModelMapperPrivate::onPointAdded(qsizetype pointIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate12onPointAddedEx(
    QXYModelMapperPrivate *self,
    qsizetype pointIndex) {
  self->onPointAdded(pointIndex);
}

//  void QXYModelMapperPrivate::onPointRemoved(qsizetype pointIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate14onPointRemovedEx(
    QXYModelMapperPrivate *self,
    qsizetype pointIndex) {
  self->onPointRemoved(pointIndex);
}

//  void QXYModelMapperPrivate::onPointsRemoved(qsizetype pointIndex,
//      qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate15onPointsRemovedExx(
    QXYModelMapperPrivate *self,
    qsizetype pointIndex,
    qsizetype count) {
  self->onPointsRemoved(pointIndex, count);
}

//  void QXYModelMapperPrivate::onPointReplaced(qsizetype pointIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate15onPointReplacedEx(
    QXYModelMapperPrivate *self,
    qsizetype pointIndex) {
  self->onPointReplaced(pointIndex);
}

//  void QXYModelMapperPrivate::handleSeriesDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate21handleSeriesDestroyedEv(
    QXYModelMapperPrivate *self) {
  self->handleSeriesDestroyed();
}

//  QModelIndex QXYModelMapperPrivate::xModelIndex(qsizetype xIndex)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN21QXYModelMapperPrivate11xModelIndexEx(
    QXYModelMapperPrivate *self,
    qsizetype xIndex) {
  return new QModelIndex(self->xModelIndex(xIndex));
}

//  QModelIndex QXYModelMapperPrivate::yModelIndex(qsizetype yIndex)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN21QXYModelMapperPrivate11yModelIndexEx(
    QXYModelMapperPrivate *self,
    qsizetype yIndex) {
  return new QModelIndex(self->yModelIndex(yIndex));
}

//  void QXYModelMapperPrivate::blockModelSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate17blockModelSignalsEb(
    QXYModelMapperPrivate *self,
    bool block) {
  self->blockModelSignals(block);
}

//  void QXYModelMapperPrivate::blockSeriesSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate18blockSeriesSignalsEb(
    QXYModelMapperPrivate *self,
    bool block) {
  self->blockSeriesSignals(block);
}

//  qreal QXYModelMapperPrivate::valueFromModel(QModelIndex index)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN21QXYModelMapperPrivate14valueFromModelE11QModelIndex(
    QXYModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->valueFromModel(*index);
}

//  void QXYModelMapperPrivate::setValueToModel(QModelIndex index, qreal
//      value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate15setValueToModelE11QModelIndexd(
    QXYModelMapperPrivate *self,
    const QModelIndex *index,
    qreal value) {
  self->setValueToModel(*index, value);
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  reads the data member QXYSeries * QXYModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_get_21QXYModelMapperPrivate8m_series(
    QXYModelMapperPrivate *self) {
  return self->m_series;
}

//  writes the data member QXYSeries * QXYModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate8m_series(
    QXYModelMapperPrivate *self,
    QXYSeries *value) {
  self->m_series = value;
}

//  reads the data member QAbstractItemModel * QXYModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_get_21QXYModelMapperPrivate7m_model(
    QXYModelMapperPrivate *self) {
  return self->m_model;
}

//  writes the data member QAbstractItemModel *
//      QXYModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate7m_model(
    QXYModelMapperPrivate *self,
    QAbstractItemModel *value) {
  self->m_model = value;
}

//  reads the data member qsizetype QXYModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_21QXYModelMapperPrivate7m_first(
    QXYModelMapperPrivate *self) {
  return self->m_first;
}

//  writes the data member qsizetype QXYModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate7m_first(
    QXYModelMapperPrivate *self,
    qsizetype value) {
  self->m_first = value;
}

//  reads the data member qsizetype QXYModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_21QXYModelMapperPrivate7m_count(
    QXYModelMapperPrivate *self) {
  return self->m_count;
}

//  writes the data member qsizetype QXYModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate7m_count(
    QXYModelMapperPrivate *self,
    qsizetype value) {
  self->m_count = value;
}

//  reads the data member Qt::Orientation
//      QXYModelMapperPrivate::m_orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_21QXYModelMapperPrivate13m_orientation(
    QXYModelMapperPrivate *self) {
  return self->m_orientation;
}

//  writes the data member Qt::Orientation
//      QXYModelMapperPrivate::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate13m_orientation(
    QXYModelMapperPrivate *self,
    Qt::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member qsizetype QXYModelMapperPrivate::m_xSection
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_21QXYModelMapperPrivate10m_xSection(
    QXYModelMapperPrivate *self) {
  return self->m_xSection;
}

//  writes the data member qsizetype QXYModelMapperPrivate::m_xSection
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate10m_xSection(
    QXYModelMapperPrivate *self,
    qsizetype value) {
  self->m_xSection = value;
}

//  reads the data member qsizetype QXYModelMapperPrivate::m_ySection
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_21QXYModelMapperPrivate10m_ySection(
    QXYModelMapperPrivate *self) {
  return self->m_ySection;
}

//  writes the data member qsizetype QXYModelMapperPrivate::m_ySection
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate10m_ySection(
    QXYModelMapperPrivate *self,
    qsizetype value) {
  self->m_ySection = value;
}

//  reads the data member bool QXYModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_21QXYModelMapperPrivate20m_seriesSignalsBlock(
    QXYModelMapperPrivate *self) {
  return self->m_seriesSignalsBlock;
}

//  writes the data member bool QXYModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate20m_seriesSignalsBlock(
    QXYModelMapperPrivate *self,
    bool value) {
  self->m_seriesSignalsBlock = value;
}

//  reads the data member bool QXYModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_21QXYModelMapperPrivate19m_modelSignalsBlock(
    QXYModelMapperPrivate *self) {
  return self->m_modelSignalsBlock;
}

//  writes the data member bool QXYModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate19m_modelSignalsBlock(
    QXYModelMapperPrivate *self,
    bool value) {
  self->m_modelSignalsBlock = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  a Python function taken by a CuteQXYModelMapperPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QXYModelMapperPrivate(
    QXYModelMapperPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQXYModelMapperPrivate *>(self)->take(key, call);
}

//  the QMetaType of QXYModelMapperPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXYModelMapperPrivate() {
  return new QMetaType(QMetaType::fromType<QXYModelMapperPrivate>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
