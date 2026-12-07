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
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQuickGraphsScatter::ScatterModel::ScatterModel()
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::ScatterModel *ritual_ZN19QQuickGraphsScatter12ScatterModelC1Ev() {
  return new QQuickGraphsScatter::ScatterModel();
}

//  reads the data member QList<QQuick3DModel *>
//      QQuickGraphsScatter::ScatterModel::dataItems
extern "C" Q_DECL_EXPORT
QList<QQuick3DModel *> *ritual_get_19QQuickGraphsScatter12ScatterModel9dataItems(
    QQuickGraphsScatter::ScatterModel *self) {
  return &self->dataItems;
}

//  writes the data member QList<QQuick3DModel *>
//      QQuickGraphsScatter::ScatterModel::dataItems
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel9dataItems(
    QQuickGraphsScatter::ScatterModel *self,
    const QList<QQuick3DModel *> *value) {
  self->dataItems = *value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsScatter::ScatterModel::seriesTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_19QQuickGraphsScatter12ScatterModel13seriesTexture(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->seriesTexture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsScatter::ScatterModel::seriesTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel13seriesTexture(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DTexture *value) {
  self->seriesTexture = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsScatter::ScatterModel::highlightTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_19QQuickGraphsScatter12ScatterModel16highlightTexture(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->highlightTexture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsScatter::ScatterModel::highlightTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel16highlightTexture(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DTexture *value) {
  self->highlightTexture = value;
}

//  reads the data member QScatter3DSeries *
//      QQuickGraphsScatter::ScatterModel::series
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_get_19QQuickGraphsScatter12ScatterModel6series(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->series;
}

//  writes the data member QScatter3DSeries *
//      QQuickGraphsScatter::ScatterModel::series
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel6series(
    QQuickGraphsScatter::ScatterModel *self,
    QScatter3DSeries *value) {
  self->series = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::baseRef
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter12ScatterModel7baseRef(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->baseRef;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::baseRef
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel7baseRef(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DModel *value) {
  self->baseRef = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::selectionRef
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter12ScatterModel12selectionRef(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->selectionRef;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::selectionRef
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel12selectionRef(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DModel *value) {
  self->selectionRef = value;
}

//  reads the data member ScatterInstancing *
//      QQuickGraphsScatter::ScatterModel::instancing
extern "C" Q_DECL_EXPORT
ScatterInstancing *ritual_get_19QQuickGraphsScatter12ScatterModel10instancing(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->instancing;
}

//  writes the data member ScatterInstancing *
//      QQuickGraphsScatter::ScatterModel::instancing
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel10instancing(
    QQuickGraphsScatter::ScatterModel *self,
    ScatterInstancing *value) {
  self->instancing = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::instancingRootItem
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter12ScatterModel18instancingRootItem(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->instancingRootItem;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::instancingRootItem
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel18instancingRootItem(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DModel *value) {
  self->instancingRootItem = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::selectionIndicator
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter12ScatterModel18selectionIndicator(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->selectionIndicator;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::selectionIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel18selectionIndicator(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DModel *value) {
  self->selectionIndicator = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::splineModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter12ScatterModel11splineModel(
    QQuickGraphsScatter::ScatterModel *self) {
  return self->splineModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsScatter::ScatterModel::splineModel
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12ScatterModel11splineModel(
    QQuickGraphsScatter::ScatterModel *self,
    QQuick3DModel *value) {
  self->splineModel = value;
}

//  QList<QQuickGraphsScatter::ScatterModel *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsScatter::ScatterModel *> *ritual_list_make_QQuickGraphsScatter__ScatterModel_ptr() {
  return new QList<QQuickGraphsScatter::ScatterModel *>();
}

//  void QList<QQuickGraphsScatter::ScatterModel *>::append(const
//      QQuickGraphsScatter::ScatterModel * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsScatter__ScatterModel_ptr(
    QList<QQuickGraphsScatter::ScatterModel *> *self,
    QQuickGraphsScatter::ScatterModel *element) {
  self->append(element);
}

//  qsizetype QList<QQuickGraphsScatter::ScatterModel *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsScatter__ScatterModel_ptr(
    const QList<QQuickGraphsScatter::ScatterModel *> *self) {
  return self->size();
}

//  const QQuickGraphsScatter::ScatterModel *
//      &QList<QQuickGraphsScatter::ScatterModel *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::ScatterModel *ritual_list_at_QQuickGraphsScatter__ScatterModel_ptr(
    const QList<QQuickGraphsScatter::ScatterModel *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickGraphsScatter::ScatterModel *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsScatter__ScatterModel_ptr(
    QList<QQuickGraphsScatter::ScatterModel *> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  QQuickGraphsScatter::ScatterModel::~ScatterModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12ScatterModelD1Ev(
    QQuickGraphsScatter::ScatterModel *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  the QMetaType of QQuickGraphsScatter::ScatterModel, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsScatter_ScatterModel() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsScatter::ScatterModel>());
}

//  the QMetaType of QList<QQuickGraphsScatter::ScatterModel *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsScatter__ScatterModel_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsScatter::ScatterModel *>>());
}

//  the QMetaSequence of QList<QQuickGraphsScatter::ScatterModel *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsScatter__ScatterModel_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsScatter::ScatterModel *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
