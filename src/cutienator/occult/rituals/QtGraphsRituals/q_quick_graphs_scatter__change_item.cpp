//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsscatter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphsScatter::ChangeItem::~ChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter10ChangeItemD1Ev(
    QQuickGraphsScatter::ChangeItem *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtCore/qlist.h>

//  QQuickGraphsScatter::ChangeItem::ChangeItem()
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::ChangeItem *ritual_ZN19QQuickGraphsScatter10ChangeItemC1Ev() {
  return new QQuickGraphsScatter::ChangeItem();
}

//  QQuickGraphsScatter::ChangeItem::ChangeItem(const
//      QQuickGraphsScatter::ChangeItem &other)
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::ChangeItem *ritual_ZN19QQuickGraphsScatter10ChangeItemC1ERKS0_(
    const QQuickGraphsScatter::ChangeItem *other) {
  return new QQuickGraphsScatter::ChangeItem(*other);
}

//  reads the data member QScatter3DSeries *
//      QQuickGraphsScatter::ChangeItem::series
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_get_19QQuickGraphsScatter10ChangeItem6series(
    QQuickGraphsScatter::ChangeItem *self) {
  return self->series;
}

//  writes the data member QScatter3DSeries *
//      QQuickGraphsScatter::ChangeItem::series
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter10ChangeItem6series(
    QQuickGraphsScatter::ChangeItem *self,
    QScatter3DSeries *value) {
  self->series = value;
}

//  reads the data member qsizetype QQuickGraphsScatter::ChangeItem::index
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsScatter10ChangeItem5index(
    QQuickGraphsScatter::ChangeItem *self) {
  return self->index;
}

//  writes the data member qsizetype QQuickGraphsScatter::ChangeItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter10ChangeItem5index(
    QQuickGraphsScatter::ChangeItem *self,
    qsizetype value) {
  self->index = value;
}

//  QList<QQuickGraphsScatter::ChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsScatter::ChangeItem> *ritual_list_make_QQuickGraphsScatter__ChangeItem() {
  return new QList<QQuickGraphsScatter::ChangeItem>();
}

//  void QList<QQuickGraphsScatter::ChangeItem>::append(const
//      QQuickGraphsScatter::ChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsScatter__ChangeItem(
    QList<QQuickGraphsScatter::ChangeItem> *self,
    const QQuickGraphsScatter::ChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsScatter::ChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsScatter__ChangeItem(
    const QList<QQuickGraphsScatter::ChangeItem> *self) {
  return self->size();
}

//  const QQuickGraphsScatter::ChangeItem
//      &QList<QQuickGraphsScatter::ChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::ChangeItem *ritual_list_at_QQuickGraphsScatter__ChangeItem(
    const QList<QQuickGraphsScatter::ChangeItem> *self,
    long long index) {
  return new QQuickGraphsScatter::ChangeItem(self->at(index));
}

//  QList<QQuickGraphsScatter::ChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsScatter__ChangeItem(
    QList<QQuickGraphsScatter::ChangeItem> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  the QMetaType of QQuickGraphsScatter::ChangeItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsScatter_ChangeItem() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsScatter::ChangeItem>());
}

//  the QMetaType of QList<QQuickGraphsScatter::ChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsScatter__ChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsScatter::ChangeItem>>());
}

//  the QMetaSequence of QList<QQuickGraphsScatter::ChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsScatter__ChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsScatter::ChangeItem>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
