//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qcandlestickmodelmapper_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickmodelmapper.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qcandlestickmodelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickset.h>
#endif
#include <QtCore/qlist.h>

//  const QMetaObject *QCandlestickModelMapperPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK30QCandlestickModelMapperPrivate10metaObjectEv(
    const QCandlestickModelMapperPrivate *self) {
  return self->metaObject();
}

//  void *QCandlestickModelMapperPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN30QCandlestickModelMapperPrivate11qt_metacastEPKc(
    QCandlestickModelMapperPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCandlestickModelMapperPrivate::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN30QCandlestickModelMapperPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCandlestickModelMapperPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCandlestickModelMapperPrivate::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN30QCandlestickModelMapperPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCandlestickModelMapperPrivate::tr(s, c, n));
}

//  QCandlestickModelMapperPrivate::QCandlestickModelMapperPrivate(QCandlesti
//      ckModelMapper *q)
extern "C" Q_DECL_EXPORT
QCandlestickModelMapperPrivate *ritual_ZN30QCandlestickModelMapperPrivateC1EP23QCandlestickModelMapper(
    QCandlestickModelMapper *q) {
  return new QCandlestickModelMapperPrivate(q);
}

//  void QCandlestickModelMapperPrivate::timestampChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate16timestampChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->timestampChanged();
}

//  void QCandlestickModelMapperPrivate::openChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate11openChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->openChanged();
}

//  void QCandlestickModelMapperPrivate::highChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate11highChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->highChanged();
}

//  void QCandlestickModelMapperPrivate::lowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate10lowChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->lowChanged();
}

//  void QCandlestickModelMapperPrivate::closeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate12closeChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->closeChanged();
}

//  void QCandlestickModelMapperPrivate::firstSetSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate22firstSetSectionChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->firstSetSectionChanged();
}

//  void QCandlestickModelMapperPrivate::lastSetSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate21lastSetSectionChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->lastSetSectionChanged();
}

//  void QCandlestickModelMapperPrivate::initializeCandlestickFromModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate30initializeCandlestickFromModelEv(
    QCandlestickModelMapperPrivate *self) {
  self->initializeCandlestickFromModel();
}

//  void QCandlestickModelMapperPrivate::modelDataUpdated(QModelIndex
//      topLeft, QModelIndex bottomRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate16modelDataUpdatedE11QModelIndexS0_(
    QCandlestickModelMapperPrivate *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight) {
  self->modelDataUpdated(*topLeft, *bottomRight);
}

//  void
//      QCandlestickModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientatio
//      n orientation, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate22modelHeaderDataUpdatedEN2Qt11OrientationEii(
    QCandlestickModelMapperPrivate *self,
    Qt::Orientation orientation,
    int first,
    int last) {
  self->modelHeaderDataUpdated(orientation, first, last);
}

//  void QCandlestickModelMapperPrivate::modelRowsInserted(QModelIndex
//      parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate17modelRowsInsertedE11QModelIndexii(
    QCandlestickModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsInserted(*parent, start, end);
}

//  void QCandlestickModelMapperPrivate::modelRowsRemoved(QModelIndex parent,
//      int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate16modelRowsRemovedE11QModelIndexii(
    QCandlestickModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsRemoved(*parent, start, end);
}

//  void QCandlestickModelMapperPrivate::modelColumnsInserted(QModelIndex
//      parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate20modelColumnsInsertedE11QModelIndexii(
    QCandlestickModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsInserted(*parent, start, end);
}

//  void QCandlestickModelMapperPrivate::modelColumnsRemoved(QModelIndex
//      parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate19modelColumnsRemovedE11QModelIndexii(
    QCandlestickModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsRemoved(*parent, start, end);
}

//  void QCandlestickModelMapperPrivate::modelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate14modelDestroyedEv(
    QCandlestickModelMapperPrivate *self) {
  self->modelDestroyed();
}

