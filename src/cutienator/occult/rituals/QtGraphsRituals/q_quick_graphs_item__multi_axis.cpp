//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphsItem::MultiAxis::MultiAxis()
extern "C" Q_DECL_EXPORT
QQuickGraphsItem::MultiAxis *ritual_ZN16QQuickGraphsItem9MultiAxisC1Ev() {
  return new QQuickGraphsItem::MultiAxis();
}

//  reads the data member QQuick3DRepeater *
//      QQuickGraphsItem::MultiAxis::repeater
extern "C" Q_DECL_EXPORT
QQuick3DRepeater *ritual_get_16QQuickGraphsItem9MultiAxis8repeater(
    QQuickGraphsItem::MultiAxis *self) {
  return self->repeater;
}

//  writes the data member QQuick3DRepeater *
//      QQuickGraphsItem::MultiAxis::repeater
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem9MultiAxis8repeater(
    QQuickGraphsItem::MultiAxis *self,
    QQuick3DRepeater *value) {
  self->repeater = value;
}

//  reads the data member QQuick3DNode *
//      QQuickGraphsItem::MultiAxis::titleLabel
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_get_16QQuickGraphsItem9MultiAxis10titleLabel(
    QQuickGraphsItem::MultiAxis *self) {
  return self->titleLabel;
}

//  writes the data member QQuick3DNode *
//      QQuickGraphsItem::MultiAxis::titleLabel
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem9MultiAxis10titleLabel(
    QQuickGraphsItem::MultiAxis *self,
    QQuick3DNode *value) {
  self->titleLabel = value;
}

//  reads the data member QQmlComponent *
//      QQuickGraphsItem::MultiAxis::delegateModel
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_16QQuickGraphsItem9MultiAxis13delegateModel(
    QQuickGraphsItem::MultiAxis *self) {
  return self->delegateModel;
}

//  writes the data member QQmlComponent *
//      QQuickGraphsItem::MultiAxis::delegateModel
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem9MultiAxis13delegateModel(
    QQuickGraphsItem::MultiAxis *self,
    QQmlComponent *value) {
  self->delegateModel = value;
}

//  reads the data member QQuick3DModel * QQuickGraphsItem::MultiAxis::grid
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsItem9MultiAxis4grid(
    QQuickGraphsItem::MultiAxis *self) {
  return self->grid;
}

//  writes the data member QQuick3DModel * QQuickGraphsItem::MultiAxis::grid
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem9MultiAxis4grid(
    QQuickGraphsItem::MultiAxis *self,
    QQuick3DModel *value) {
  self->grid = value;
}

//  reads the data member qsizetype QQuickGraphsItem::MultiAxis::seriesIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_16QQuickGraphsItem9MultiAxis11seriesIndex(
    QQuickGraphsItem::MultiAxis *self) {
  return self->seriesIndex;
}

//  writes the data member qsizetype QQuickGraphsItem::MultiAxis::seriesIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem9MultiAxis11seriesIndex(
    QQuickGraphsItem::MultiAxis *self,
    qsizetype value) {
  self->seriesIndex = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  QList<QQuickGraphsItem::MultiAxis>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsItem::MultiAxis> *ritual_list_make_QQuickGraphsItem__MultiAxis() {
  return new QList<QQuickGraphsItem::MultiAxis>();
}

//  void QList<QQuickGraphsItem::MultiAxis>::append(const
//      QQuickGraphsItem::MultiAxis &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsItem__MultiAxis(
    QList<QQuickGraphsItem::MultiAxis> *self,
    const QQuickGraphsItem::MultiAxis *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsItem::MultiAxis>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsItem__MultiAxis(
    const QList<QQuickGraphsItem::MultiAxis> *self) {
  return self->size();
}

//  const QQuickGraphsItem::MultiAxis
//      &QList<QQuickGraphsItem::MultiAxis>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsItem::MultiAxis *ritual_list_at_QQuickGraphsItem__MultiAxis(
    const QList<QQuickGraphsItem::MultiAxis> *self,
    long long index) {
  return new QQuickGraphsItem::MultiAxis(self->at(index));
}

//  QList<QQuickGraphsItem::MultiAxis>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsItem__MultiAxis(
    QList<QQuickGraphsItem::MultiAxis> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  QQuickGraphsItem::MultiAxis::~MultiAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickGraphsItem9MultiAxisD1Ev(
    QQuickGraphsItem::MultiAxis *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of QQuickGraphsItem::MultiAxis, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsItem_MultiAxis() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsItem::MultiAxis>());
}

//  the QMetaType of QList<QQuickGraphsItem::MultiAxis>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsItem__MultiAxis() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsItem::MultiAxis>>());
}

//  the QMetaSequence of QList<QQuickGraphsItem::MultiAxis>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsItem__MultiAxis() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsItem::MultiAxis>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
