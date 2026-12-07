//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qbarmodelmapper_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qbarmodelmapper.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qbarmodelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QAbstractItemModel>
#include <QtGraphs/QBarModelMapper>
#include <QtGraphs/QBarSeries>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtGraphs/private/qbarmodelmapper_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 467, as _ZN22QBarModelMapperPrivateD1Ev
inline QBarModelMapperPrivate::~QBarModelMapperPrivate() {}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 465, as _ZN22QBarModelMapperPrivateC1Ev
inline QBarModelMapperPrivate::QBarModelMapperPrivate() {}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 469, as _ZN22QBarModelMapperPrivate13barModelIndexExx
inline QModelIndex QBarModelMapperPrivate::barModelIndex(qsizetype barSection, qsizetype posInBar)
{
    if (m_count != -1 && posInBar >= m_count)
        return QModelIndex(); // invalid

    if (barSection < m_firstBarSetSection || barSection > m_lastBarSetSection)
        return QModelIndex(); // invalid

    if (m_orientation == Qt::Vertical)
        return m_model->index(int(posInBar) + m_first, int(barSection));
    else
        return m_model->index(int(barSection), int(posInBar) + m_first);
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 483, as _ZN22QBarModelMapperPrivate18blockSeriesSignalsEb
inline void QBarModelMapperPrivate::blockSeriesSignals(const bool block)
{
    m_seriesSignalsBlock = block;
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 488, as _ZN22QBarModelMapperPrivate17blockModelSignalsEb
inline void QBarModelMapperPrivate::blockModelSignals(const bool block)
{
    m_modelSignalsBlock = block;
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 493, as _ZN22QBarModelMapperPrivate6barSetE11QModelIndex
inline QBarSet *QBarModelMapperPrivate::barSet(QModelIndex index)
{
    if (!index.isValid())
        return 0;

    if (m_orientation == Qt::Vertical && index.column() >= m_firstBarSetSection
        && index.column() <= m_lastBarSetSection) {
        if (index.row() >= m_first && (m_count == -1 || index.row() < m_first + m_count))
            return m_series->barSets().at(index.column() - m_firstBarSetSection);

    } else if (m_orientation == Qt::Horizontal && index.row() >= m_firstBarSetSection
               && index.row() <= m_lastBarSetSection) {
        if (index.column() >= m_first && (m_count == -1 || index.column() < m_first + m_count))
            return m_series->barSets().at(index.row() - m_firstBarSetSection);
    }
    return 0; // This part of model has not been mapped to any slice
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 571, as _ZN22QBarModelMapperPrivate12modelUpdatedE11QModelIndexS0_
inline void QBarModelMapperPrivate::modelUpdated(QModelIndex topLeft, QModelIndex bottomRight)
{
    if (m_model == nullptr || m_series == nullptr)
        return;

    if (m_modelSignalsBlock)
        return;

    blockSeriesSignals();
    QModelIndex index;
    for (int row = topLeft.row(); row <= bottomRight.row(); row++) {
        for (int column = topLeft.column(); column <= bottomRight.column(); column++) {
            index = topLeft.sibling(row, column);
            QBarSet *bar = barSet(index);
            if (bar) {
                if (m_orientation == Qt::Vertical)
                    bar->replace(row - m_first, m_model->data(index).toReal());
                else
                    bar->replace(column - m_first, m_model->data(index).toReal());
            }
        }
    }
    blockSeriesSignals(false);
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 596, as _ZN22QBarModelMapperPrivate22modelHeaderDataUpdatedEN2Qt11OrientationExx
inline void QBarModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation orientation, qsizetype first, qsizetype last)
{
    if (m_model == nullptr || m_series == nullptr)
        return;

    if (m_modelSignalsBlock)
        return;

    blockSeriesSignals();
    if (orientation != m_orientation) {
        for (int section = first; section <= last; section++) {
            if (section >= m_firstBarSetSection && section <= m_lastBarSetSection) {
                QBarSet *bar = m_series->barSets().at(section - m_firstBarSetSection);
                if (bar)
                    bar->setLabel(m_model->headerData(section, orientation).toString());
            }
        }
    }
    blockSeriesSignals(false);
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 681, as _ZN22QBarModelMapperPrivate20handleModelDestroyedEv
inline void QBarModelMapperPrivate::handleModelDestroyed()
{
    m_model = nullptr;
}

//  from ../qtgraphs/src/graphs2d/barchart/qbarmodelmapper.cpp, line 839, as _ZN22QBarModelMapperPrivate21handleSeriesDestroyedEv
inline void QBarModelMapperPrivate::handleSeriesDestroyed()
{
    m_series = nullptr;
}
//  -----------------------------------------------------------------------

//  A QBarModelMapperPrivate that Python can take functions over in. Every QBarModelMapperPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQBarModelMapperPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQBarModelMapperPrivate : public QBarModelMapperPrivate {
public:
  using QBarModelMapperPrivate::QBarModelMapperPrivate;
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
      CuteQBarModelMapperPrivateCall0 cuteCall = reinterpret_cast<CuteQBarModelMapperPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QBarModelMapper *QBarModelMapperPrivate::q_func()
extern "C" Q_DECL_EXPORT
QBarModelMapper *ritual_ZN22QBarModelMapperPrivate6q_funcEv(
    QBarModelMapperPrivate *self) {
  return self->q_func();
}

//  const QBarModelMapper *QBarModelMapperPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QBarModelMapper *ritual_ZNK22QBarModelMapperPrivate6q_funcEv(
    const QBarModelMapperPrivate *self) {
  return self->q_func();
}

//  QBarModelMapperPrivate::QBarModelMapperPrivate()
extern "C" Q_DECL_EXPORT
QBarModelMapperPrivate *ritual_ZN22QBarModelMapperPrivateC1Ev() {
  return new CuteQBarModelMapperPrivate();
}

//  QBarModelMapperPrivate::~QBarModelMapperPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivateD1Ev(QBarModelMapperPrivate *self) {
  delete self;
}

//  QModelIndex QBarModelMapperPrivate::barModelIndex(qsizetype barSection,
//      qsizetype posInBar)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN22QBarModelMapperPrivate13barModelIndexExx(
    QBarModelMapperPrivate *self,
    qsizetype barSection,
    qsizetype posInBar) {
  return new QModelIndex(self->barModelIndex(barSection, posInBar));
}

//  void QBarModelMapperPrivate::blockSeriesSignals(const bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate18blockSeriesSignalsEb(
    QBarModelMapperPrivate *self,
    bool block) {
  self->blockSeriesSignals(block);
}

//  void QBarModelMapperPrivate::blockModelSignals(const bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate17blockModelSignalsEb(
    QBarModelMapperPrivate *self,
    bool block) {
  self->blockModelSignals(block);
}

