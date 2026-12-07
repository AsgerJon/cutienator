//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  const QMetaObject *ChartItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9ChartItem10metaObjectEv(
    const ChartItem *self) {
  return self->metaObject();
}

//  void *ChartItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9ChartItem11qt_metacastEPKc(ChartItem *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int ChartItem::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9ChartItem11qt_metacallEN11QMetaObject4CallEiPPv(
    ChartItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ChartItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9ChartItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ChartItem::tr(s, c, n));
}

//  AbstractDomain *ChartItem::domain() const
extern "C" Q_DECL_EXPORT
AbstractDomain *ritual_ZNK9ChartItem6domainEv(const ChartItem *self) {
  return self->domain();
}

//  void ChartItem::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9ChartItem7cleanupEv(ChartItem *self) {
  self->cleanup();
}

//  QAbstractSeriesPrivate *ChartItem::seriesPrivate() const
extern "C" Q_DECL_EXPORT
QAbstractSeriesPrivate *ritual_ZNK9ChartItem13seriesPrivateEv(
    const ChartItem *self) {
  return self->seriesPrivate();
}

//  void ChartItem::handleDomainUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN9ChartItem19handleDomainUpdatedEv(ChartItem *self) {
  self->handleDomainUpdated();
}

//  void ChartItem::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9ChartItem7cleanupEv(ChartItem *self) {
  self->ChartItem::cleanup();
}

//  void ChartItem::handleDomainUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9ChartItem19handleDomainUpdatedEv(ChartItem *self) {
  self->ChartItem::handleDomainUpdated();
}

//  QList<ChartItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<ChartItem *> *ritual_list_make_ChartItem_ptr() {
  return new QList<ChartItem *>();
}

//  void QList<ChartItem *>::append(const ChartItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_ChartItem_ptr(
    QList<ChartItem *> *self,
    ChartItem *element) {
  self->append(element);
}

//  qsizetype QList<ChartItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_ChartItem_ptr(const QList<ChartItem *> *self) {
  return self->size();
}

//  const ChartItem * &QList<ChartItem *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
ChartItem *ritual_list_at_ChartItem_ptr(
    const QList<ChartItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<ChartItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_ChartItem_ptr(QList<ChartItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool ChartItem::m_validData
extern "C" Q_DECL_EXPORT
bool ritual_get_9ChartItem11m_validData(ChartItem *self) {
  return self->m_validData;
}

//  writes the data member bool ChartItem::m_validData
extern "C" Q_DECL_EXPORT
void ritual_set_9ChartItem11m_validData(ChartItem *self, bool value) {
  self->m_validData = value;
}

//  reads the data member QAbstractSeriesPrivate * ChartItem::m_series
extern "C" Q_DECL_EXPORT
QAbstractSeriesPrivate *ritual_get_9ChartItem8m_series(ChartItem *self) {
  return self->m_series;
}

//  writes the data member QAbstractSeriesPrivate * ChartItem::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_9ChartItem8m_series(
    ChartItem *self,
    QAbstractSeriesPrivate *value) {
  self->m_series = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<ChartItem *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_ChartItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<ChartItem *>>());
}

//  the QMetaSequence of QList<ChartItem *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_ChartItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<ChartItem *>>());
}
