//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qxymodelmapper_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qxymodelmapper.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qxymodelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif

//  const QMetaObject *QXYModelMapperPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QXYModelMapperPrivate10metaObjectEv(
    const QXYModelMapperPrivate *self) {
  return self->metaObject();
}

//  void *QXYModelMapperPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QXYModelMapperPrivate11qt_metacastEPKc(
    QXYModelMapperPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QXYModelMapperPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QXYModelMapperPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QXYModelMapperPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QXYModelMapperPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QXYModelMapperPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QXYModelMapperPrivate::tr(s, c, n));
}

//  QXYModelMapperPrivate::QXYModelMapperPrivate(QXYModelMapper *q)
extern "C" Q_DECL_EXPORT
QXYModelMapperPrivate *ritual_ZN21QXYModelMapperPrivateC1EP14QXYModelMapper(
    QXYModelMapper *q) {
  return new QXYModelMapperPrivate(q);
}

//  void QXYModelMapperPrivate::modelUpdated(QModelIndex topLeft, QModelIndex
//      bottomRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate12modelUpdatedE11QModelIndexS0_(
    QXYModelMapperPrivate *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight) {
  self->modelUpdated(*topLeft, *bottomRight);
}

//  void QXYModelMapperPrivate::modelRowsAdded(QModelIndex parent, int start,
//      int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate14modelRowsAddedE11QModelIndexii(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsAdded(*parent, start, end);
}

//  void QXYModelMapperPrivate::modelRowsRemoved(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate16modelRowsRemovedE11QModelIndexii(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelRowsRemoved(*parent, start, end);
}

//  void QXYModelMapperPrivate::modelColumnsAdded(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate17modelColumnsAddedE11QModelIndexii(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsAdded(*parent, start, end);
}

//  void QXYModelMapperPrivate::modelColumnsRemoved(QModelIndex parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate19modelColumnsRemovedE11QModelIndexii(
    QXYModelMapperPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->modelColumnsRemoved(*parent, start, end);
}

//  void QXYModelMapperPrivate::handleModelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate20handleModelDestroyedEv(
    QXYModelMapperPrivate *self) {
  self->handleModelDestroyed();
}

//  void QXYModelMapperPrivate::handlePointAdded(int pointPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate16handlePointAddedEi(
    QXYModelMapperPrivate *self,
    int pointPos) {
  self->handlePointAdded(pointPos);
}

//  void QXYModelMapperPrivate::handlePointRemoved(int pointPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate18handlePointRemovedEi(
    QXYModelMapperPrivate *self,
    int pointPos) {
  self->handlePointRemoved(pointPos);
}

//  void QXYModelMapperPrivate::handlePointsRemoved(int pointPos, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate19handlePointsRemovedEii(
    QXYModelMapperPrivate *self,
    int pointPos,
    int count) {
  self->handlePointsRemoved(pointPos, count);
}

//  void QXYModelMapperPrivate::handlePointReplaced(int pointPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate19handlePointReplacedEi(
    QXYModelMapperPrivate *self,
    int pointPos) {
  self->handlePointReplaced(pointPos);
}

//  void QXYModelMapperPrivate::handleSeriesDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate21handleSeriesDestroyedEv(
    QXYModelMapperPrivate *self) {
  self->handleSeriesDestroyed();
}

//  void QXYModelMapperPrivate::initializeXYFromModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate21initializeXYFromModelEv(
    QXYModelMapperPrivate *self) {
  self->initializeXYFromModel();
}

//  QModelIndex QXYModelMapperPrivate::xModelIndex(int xPos)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN21QXYModelMapperPrivate11xModelIndexEi(
    QXYModelMapperPrivate *self,
    int xPos) {
  return new QModelIndex(self->xModelIndex(xPos));
}

//  QModelIndex QXYModelMapperPrivate::yModelIndex(int yPos)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN21QXYModelMapperPrivate11yModelIndexEi(
    QXYModelMapperPrivate *self,
    int yPos) {
  return new QModelIndex(self->yModelIndex(yPos));
}

//  void QXYModelMapperPrivate::insertData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate10insertDataEii(
    QXYModelMapperPrivate *self,
    int start,
    int end) {
  self->insertData(start, end);
}

//  void QXYModelMapperPrivate::removeData(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXYModelMapperPrivate10removeDataEii(
    QXYModelMapperPrivate *self,
    int start,
    int end) {
  self->removeData(start, end);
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

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  reads the data member int QXYModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
int ritual_get_21QXYModelMapperPrivate7m_first(QXYModelMapperPrivate *self) {
  return self->m_first;
}

//  writes the data member int QXYModelMapperPrivate::m_first
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate7m_first(
    QXYModelMapperPrivate *self,
    int value) {
  self->m_first = value;
}

//  reads the data member int QXYModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_21QXYModelMapperPrivate7m_count(QXYModelMapperPrivate *self) {
  return self->m_count;
}

//  writes the data member int QXYModelMapperPrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate7m_count(
    QXYModelMapperPrivate *self,
    int value) {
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

//  reads the data member int QXYModelMapperPrivate::m_xSection
extern "C" Q_DECL_EXPORT
int ritual_get_21QXYModelMapperPrivate10m_xSection(
    QXYModelMapperPrivate *self) {
  return self->m_xSection;
}

//  writes the data member int QXYModelMapperPrivate::m_xSection
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate10m_xSection(
    QXYModelMapperPrivate *self,
    int value) {
  self->m_xSection = value;
}

//  reads the data member int QXYModelMapperPrivate::m_ySection
extern "C" Q_DECL_EXPORT
int ritual_get_21QXYModelMapperPrivate10m_ySection(
    QXYModelMapperPrivate *self) {
  return self->m_ySection;
}

//  writes the data member int QXYModelMapperPrivate::m_ySection
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate10m_ySection(
    QXYModelMapperPrivate *self,
    int value) {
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

//  reads the data member QXYModelMapper * QXYModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QXYModelMapper *ritual_get_21QXYModelMapperPrivate5q_ptr(
    QXYModelMapperPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QXYModelMapper * QXYModelMapperPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_21QXYModelMapperPrivate5q_ptr(
    QXYModelMapperPrivate *self,
    QXYModelMapper *value) {
  self->q_ptr = value;
}