//  QBarSet *QBarModelMapperPrivate::barSet(QModelIndex index)
extern "C" Q_DECL_EXPORT
QBarSet *ritual_ZN22QBarModelMapperPrivate6barSetE11QModelIndex(
    QBarModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->barSet(*index);
}

//  void QBarModelMapperPrivate::modelUpdated(QModelIndex topLeft,
//      QModelIndex bottomRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate12modelUpdatedE11QModelIndexS0_(
    QBarModelMapperPrivate *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight) {
  self->modelUpdated(*topLeft, *bottomRight);
}

//  void QBarModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation
//      orientation, qsizetype first, qsizetype last)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate22modelHeaderDataUpdatedEN2Qt11OrientationExx(
    QBarModelMapperPrivate *self,
    Qt::Orientation orientation,
    qsizetype first,
    qsizetype last) {
  self->modelHeaderDataUpdated(orientation, first, last);
}

//  void QBarModelMapperPrivate::handleModelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate20handleModelDestroyedEv(
    QBarModelMapperPrivate *self) {
  self->handleModelDestroyed();
}

//  void QBarModelMapperPrivate::handleSeriesDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate21handleSeriesDestroyedEv(
    QBarModelMapperPrivate *self) {
  self->handleSeriesDestroyed();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
#include <QtGraphs/qbarset.h>
#include <QtCore/qlist.h>

//  reads the data member QAbstractItemModel *
//      QBarModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_get_22QBarModelMapperPrivate7m_model(
    QBarModelMapperPrivate *self) {
  return self->m_model;
}