//  void QCandlestickModelMapperPrivate::candlestickSetsAdded(const
//      QList<QCandlestickSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate20candlestickSetsAddedERK5QListIP15QCandlestickSetE(
    QCandlestickModelMapperPrivate *self,
    const QList<QCandlestickSet *> *sets) {
  self->candlestickSetsAdded(*sets);
}

//  void QCandlestickModelMapperPrivate::candlestickSetsRemoved(const
//      QList<QCandlestickSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate22candlestickSetsRemovedERK5QListIP15QCandlestickSetE(
    QCandlestickModelMapperPrivate *self,
    const QList<QCandlestickSet *> *sets) {
  self->candlestickSetsRemoved(*sets);
}

//  void QCandlestickModelMapperPrivate::candlestickSetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate21candlestickSetChangedEv(
    QCandlestickModelMapperPrivate *self) {
  self->candlestickSetChanged();
}

//  void QCandlestickModelMapperPrivate::seriesDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate15seriesDestroyedEv(
    QCandlestickModelMapperPrivate *self) {
  self->seriesDestroyed();
}

//  QCandlestickSet
//      *QCandlestickModelMapperPrivate::candlestickSet(QModelIndex index)
extern "C" Q_DECL_EXPORT
QCandlestickSet *ritual_ZN30QCandlestickModelMapperPrivate14candlestickSetE11QModelIndex(
    QCandlestickModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->candlestickSet(*index);
}

//  QModelIndex QCandlestickModelMapperPrivate::candlestickModelIndex(int
//      section, int pos)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN30QCandlestickModelMapperPrivate21candlestickModelIndexEii(
    QCandlestickModelMapperPrivate *self,
    int section,
    int pos) {
  return new QModelIndex(self->candlestickModelIndex(section, pos));
}

//  void QCandlestickModelMapperPrivate::insertData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate10insertDataEii(
    QCandlestickModelMapperPrivate *self,
    int start,
    int end) {
  self->insertData(start, end);
}

//  void QCandlestickModelMapperPrivate::removeData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate10removeDataEii(
    QCandlestickModelMapperPrivate *self,
    int start,
    int end) {
  self->removeData(start, end);
}

//  void QCandlestickModelMapperPrivate::blockModelSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate17blockModelSignalsEb(
    QCandlestickModelMapperPrivate *self,
    bool block) {
  self->blockModelSignals(block);
}

//  void QCandlestickModelMapperPrivate::blockSeriesSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCandlestickModelMapperPrivate18blockSeriesSignalsEb(
    QCandlestickModelMapperPrivate *self,
    bool block) {
  self->blockSeriesSignals(block);
}

//  QCandlestickModelMapper *QCandlestickModelMapperPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCandlestickModelMapper *ritual_ZN30QCandlestickModelMapperPrivate6q_funcEv(
    QCandlestickModelMapperPrivate *self) {
  return self->q_func();
}

//  const QCandlestickModelMapper *QCandlestickModelMapperPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QCandlestickModelMapper *ritual_ZNK30QCandlestickModelMapperPrivate6q_funcEv(
    const QCandlestickModelMapperPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  reads the data member QAbstractItemModel *
//      QCandlestickModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_get_30QCandlestickModelMapperPrivate7m_model(
    QCandlestickModelMapperPrivate *self) {
  return self->m_model;
}

//  writes the data member QAbstractItemModel *
//      QCandlestickModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate7m_model(
    QCandlestickModelMapperPrivate *self,
    QAbstractItemModel *value) {
  self->m_model = value;
}

//  reads the data member QCandlestickSeries *
//      QCandlestickModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
QCandlestickSeries *ritual_get_30QCandlestickModelMapperPrivate8m_series(
    QCandlestickModelMapperPrivate *self) {
  return self->m_series;
}

//  writes the data member QCandlestickSeries *
//      QCandlestickModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate8m_series(
    QCandlestickModelMapperPrivate *self,
    QCandlestickSeries *value) {
  self->m_series = value;
}

//  reads the data member int QCandlestickModelMapperPrivate::m_timestamp
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate11m_timestamp(
    QCandlestickModelMapperPrivate *self) {
  return self->m_timestamp;
}

//  writes the data member int QCandlestickModelMapperPrivate::m_timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate11m_timestamp(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_timestamp = value;
}

