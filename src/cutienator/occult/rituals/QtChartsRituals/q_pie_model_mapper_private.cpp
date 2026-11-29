//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qpiemodelmapper_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qpiemodelmapper.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qpiemodelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qpieslice.h>
#endif
#include <QtCore/qlist.h>

//  const QMetaObject *QPieModelMapperPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QPieModelMapperPrivate10metaObjectEv(
    const QPieModelMapperPrivate *self) {
  return self->metaObject();
}

//  void *QPieModelMapperPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QPieModelMapperPrivate11qt_metacastEPKc(
    QPieModelMapperPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPieModelMapperPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QPieModelMapperPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QPieModelMapperPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPieModelMapperPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QPieModelMapperPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPieModelMapperPrivate::tr(s, c, n));
}

//  QPieModelMapperPrivate::QPieModelMapperPrivate(QPieModelMapper *q)
extern "C" Q_DECL_EXPORT
QPieModelMapperPrivate *ritual_ZN22QPieModelMapperPrivateC1EP15QPieModelMapper(
    QPieModelMapper *q) {
  return new QPieModelMapperPrivate(q);
}

//  void QPieModelMapperPrivate::modelUpdated(QModelIndex topLeft,
//      QModelIndex bottomRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate12modelUpdatedE11QModelIndexS0_(
    QPieModelMapperPrivate *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight) {
  self->modelUpdated(*topLeft, *bottomRight);
}

//  void QPieModelMapperPrivate::modelRowsAdded(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate14modelRowsAddedE11QModelIndexii(
    QPieModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsAdded(*parent, start, end);
}

//  void QPieModelMapperPrivate::modelRowsRemoved(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate16modelRowsRemovedE11QModelIndexii(
    QPieModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsRemoved(*parent, start, end);
}

//  void QPieModelMapperPrivate::modelColumnsAdded(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate17modelColumnsAddedE11QModelIndexii(
    QPieModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsAdded(*parent, start, end);
}

//  void QPieModelMapperPrivate::modelColumnsRemoved(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate19modelColumnsRemovedE11QModelIndexii(
    QPieModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsRemoved(*parent, start, end);
}

//  void QPieModelMapperPrivate::handleModelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate20handleModelDestroyedEv(
    QPieModelMapperPrivate *self) {
  self->handleModelDestroyed();
}

//  void QPieModelMapperPrivate::slicesAdded(const QList<QPieSlice *>
//      &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate11slicesAddedERK5QListIP9QPieSliceE(
    QPieModelMapperPrivate *self,
    const QList<QPieSlice *> *slices) {
  self->slicesAdded(*slices);
}

//  void QPieModelMapperPrivate::slicesRemoved(const QList<QPieSlice *>
//      &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate13slicesRemovedERK5QListIP9QPieSliceE(
    QPieModelMapperPrivate *self,
    const QList<QPieSlice *> *slices) {
  self->slicesRemoved(*slices);
}

//  void QPieModelMapperPrivate::sliceLabelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate17sliceLabelChangedEv(
    QPieModelMapperPrivate *self) {
  self->sliceLabelChanged();
}

//  void QPieModelMapperPrivate::sliceValueChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate17sliceValueChangedEv(
    QPieModelMapperPrivate *self) {
  self->sliceValueChanged();
}

//  void QPieModelMapperPrivate::handleSeriesDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate21handleSeriesDestroyedEv(
    QPieModelMapperPrivate *self) {
  self->handleSeriesDestroyed();
}

//  void QPieModelMapperPrivate::initializePieFromModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate22initializePieFromModelEv(
    QPieModelMapperPrivate *self) {
  self->initializePieFromModel();
}

//  QPieSlice *QPieModelMapperPrivate::pieSlice(QModelIndex index) const
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZNK22QPieModelMapperPrivate8pieSliceE11QModelIndex(
    const QPieModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->pieSlice(*index);
}

//  bool QPieModelMapperPrivate::isLabelIndex(QModelIndex index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QPieModelMapperPrivate12isLabelIndexE11QModelIndex(
    const QPieModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->isLabelIndex(*index);
}

//  bool QPieModelMapperPrivate::isValueIndex(QModelIndex index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QPieModelMapperPrivate12isValueIndexE11QModelIndex(
    const QPieModelMapperPrivate *self,
    const QModelIndex *index) {
  return self->isValueIndex(*index);
}

//  QModelIndex QPieModelMapperPrivate::valueModelIndex(int slicePos)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN22QPieModelMapperPrivate15valueModelIndexEi(
    QPieModelMapperPrivate *self,
    int slicePos) {
  return new QModelIndex(self->valueModelIndex(slicePos));
}

//  QModelIndex QPieModelMapperPrivate::labelModelIndex(int slicePos)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN22QPieModelMapperPrivate15labelModelIndexEi(
    QPieModelMapperPrivate *self,
    int slicePos) {
  return new QModelIndex(self->labelModelIndex(slicePos));
}

//  void QPieModelMapperPrivate::insertData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate10insertDataEii(
    QPieModelMapperPrivate *self,
    int start,
    int end) {
  self->insertData(start, end);
}

//  void QPieModelMapperPrivate::removeData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate10removeDataEii(
    QPieModelMapperPrivate *self,
    int start,
    int end) {
  self->removeData(start, end);
}