//  writes the data member QAbstractItemModel *
//      QBarModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate7m_model(
    QBarModelMapperPrivate *self,
    QAbstractItemModel *value) {
  self->m_model = value;
}

//  reads the data member QBarSeries * QBarModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
QBarSeries *ritual_get_22QBarModelMapperPrivate8m_series(
    QBarModelMapperPrivate *self) {
  return self->m_series;
}

//  writes the data member QBarSeries * QBarModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate8m_series(
    QBarModelMapperPrivate *self,
    QBarSeries *value) {
  self->m_series = value;
}

//  reads the data member QList<QBarSet *> QBarModelMapperPrivate::m_barSets
extern "C" Q_DECL_EXPORT
QList<QBarSet *> *ritual_get_22QBarModelMapperPrivate9m_barSets(
    QBarModelMapperPrivate *self) {
  return &self->m_barSets;
}

//  writes the data member QList<QBarSet *> QBarModelMapperPrivate::m_barSets
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate9m_barSets(
    QBarModelMapperPrivate *self,
    const QList<QBarSet *> *value) {
  self->m_barSets = *value;
}

//  reads the data member qsizetype
//      QBarModelMapperPrivate::m_firstBarSetSection
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_22QBarModelMapperPrivate20m_firstBarSetSection(
    QBarModelMapperPrivate *self) {
  return self->m_firstBarSetSection;
}

//  writes the data member qsizetype
//      QBarModelMapperPrivate::m_firstBarSetSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate20m_firstBarSetSection(
    QBarModelMapperPrivate *self,
    qsizetype value) {
  self->m_firstBarSetSection = value;
}

//  reads the data member qsizetype
//      QBarModelMapperPrivate::m_lastBarSetSection
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_22QBarModelMapperPrivate19m_lastBarSetSection(
    QBarModelMapperPrivate *self) {
  return self->m_lastBarSetSection;
}

//  writes the data member qsizetype
//      QBarModelMapperPrivate::m_lastBarSetSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate19m_lastBarSetSection(
    QBarModelMapperPrivate *self,
    qsizetype value) {
  self->m_lastBarSetSection = value;
}

//  reads the data member qsizetype QBarModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_22QBarModelMapperPrivate7m_count(
    QBarModelMapperPrivate *self) {
  return self->m_count;
}

//  writes the data member qsizetype QBarModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate7m_count(
    QBarModelMapperPrivate *self,
    qsizetype value) {
  self->m_count = value;
}

//  reads the data member qsizetype QBarModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_22QBarModelMapperPrivate7m_first(
    QBarModelMapperPrivate *self) {
  return self->m_first;
}

//  writes the data member qsizetype QBarModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate7m_first(
    QBarModelMapperPrivate *self,
    qsizetype value) {
  self->m_first = value;
}

//  reads the data member Qt::Orientation
//      QBarModelMapperPrivate::m_orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_22QBarModelMapperPrivate13m_orientation(
    QBarModelMapperPrivate *self) {
  return self->m_orientation;
}

//  writes the data member Qt::Orientation
//      QBarModelMapperPrivate::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate13m_orientation(
    QBarModelMapperPrivate *self,
    Qt::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member bool QBarModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_22QBarModelMapperPrivate20m_seriesSignalsBlock(
    QBarModelMapperPrivate *self) {
  return self->m_seriesSignalsBlock;
}

//  writes the data member bool QBarModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate20m_seriesSignalsBlock(
    QBarModelMapperPrivate *self,
    bool value) {
  self->m_seriesSignalsBlock = value;
}

//  reads the data member bool QBarModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_22QBarModelMapperPrivate19m_modelSignalsBlock(
    QBarModelMapperPrivate *self) {
  return self->m_modelSignalsBlock;
}

//  writes the data member bool QBarModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate19m_modelSignalsBlock(
    QBarModelMapperPrivate *self,
    bool value) {
  self->m_modelSignalsBlock = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  a Python function taken by a CuteQBarModelMapperPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBarModelMapperPrivate(
    QBarModelMapperPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBarModelMapperPrivate *>(self)->take(key, call);
}

//  the QMetaType of QBarModelMapperPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBarModelMapperPrivate() {
  return new QMetaType(QMetaType::fromType<QBarModelMapperPrivate>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
