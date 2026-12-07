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

//  QQuickGraphsSurface::ChangeItem::~ChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsSurface10ChangeItemD1Ev(
    QQuickGraphsSurface::ChangeItem *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QQuickGraphsSurface::ChangeItem::ChangeItem()
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::ChangeItem *ritual_ZN19QQuickGraphsSurface10ChangeItemC1Ev() {
  return new QQuickGraphsSurface::ChangeItem();
}

//  QQuickGraphsSurface::ChangeItem::ChangeItem(const
//      QQuickGraphsSurface::ChangeItem &other)
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::ChangeItem *ritual_ZN19QQuickGraphsSurface10ChangeItemC1ERKS0_(
    const QQuickGraphsSurface::ChangeItem *other) {
  return new QQuickGraphsSurface::ChangeItem(*other);
}

//  reads the data member QSurface3DSeries *
//      QQuickGraphsSurface::ChangeItem::series
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_get_19QQuickGraphsSurface10ChangeItem6series(
    QQuickGraphsSurface::ChangeItem *self) {
  return self->series;
}

//  writes the data member QSurface3DSeries *
//      QQuickGraphsSurface::ChangeItem::series
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface10ChangeItem6series(
    QQuickGraphsSurface::ChangeItem *self,
    QSurface3DSeries *value) {
  self->series = value;
}

//  reads the data member QPoint QQuickGraphsSurface::ChangeItem::point
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_19QQuickGraphsSurface10ChangeItem5point(
    QQuickGraphsSurface::ChangeItem *self) {
  return &self->point;
}

//  writes the data member QPoint QQuickGraphsSurface::ChangeItem::point
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface10ChangeItem5point(
    QQuickGraphsSurface::ChangeItem *self,
    const QPoint *value) {
  self->point = *value;
}

//  QList<QQuickGraphsSurface::ChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsSurface::ChangeItem> *ritual_list_make_QQuickGraphsSurface__ChangeItem() {
  return new QList<QQuickGraphsSurface::ChangeItem>();
}

//  void QList<QQuickGraphsSurface::ChangeItem>::append(const
//      QQuickGraphsSurface::ChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsSurface__ChangeItem(
    QList<QQuickGraphsSurface::ChangeItem> *self,
    const QQuickGraphsSurface::ChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsSurface::ChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsSurface__ChangeItem(
    const QList<QQuickGraphsSurface::ChangeItem> *self) {
  return self->size();
}

//  const QQuickGraphsSurface::ChangeItem
//      &QList<QQuickGraphsSurface::ChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::ChangeItem *ritual_list_at_QQuickGraphsSurface__ChangeItem(
    const QList<QQuickGraphsSurface::ChangeItem> *self,
    long long index) {
  return new QQuickGraphsSurface::ChangeItem(self->at(index));
}

//  QList<QQuickGraphsSurface::ChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsSurface__ChangeItem(
    QList<QQuickGraphsSurface::ChangeItem> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  the QMetaType of QQuickGraphsSurface::ChangeItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsSurface_ChangeItem() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsSurface::ChangeItem>());
}

//  the QMetaType of QList<QQuickGraphsSurface::ChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsSurface__ChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsSurface::ChangeItem>>());
}

//  the QMetaSequence of QList<QQuickGraphsSurface::ChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsSurface__ChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsSurface::ChangeItem>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