//  reads the data member int QCandlestickModelMapperPrivate::m_open
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate6m_open(
    QCandlestickModelMapperPrivate *self) {
  return self->m_open;
}

//  writes the data member int QCandlestickModelMapperPrivate::m_open
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate6m_open(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_open = value;
}

//  reads the data member int QCandlestickModelMapperPrivate::m_high
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate6m_high(
    QCandlestickModelMapperPrivate *self) {
  return self->m_high;
}

//  writes the data member int QCandlestickModelMapperPrivate::m_high
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate6m_high(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_high = value;
}

//  reads the data member int QCandlestickModelMapperPrivate::m_low
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate5m_low(
    QCandlestickModelMapperPrivate *self) {
  return self->m_low;
}

//  writes the data member int QCandlestickModelMapperPrivate::m_low
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate5m_low(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_low = value;
}

//  reads the data member int QCandlestickModelMapperPrivate::m_close
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate7m_close(
    QCandlestickModelMapperPrivate *self) {
  return self->m_close;
}

//  writes the data member int QCandlestickModelMapperPrivate::m_close
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate7m_close(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_close = value;
}

//  reads the data member int
//      QCandlestickModelMapperPrivate::m_firstSetSection
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate17m_firstSetSection(
    QCandlestickModelMapperPrivate *self) {
  return self->m_firstSetSection;
}

//  writes the data member int
//      QCandlestickModelMapperPrivate::m_firstSetSection
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate17m_firstSetSection(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_firstSetSection = value;
}

//  reads the data member int
//      QCandlestickModelMapperPrivate::m_lastSetSection
extern "C" Q_DECL_EXPORT
int ritual_get_30QCandlestickModelMapperPrivate16m_lastSetSection(
    QCandlestickModelMapperPrivate *self) {
  return self->m_lastSetSection;
}

//  writes the data member int
//      QCandlestickModelMapperPrivate::m_lastSetSection
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate16m_lastSetSection(
    QCandlestickModelMapperPrivate *self,
    int value) {
  self->m_lastSetSection = value;
}

//  reads the data member QList<QCandlestickSet *>
//      QCandlestickModelMapperPrivate::m_sets
extern "C" Q_DECL_EXPORT
QList<QCandlestickSet *> *ritual_get_30QCandlestickModelMapperPrivate6m_sets(
    QCandlestickModelMapperPrivate *self) {
  return &self->m_sets;
}

//  writes the data member QList<QCandlestickSet *>
//      QCandlestickModelMapperPrivate::m_sets
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate6m_sets(
    QCandlestickModelMapperPrivate *self,
    const QList<QCandlestickSet *> *value) {
  self->m_sets = *value;
}

//  reads the data member bool
//      QCandlestickModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_30QCandlestickModelMapperPrivate19m_modelSignalsBlock(
    QCandlestickModelMapperPrivate *self) {
  return self->m_modelSignalsBlock;
}

//  writes the data member bool
//      QCandlestickModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate19m_modelSignalsBlock(
    QCandlestickModelMapperPrivate *self,
    bool value) {
  self->m_modelSignalsBlock = value;
}

//  reads the data member bool
//      QCandlestickModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_30QCandlestickModelMapperPrivate20m_seriesSignalsBlock(
    QCandlestickModelMapperPrivate *self) {
  return self->m_seriesSignalsBlock;
}

//  writes the data member bool
//      QCandlestickModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate20m_seriesSignalsBlock(
    QCandlestickModelMapperPrivate *self,
    bool value) {
  self->m_seriesSignalsBlock = value;
}

//  reads the data member QCandlestickModelMapper *
//      QCandlestickModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QCandlestickModelMapper *ritual_get_30QCandlestickModelMapperPrivate5q_ptr(
    QCandlestickModelMapperPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QCandlestickModelMapper *
//      QCandlestickModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_30QCandlestickModelMapperPrivate5q_ptr(
    QCandlestickModelMapperPrivate *self,
    QCandlestickModelMapper *value) {
  self->q_ptr = value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)
