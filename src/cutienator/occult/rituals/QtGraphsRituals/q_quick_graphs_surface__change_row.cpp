//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphssurface_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphssurface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphsSurface::ChangeRow::~ChangeRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsSurface9ChangeRowD1Ev(
    QQuickGraphsSurface::ChangeRow *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtCore/qlist.h>

//  QQuickGraphsSurface::ChangeRow::ChangeRow()
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::ChangeRow *ritual_ZN19QQuickGraphsSurface9ChangeRowC1Ev() {
  return new QQuickGraphsSurface::ChangeRow();
}

//  QQuickGraphsSurface::ChangeRow::ChangeRow(const
//      QQuickGraphsSurface::ChangeRow &other)
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::ChangeRow *ritual_ZN19QQuickGraphsSurface9ChangeRowC1ERKS0_(
    const QQuickGraphsSurface::ChangeRow *other) {
  return new QQuickGraphsSurface::ChangeRow(*other);
}

//  reads the data member QSurface3DSeries *
//      QQuickGraphsSurface::ChangeRow::series
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_get_19QQuickGraphsSurface9ChangeRow6series(
    QQuickGraphsSurface::ChangeRow *self) {
  return self->series;
}

//  writes the data member QSurface3DSeries *
//      QQuickGraphsSurface::ChangeRow::series
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface9ChangeRow6series(
    QQuickGraphsSurface::ChangeRow *self,
    QSurface3DSeries *value) {
  self->series = value;
}

//  reads the data member qsizetype QQuickGraphsSurface::ChangeRow::row
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsSurface9ChangeRow3row(
    QQuickGraphsSurface::ChangeRow *self) {
  return self->row;
}

//  writes the data member qsizetype QQuickGraphsSurface::ChangeRow::row
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface9ChangeRow3row(
    QQuickGraphsSurface::ChangeRow *self,
    qsizetype value) {
  self->row = value;
}

//  QList<QQuickGraphsSurface::ChangeRow>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsSurface::ChangeRow> *ritual_list_make_QQuickGraphsSurface__ChangeRow() {
  return new QList<QQuickGraphsSurface::ChangeRow>();
}

//  void QList<QQuickGraphsSurface::ChangeRow>::append(const
//      QQuickGraphsSurface::ChangeRow &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsSurface__ChangeRow(
    QList<QQuickGraphsSurface::ChangeRow> *self,
    const QQuickGraphsSurface::ChangeRow *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsSurface::ChangeRow>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsSurface__ChangeRow(
    const QList<QQuickGraphsSurface::ChangeRow> *self) {
  return self->size();
}

//  const QQuickGraphsSurface::ChangeRow
//      &QList<QQuickGraphsSurface::ChangeRow>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::ChangeRow *ritual_list_at_QQuickGraphsSurface__ChangeRow(
    const QList<QQuickGraphsSurface::ChangeRow> *self,
    long long index) {
  return new QQuickGraphsSurface::ChangeRow(self->at(index));
}

//  QList<QQuickGraphsSurface::ChangeRow>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsSurface__ChangeRow(
    QList<QQuickGraphsSurface::ChangeRow> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  the QMetaType of QQuickGraphsSurface::ChangeRow, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsSurface_ChangeRow() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsSurface::ChangeRow>());
}

//  the QMetaType of QList<QQuickGraphsSurface::ChangeRow>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsSurface__ChangeRow() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsSurface::ChangeRow>>());
}

//  the QMetaSequence of QList<QQuickGraphsSurface::ChangeRow>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsSurface__ChangeRow() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsSurface::ChangeRow>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
