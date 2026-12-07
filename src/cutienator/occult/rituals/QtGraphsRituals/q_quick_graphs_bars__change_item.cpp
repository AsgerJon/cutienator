//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsbars_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsbars_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphsBars::ChangeItem::~ChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickGraphsBars10ChangeItemD1Ev(
    QQuickGraphsBars::ChangeItem *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QQuickGraphsBars::ChangeItem::ChangeItem()
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::ChangeItem *ritual_ZN16QQuickGraphsBars10ChangeItemC1Ev() {
  return new QQuickGraphsBars::ChangeItem();
}

//  QQuickGraphsBars::ChangeItem::ChangeItem(const
//      QQuickGraphsBars::ChangeItem &other)
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::ChangeItem *ritual_ZN16QQuickGraphsBars10ChangeItemC1ERKS0_(
    const QQuickGraphsBars::ChangeItem *other) {
  return new QQuickGraphsBars::ChangeItem(*other);
}

//  reads the data member QBar3DSeries * QQuickGraphsBars::ChangeItem::series
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_get_16QQuickGraphsBars10ChangeItem6series(
    QQuickGraphsBars::ChangeItem *self) {
  return self->series;
}

//  writes the data member QBar3DSeries *
//      QQuickGraphsBars::ChangeItem::series
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars10ChangeItem6series(
    QQuickGraphsBars::ChangeItem *self,
    QBar3DSeries *value) {
  self->series = value;
}

//  reads the data member QPoint QQuickGraphsBars::ChangeItem::point
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_16QQuickGraphsBars10ChangeItem5point(
    QQuickGraphsBars::ChangeItem *self) {
  return &self->point;
}

//  writes the data member QPoint QQuickGraphsBars::ChangeItem::point
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars10ChangeItem5point(
    QQuickGraphsBars::ChangeItem *self,
    const QPoint *value) {
  self->point = *value;
}

//  QList<QQuickGraphsBars::ChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsBars::ChangeItem> *ritual_list_make_QQuickGraphsBars__ChangeItem() {
  return new QList<QQuickGraphsBars::ChangeItem>();
}

//  void QList<QQuickGraphsBars::ChangeItem>::append(const
//      QQuickGraphsBars::ChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsBars__ChangeItem(
    QList<QQuickGraphsBars::ChangeItem> *self,
    const QQuickGraphsBars::ChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsBars::ChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsBars__ChangeItem(
    const QList<QQuickGraphsBars::ChangeItem> *self) {
  return self->size();
}

//  const QQuickGraphsBars::ChangeItem
//      &QList<QQuickGraphsBars::ChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::ChangeItem *ritual_list_at_QQuickGraphsBars__ChangeItem(
    const QList<QQuickGraphsBars::ChangeItem> *self,
    long long index) {
  return new QQuickGraphsBars::ChangeItem(self->at(index));
}

//  QList<QQuickGraphsBars::ChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsBars__ChangeItem(
    QList<QQuickGraphsBars::ChangeItem> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of QQuickGraphsBars::ChangeItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsBars_ChangeItem() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsBars::ChangeItem>());
}

//  the QMetaType of QList<QQuickGraphsBars::ChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsBars__ChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsBars::ChangeItem>>());
}

//  the QMetaSequence of QList<QQuickGraphsBars::ChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsBars__ChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsBars::ChangeItem>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
