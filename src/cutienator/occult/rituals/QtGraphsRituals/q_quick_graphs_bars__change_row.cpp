//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsbars_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qquickgraphsbars_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphsBars::ChangeRow::~ChangeRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickGraphsBars9ChangeRowD1Ev(
    QQuickGraphsBars::ChangeRow *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtCore/qlist.h>

//  QQuickGraphsBars::ChangeRow::ChangeRow()
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::ChangeRow *ritual_ZN16QQuickGraphsBars9ChangeRowC1Ev() {
  return new QQuickGraphsBars::ChangeRow();
}

//  QQuickGraphsBars::ChangeRow::ChangeRow(const QQuickGraphsBars::ChangeRow
//      &other)
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::ChangeRow *ritual_ZN16QQuickGraphsBars9ChangeRowC1ERKS0_(
    const QQuickGraphsBars::ChangeRow *other) {
  return new QQuickGraphsBars::ChangeRow(*other);
}

//  reads the data member QBar3DSeries * QQuickGraphsBars::ChangeRow::series
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_get_16QQuickGraphsBars9ChangeRow6series(
    QQuickGraphsBars::ChangeRow *self) {
  return self->series;
}

//  writes the data member QBar3DSeries * QQuickGraphsBars::ChangeRow::series
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars9ChangeRow6series(
    QQuickGraphsBars::ChangeRow *self,
    QBar3DSeries *value) {
  self->series = value;
}

//  reads the data member qsizetype QQuickGraphsBars::ChangeRow::row
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_16QQuickGraphsBars9ChangeRow3row(
    QQuickGraphsBars::ChangeRow *self) {
  return self->row;
}

//  writes the data member qsizetype QQuickGraphsBars::ChangeRow::row
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars9ChangeRow3row(
    QQuickGraphsBars::ChangeRow *self,
    qsizetype value) {
  self->row = value;
}

//  QList<QQuickGraphsBars::ChangeRow>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsBars::ChangeRow> *ritual_list_make_QQuickGraphsBars__ChangeRow() {
  return new QList<QQuickGraphsBars::ChangeRow>();
}

//  void QList<QQuickGraphsBars::ChangeRow>::append(const
//      QQuickGraphsBars::ChangeRow &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsBars__ChangeRow(
    QList<QQuickGraphsBars::ChangeRow> *self,
    const QQuickGraphsBars::ChangeRow *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsBars::ChangeRow>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsBars__ChangeRow(
    const QList<QQuickGraphsBars::ChangeRow> *self) {
  return self->size();
}

//  const QQuickGraphsBars::ChangeRow
//      &QList<QQuickGraphsBars::ChangeRow>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::ChangeRow *ritual_list_at_QQuickGraphsBars__ChangeRow(
    const QList<QQuickGraphsBars::ChangeRow> *self,
    long long index) {
  return new QQuickGraphsBars::ChangeRow(self->at(index));
}

//  QList<QQuickGraphsBars::ChangeRow>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsBars__ChangeRow(
    QList<QQuickGraphsBars::ChangeRow> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
