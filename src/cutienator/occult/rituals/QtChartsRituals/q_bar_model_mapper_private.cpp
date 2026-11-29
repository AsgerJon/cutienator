//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qbarmodelmapper_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/qbarmodelmapper.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qbarmodelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/qbarset.h>
#endif
#include <QtCore/qlist.h>

//  const QMetaObject *QBarModelMapperPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QBarModelMapperPrivate10metaObjectEv(
    const QBarModelMapperPrivate *self) {
  return self->metaObject();
}

//  void *QBarModelMapperPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QBarModelMapperPrivate11qt_metacastEPKc(
    QBarModelMapperPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBarModelMapperPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QBarModelMapperPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QBarModelMapperPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBarModelMapperPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QBarModelMapperPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBarModelMapperPrivate::tr(s, c, n));
}

//  QBarModelMapperPrivate::QBarModelMapperPrivate(QBarModelMapper *q)
extern "C" Q_DECL_EXPORT
QBarModelMapperPrivate *ritual_ZN22QBarModelMapperPrivateC1EP15QBarModelMapper(
    QBarModelMapper *q) {
  return new QBarModelMapperPrivate(q);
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
//      orientation, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate22modelHeaderDataUpdatedEN2Qt11OrientationEii(
    QBarModelMapperPrivate *self,
    Qt::Orientation orientation,
    int first,
    int last) {
  self->modelHeaderDataUpdated(orientation, first, last);
}

//  void QBarModelMapperPrivate::modelRowsAdded(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate14modelRowsAddedE11QModelIndexii(
    QBarModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsAdded(*parent, start, end);
}

//  void QBarModelMapperPrivate::modelRowsRemoved(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate16modelRowsRemovedE11QModelIndexii(
    QBarModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsRemoved(*parent, start, end);
}

//  void QBarModelMapperPrivate::modelColumnsAdded(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate17modelColumnsAddedE11QModelIndexii(
    QBarModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsAdded(*parent, start, end);
}

//  void QBarModelMapperPrivate::modelColumnsRemoved(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate19modelColumnsRemovedE11QModelIndexii(
    QBarModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsRemoved(*parent, start, end);
}

//  void QBarModelMapperPrivate::handleModelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate20handleModelDestroyedEv(
    QBarModelMapperPrivate *self) {
  self->handleModelDestroyed();
}

//  void QBarModelMapperPrivate::barSetsAdded(const QList<QBarSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate12barSetsAddedERK5QListIP7QBarSetE(
    QBarModelMapperPrivate *self,
    const QList<QBarSet *> *sets) {
  self->barSetsAdded(*sets);
}

//  void QBarModelMapperPrivate::barSetsRemoved(const QList<QBarSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate14barSetsRemovedERK5QListIP7QBarSetE(
    QBarModelMapperPrivate *self,
    const QList<QBarSet *> *sets) {
  self->barSetsRemoved(*sets);
}

//  void QBarModelMapperPrivate::valuesAdded(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate11valuesAddedEii(
    QBarModelMapperPrivate *self,
    int index,
    int count) {
  self->valuesAdded(index, count);
}

//  void QBarModelMapperPrivate::valuesRemoved(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate13valuesRemovedEii(
    QBarModelMapperPrivate *self,
    int index,
    int count) {
  self->valuesRemoved(index, count);
}

//  void QBarModelMapperPrivate::barLabelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate15barLabelChangedEv(
    QBarModelMapperPrivate *self) {
  self->barLabelChanged();
}

//  void QBarModelMapperPrivate::barValueChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate15barValueChangedEi(
    QBarModelMapperPrivate *self,
    int index) {
  self->barValueChanged(index);
}

//  void QBarModelMapperPrivate::handleSeriesDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate21handleSeriesDestroyedEv(
    QBarModelMapperPrivate *self) {
  self->handleSeriesDestroyed();
}

//  void QBarModelMapperPrivate::initializeBarFromModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate22initializeBarFromModelEv(
    QBarModelMapperPrivate *self) {
  self->initializeBarFromModel();
}

