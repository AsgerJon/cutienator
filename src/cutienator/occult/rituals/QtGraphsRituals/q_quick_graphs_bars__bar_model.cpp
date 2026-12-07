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
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QQuickGraphsBars::BarModel::BarModel()
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::BarModel *ritual_ZN16QQuickGraphsBars8BarModelC1Ev() {
  return new QQuickGraphsBars::BarModel();
}

//  reads the data member QQuick3DModel * QQuickGraphsBars::BarModel::model
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsBars8BarModel5model(
    QQuickGraphsBars::BarModel *self) {
  return self->model;
}

//  writes the data member QQuick3DModel * QQuickGraphsBars::BarModel::model
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel5model(
    QQuickGraphsBars::BarModel *self,
    QQuick3DModel *value) {
  self->model = value;
}

//  reads the data member QBarDataItem * QQuickGraphsBars::BarModel::barItem
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_get_16QQuickGraphsBars8BarModel7barItem(
    QQuickGraphsBars::BarModel *self) {
  return self->barItem;
}

//  writes the data member QBarDataItem * QQuickGraphsBars::BarModel::barItem
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel7barItem(
    QQuickGraphsBars::BarModel *self,
    QBarDataItem *value) {
  self->barItem = value;
}

//  reads the data member QPoint QQuickGraphsBars::BarModel::coord
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_16QQuickGraphsBars8BarModel5coord(
    QQuickGraphsBars::BarModel *self) {
  return &self->coord;
}

//  writes the data member QPoint QQuickGraphsBars::BarModel::coord
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel5coord(
    QQuickGraphsBars::BarModel *self,
    const QPoint *value) {
  self->coord = *value;
}

//  reads the data member int QQuickGraphsBars::BarModel::visualIndex
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickGraphsBars8BarModel11visualIndex(
    QQuickGraphsBars::BarModel *self) {
  return self->visualIndex;
}

//  writes the data member int QQuickGraphsBars::BarModel::visualIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel11visualIndex(
    QQuickGraphsBars::BarModel *self,
    int value) {
  self->visualIndex = value;
}

//  reads the data member float QQuickGraphsBars::BarModel::heightValue
extern "C" Q_DECL_EXPORT
float ritual_get_16QQuickGraphsBars8BarModel11heightValue(
    QQuickGraphsBars::BarModel *self) {
  return self->heightValue;
}

//  writes the data member float QQuickGraphsBars::BarModel::heightValue
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel11heightValue(
    QQuickGraphsBars::BarModel *self,
    float value) {
  self->heightValue = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsBars::BarModel::texture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_16QQuickGraphsBars8BarModel7texture(
    QQuickGraphsBars::BarModel *self) {
  return self->texture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsBars::BarModel::texture
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel7texture(
    QQuickGraphsBars::BarModel *self,
    QQuick3DTexture *value) {
  self->texture = value;
}

//  reads the data member BarInstancing *
//      QQuickGraphsBars::BarModel::instancing
extern "C" Q_DECL_EXPORT
BarInstancing *ritual_get_16QQuickGraphsBars8BarModel10instancing(
    QQuickGraphsBars::BarModel *self) {
  return self->instancing;
}

//  writes the data member BarInstancing *
//      QQuickGraphsBars::BarModel::instancing
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel10instancing(
    QQuickGraphsBars::BarModel *self,
    BarInstancing *value) {
  self->instancing = value;
}

//  reads the data member BarInstancing *
//      QQuickGraphsBars::BarModel::selectionInstancing
extern "C" Q_DECL_EXPORT
BarInstancing *ritual_get_16QQuickGraphsBars8BarModel19selectionInstancing(
    QQuickGraphsBars::BarModel *self) {
  return self->selectionInstancing;
}

//  writes the data member BarInstancing *
//      QQuickGraphsBars::BarModel::selectionInstancing
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel19selectionInstancing(
    QQuickGraphsBars::BarModel *self,
    BarInstancing *value) {
  self->selectionInstancing = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsBars::BarModel::selectedModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsBars8BarModel13selectedModel(
    QQuickGraphsBars::BarModel *self) {
  return self->selectedModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsBars::BarModel::selectedModel
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel13selectedModel(
    QQuickGraphsBars::BarModel *self,
    QQuick3DModel *value) {
  self->selectedModel = value;
}

//  reads the data member BarInstancing *
//      QQuickGraphsBars::BarModel::multiSelectionInstancing
extern "C" Q_DECL_EXPORT
BarInstancing *ritual_get_16QQuickGraphsBars8BarModel24multiSelectionInstancing(
    QQuickGraphsBars::BarModel *self) {
  return self->multiSelectionInstancing;
}

//  writes the data member BarInstancing *
//      QQuickGraphsBars::BarModel::multiSelectionInstancing
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel24multiSelectionInstancing(
    QQuickGraphsBars::BarModel *self,
    BarInstancing *value) {
  self->multiSelectionInstancing = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsBars::BarModel::multiSelectedModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsBars8BarModel18multiSelectedModel(
    QQuickGraphsBars::BarModel *self) {
  return self->multiSelectedModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsBars::BarModel::multiSelectedModel
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsBars8BarModel18multiSelectedModel(
    QQuickGraphsBars::BarModel *self,
    QQuick3DModel *value) {
  self->multiSelectedModel = value;
}

//  QList<QQuickGraphsBars::BarModel *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsBars::BarModel *> *ritual_list_make_QQuickGraphsBars__BarModel_ptr() {
  return new QList<QQuickGraphsBars::BarModel *>();
}

//  void QList<QQuickGraphsBars::BarModel *>::append(const
//      QQuickGraphsBars::BarModel * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsBars__BarModel_ptr(
    QList<QQuickGraphsBars::BarModel *> *self,
    QQuickGraphsBars::BarModel *element) {
  self->append(element);
}

//  qsizetype QList<QQuickGraphsBars::BarModel *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsBars__BarModel_ptr(
    const QList<QQuickGraphsBars::BarModel *> *self) {
  return self->size();
}

//  const QQuickGraphsBars::BarModel * &QList<QQuickGraphsBars::BarModel
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsBars::BarModel *ritual_list_at_QQuickGraphsBars__BarModel_ptr(
    const QList<QQuickGraphsBars::BarModel *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickGraphsBars::BarModel *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsBars__BarModel_ptr(
    QList<QQuickGraphsBars::BarModel *> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  QQuickGraphsBars::BarModel::~BarModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickGraphsBars8BarModelD1Ev(
    QQuickGraphsBars::BarModel *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of QQuickGraphsBars::BarModel, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsBars_BarModel() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsBars::BarModel>());
}

//  the QMetaType of QList<QQuickGraphsBars::BarModel *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsBars__BarModel_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsBars::BarModel *>>());
}

//  the QMetaSequence of QList<QQuickGraphsBars::BarModel *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsBars__BarModel_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsBars::BarModel *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
