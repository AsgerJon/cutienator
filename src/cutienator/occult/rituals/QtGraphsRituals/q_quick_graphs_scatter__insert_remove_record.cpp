//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord()
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::InsertRemoveRecord *ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordC1Ev() {
  return new QQuickGraphsScatter::InsertRemoveRecord();
}

//  QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord(bool
//      isInsert, qsizetype startIndex, qsizetype count, QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::InsertRemoveRecord *ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordC1EbxxP17QAbstract3DSeries(
    bool isInsert,
    qsizetype startIndex,
    qsizetype count,
    QAbstract3DSeries *series) {
  return new QQuickGraphsScatter::InsertRemoveRecord(
      isInsert,
      startIndex,
      count,
      series);
}

//  reads the data member bool
//      QQuickGraphsScatter::InsertRemoveRecord::m_isInsert
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsScatter18InsertRemoveRecord10m_isInsert(
    QQuickGraphsScatter::InsertRemoveRecord *self) {
  return self->m_isInsert;
}

//  writes the data member bool
//      QQuickGraphsScatter::InsertRemoveRecord::m_isInsert
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter18InsertRemoveRecord10m_isInsert(
    QQuickGraphsScatter::InsertRemoveRecord *self,
    bool value) {
  self->m_isInsert = value;
}

//  reads the data member qsizetype
//      QQuickGraphsScatter::InsertRemoveRecord::m_startIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsScatter18InsertRemoveRecord12m_startIndex(
    QQuickGraphsScatter::InsertRemoveRecord *self) {
  return self->m_startIndex;
}

//  writes the data member qsizetype
//      QQuickGraphsScatter::InsertRemoveRecord::m_startIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter18InsertRemoveRecord12m_startIndex(
    QQuickGraphsScatter::InsertRemoveRecord *self,
    qsizetype value) {
  self->m_startIndex = value;
}

//  reads the data member qsizetype
//      QQuickGraphsScatter::InsertRemoveRecord::m_count
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsScatter18InsertRemoveRecord7m_count(
    QQuickGraphsScatter::InsertRemoveRecord *self) {
  return self->m_count;
}

//  writes the data member qsizetype
//      QQuickGraphsScatter::InsertRemoveRecord::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter18InsertRemoveRecord7m_count(
    QQuickGraphsScatter::InsertRemoveRecord *self,
    qsizetype value) {
  self->m_count = value;
}

//  reads the data member QAbstract3DSeries *
//      QQuickGraphsScatter::InsertRemoveRecord::m_series
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_get_19QQuickGraphsScatter18InsertRemoveRecord8m_series(
    QQuickGraphsScatter::InsertRemoveRecord *self) {
  return self->m_series;
}

//  writes the data member QAbstract3DSeries *
//      QQuickGraphsScatter::InsertRemoveRecord::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter18InsertRemoveRecord8m_series(
    QQuickGraphsScatter::InsertRemoveRecord *self,
    QAbstract3DSeries *value) {
  self->m_series = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  QList<QQuickGraphsScatter::InsertRemoveRecord>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsScatter::InsertRemoveRecord> *ritual_list_make_QQuickGraphsScatter__InsertRemoveRecord() {
  return new QList<QQuickGraphsScatter::InsertRemoveRecord>();
}

//  void QList<QQuickGraphsScatter::InsertRemoveRecord>::append(const
//      QQuickGraphsScatter::InsertRemoveRecord &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsScatter__InsertRemoveRecord(
    QList<QQuickGraphsScatter::InsertRemoveRecord> *self,
    const QQuickGraphsScatter::InsertRemoveRecord *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsScatter::InsertRemoveRecord>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsScatter__InsertRemoveRecord(
    const QList<QQuickGraphsScatter::InsertRemoveRecord> *self) {
  return self->size();
}

//  const QQuickGraphsScatter::InsertRemoveRecord
//      &QList<QQuickGraphsScatter::InsertRemoveRecord>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::InsertRemoveRecord *ritual_list_at_QQuickGraphsScatter__InsertRemoveRecord(
    const QList<QQuickGraphsScatter::InsertRemoveRecord> *self,
    long long index) {
  return new QQuickGraphsScatter::InsertRemoveRecord(self->at(index));
}

//  QList<QQuickGraphsScatter::InsertRemoveRecord>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsScatter__InsertRemoveRecord(
    QList<QQuickGraphsScatter::InsertRemoveRecord> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  QQuickGraphsScatter::InsertRemoveRecord::~InsertRemoveRecord()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordD1Ev(
    QQuickGraphsScatter::InsertRemoveRecord *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
