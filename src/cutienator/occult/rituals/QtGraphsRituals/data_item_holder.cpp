//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/scatterinstancing_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/scatterinstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  DataItemHolder::~DataItemHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN14DataItemHolderD1Ev(DataItemHolder *self) {
  delete self;
}

//  QList<DataItemHolder>::QList()
extern "C" Q_DECL_EXPORT
QList<DataItemHolder> *ritual_list_make_DataItemHolder() {
  return new QList<DataItemHolder>();
}

//  void QList<DataItemHolder>::append(const DataItemHolder &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DataItemHolder(
    QList<DataItemHolder> *self,
    const DataItemHolder *element) {
  self->append(*element);
}

//  qsizetype QList<DataItemHolder>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DataItemHolder(
    const QList<DataItemHolder> *self) {
  return self->size();
}

//  const DataItemHolder &QList<DataItemHolder>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DataItemHolder *ritual_list_at_DataItemHolder(
    const QList<DataItemHolder> *self,
    long long index) {
  return new DataItemHolder(self->at(index));
}

//  QList<DataItemHolder>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DataItemHolder(QList<DataItemHolder> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>

//  DataItemHolder::DataItemHolder()
extern "C" Q_DECL_EXPORT
DataItemHolder *ritual_ZN14DataItemHolderC1Ev() {
  return new DataItemHolder();
}

//  DataItemHolder::DataItemHolder(const DataItemHolder &other)
extern "C" Q_DECL_EXPORT
DataItemHolder *ritual_ZN14DataItemHolderC1ERKS_(
    const DataItemHolder *other) {
  return new DataItemHolder(*other);
}

//  reads the data member QVector3D DataItemHolder::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14DataItemHolder8position(DataItemHolder *self) {
  return &self->position;
}

//  writes the data member QVector3D DataItemHolder::position
extern "C" Q_DECL_EXPORT
void ritual_set_14DataItemHolder8position(
    DataItemHolder *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QQuaternion DataItemHolder::rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_14DataItemHolder8rotation(DataItemHolder *self) {
  return &self->rotation;
}

//  writes the data member QQuaternion DataItemHolder::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_14DataItemHolder8rotation(
    DataItemHolder *self,
    const QQuaternion *value) {
  self->rotation = *value;
}

//  reads the data member QVector3D DataItemHolder::scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14DataItemHolder5scale(DataItemHolder *self) {
  return &self->scale;
}

//  writes the data member QVector3D DataItemHolder::scale
extern "C" Q_DECL_EXPORT
void ritual_set_14DataItemHolder5scale(
    DataItemHolder *self,
    const QVector3D *value) {
  self->scale = *value;
}

//  reads the data member bool DataItemHolder::hide
extern "C" Q_DECL_EXPORT
bool ritual_get_14DataItemHolder4hide(DataItemHolder *self) {
  return self->hide;
}

//  writes the data member bool DataItemHolder::hide
extern "C" Q_DECL_EXPORT
void ritual_set_14DataItemHolder4hide(DataItemHolder *self, bool value) {
  self->hide = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