//  void QPieModelMapperPrivate::blockModelSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate17blockModelSignalsEb(
    QPieModelMapperPrivate *self,
    bool block) {
  self->blockModelSignals(block);
}

//  void QPieModelMapperPrivate::blockSeriesSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPieModelMapperPrivate18blockSeriesSignalsEb(
    QPieModelMapperPrivate *self,
    bool block) {
  self->blockSeriesSignals(block);
}

//  QPieModelMapper *QPieModelMapperPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPieModelMapper *ritual_ZN22QPieModelMapperPrivate6q_funcEv(
    QPieModelMapperPrivate *self) {
  return self->q_func();
}

//  const QPieModelMapper *QPieModelMapperPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPieModelMapper *ritual_ZNK22QPieModelMapperPrivate6q_funcEv(
    const QPieModelMapperPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)

//  reads the data member QPieSeries * QPieModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_get_22QPieModelMapperPrivate8m_series(
    QPieModelMapperPrivate *self) {
  return self->m_series;
}

//  writes the data member QPieSeries * QPieModelMapperPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate8m_series(
    QPieModelMapperPrivate *self,
    QPieSeries *value) {
  self->m_series = value;
}

//  reads the data member QList<QPieSlice *> QPieModelMapperPrivate::m_slices
extern "C" Q_DECL_EXPORT
QList<QPieSlice *> *ritual_get_22QPieModelMapperPrivate8m_slices(
    QPieModelMapperPrivate *self) {
  return &self->m_slices;
}

//  writes the data member QList<QPieSlice *>
//      QPieModelMapperPrivate::m_slices
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate8m_slices(
    QPieModelMapperPrivate *self,
    const QList<QPieSlice *> *value) {
  self->m_slices = *value;
}

//  reads the data member QAbstractItemModel *
//      QPieModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_get_22QPieModelMapperPrivate7m_model(
    QPieModelMapperPrivate *self) {
  return self->m_model;
}

//  writes the data member QAbstractItemModel *
//      QPieModelMapperPrivate::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate7m_model(
    QPieModelMapperPrivate *self,
    QAbstractItemModel *value) {
  self->m_model = value;
}

//  reads the data member int QPieModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
int ritual_get_22QPieModelMapperPrivate7m_first(
    QPieModelMapperPrivate *self) {
  return self->m_first;
}

//  writes the data member int QPieModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate7m_first(
    QPieModelMapperPrivate *self,
    int value) {
  self->m_first = value;
}

//  reads the data member int QPieModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_22QPieModelMapperPrivate7m_count(
    QPieModelMapperPrivate *self) {
  return self->m_count;
}

//  writes the data member int QPieModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate7m_count(
    QPieModelMapperPrivate *self,
    int value) {
  self->m_count = value;
}

//  reads the data member Qt::Orientation
//      QPieModelMapperPrivate::m_orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_22QPieModelMapperPrivate13m_orientation(
    QPieModelMapperPrivate *self) {
  return self->m_orientation;
}

//  writes the data member Qt::Orientation
//      QPieModelMapperPrivate::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate13m_orientation(
    QPieModelMapperPrivate *self,
    Qt::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member int QPieModelMapperPrivate::m_valuesSection
extern "C" Q_DECL_EXPORT
int ritual_get_22QPieModelMapperPrivate15m_valuesSection(
    QPieModelMapperPrivate *self) {
  return self->m_valuesSection;
}

//  writes the data member int QPieModelMapperPrivate::m_valuesSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate15m_valuesSection(
    QPieModelMapperPrivate *self,
    int value) {
  self->m_valuesSection = value;
}

//  reads the data member int QPieModelMapperPrivate::m_labelsSection
extern "C" Q_DECL_EXPORT
int ritual_get_22QPieModelMapperPrivate15m_labelsSection(
    QPieModelMapperPrivate *self) {
  return self->m_labelsSection;
}

//  writes the data member int QPieModelMapperPrivate::m_labelsSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate15m_labelsSection(
    QPieModelMapperPrivate *self,
    int value) {
  self->m_labelsSection = value;
}

//  reads the data member bool QPieModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_22QPieModelMapperPrivate20m_seriesSignalsBlock(
    QPieModelMapperPrivate *self) {
  return self->m_seriesSignalsBlock;
}

//  writes the data member bool QPieModelMapperPrivate::m_seriesSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate20m_seriesSignalsBlock(
    QPieModelMapperPrivate *self,
    bool value) {
  self->m_seriesSignalsBlock = value;
}

//  reads the data member bool QPieModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_22QPieModelMapperPrivate19m_modelSignalsBlock(
    QPieModelMapperPrivate *self) {
  return self->m_modelSignalsBlock;
}

//  writes the data member bool QPieModelMapperPrivate::m_modelSignalsBlock
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate19m_modelSignalsBlock(
    QPieModelMapperPrivate *self,
    bool value) {
  self->m_modelSignalsBlock = value;
}

//  reads the data member QPieModelMapper * QPieModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QPieModelMapper *ritual_get_22QPieModelMapperPrivate5q_ptr(
    QPieModelMapperPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QPieModelMapper * QPieModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_22QPieModelMapperPrivate5q_ptr(
    QPieModelMapperPrivate *self,
    QPieModelMapper *value) {
  self->q_ptr = value;
}

#endif  // QT_CONFIG(charts_pie_chart)