//  QBarSet *QBarModelMapperPrivate::barSet(QModelIndex index)
extern "C" Q_DECL_EXPORT
QBarSet *ritual_ZN22QBarModelMapperPrivate6barSetE11QModelIndex(
    QBarModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->barSet(*index);
}

//  QModelIndex QBarModelMapperPrivate::barModelIndex(int barSection, int
//      posInBar)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN22QBarModelMapperPrivate13barModelIndexEii(
    QBarModelMapperPrivate *self,
    int barSection,
    int posInBar) {
  return new QModelIndex(self->barModelIndex(barSection, posInBar));
}

//  void QBarModelMapperPrivate::insertData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate10insertDataEii(
    QBarModelMapperPrivate *self,
    int start,
    int end) {
  self->insertData(start, end);
}

//  void QBarModelMapperPrivate::removeData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate10removeDataEii(
    QBarModelMapperPrivate *self,
    int start,
    int end) {
  self->removeData(start, end);
}

//  void QBarModelMapperPrivate::blockModelSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate17blockModelSignalsEb(
    QBarModelMapperPrivate *self,
    bool block) {
  self->blockModelSignals(block);
}

//  void QBarModelMapperPrivate::blockSeriesSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QBarModelMapperPrivate18blockSeriesSignalsEb(
    QBarModelMapperPrivate *self,
    bool block) {
  self->blockSeriesSignals(block);
}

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

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)

//  reads the data member QAbstractBarSeries *
//      QBarModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
QAbstractBarSeries *ritual_get_22QBarModelMapperPrivate8m_series(
    QBarModelMapperPrivate *self) {
  return self->m_series;
}

//  writes the data member QAbstractBarSeries *
//      QBarModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate8m_series(
    QBarModelMapperPrivate *self,
    QAbstractBarSeries *value) {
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

//  reads the data member int QBarModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
int ritual_get_22QBarModelMapperPrivate7m_first(
    QBarModelMapperPrivate *self) {
  return self->m_first;
}

//  writes the data member int QBarModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate7m_first(
    QBarModelMapperPrivate *self,
    int value) {
  self->m_first = value;
}

//  reads the data member int QBarModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_22QBarModelMapperPrivate7m_count(
    QBarModelMapperPrivate *self) {
  return self->m_count;
}

//  writes the data member int QBarModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate7m_count(
    QBarModelMapperPrivate *self,
    int value) {
  self->m_count = value;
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

//  reads the data member int QBarModelMapperPrivate::m_firstBarSetSection
extern "C" Q_DECL_EXPORT
int ritual_get_22QBarModelMapperPrivate20m_firstBarSetSection(
    QBarModelMapperPrivate *self) {
  return self->m_firstBarSetSection;
}

//  writes the data member int QBarModelMapperPrivate::m_firstBarSetSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate20m_firstBarSetSection(
    QBarModelMapperPrivate *self,
    int value) {
  self->m_firstBarSetSection = value;
}

//  reads the data member int QBarModelMapperPrivate::m_lastBarSetSection
extern "C" Q_DECL_EXPORT
int ritual_get_22QBarModelMapperPrivate19m_lastBarSetSection(
    QBarModelMapperPrivate *self) {
  return self->m_lastBarSetSection;
}

//  writes the data member int QBarModelMapperPrivate::m_lastBarSetSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate19m_lastBarSetSection(
    QBarModelMapperPrivate *self,
    int value) {
  self->m_lastBarSetSection = value;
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

//  reads the data member QBarModelMapper * QBarModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QBarModelMapper *ritual_get_22QBarModelMapperPrivate5q_ptr(
    QBarModelMapperPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QBarModelMapper * QBarModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_22QBarModelMapperPrivate5q_ptr(
    QBarModelMapperPrivate *self,
    QBarModelMapper *value) {
  self->q_ptr = value;
}

#endif  // QT_CONFIG(charts_bar_chart)
