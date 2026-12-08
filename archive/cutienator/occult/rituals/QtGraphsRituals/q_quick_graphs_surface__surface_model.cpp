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
#include <QtGui/qvectornd.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  QQuickGraphsSurface::SurfaceModel::SurfaceModel()
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::SurfaceModel *ritual_ZN19QQuickGraphsSurface12SurfaceModelC1Ev() {
  return new QQuickGraphsSurface::SurfaceModel();
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::model
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsSurface12SurfaceModel5model(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->model;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::model
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel5model(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DModel *value) {
  self->model = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::gridModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsSurface12SurfaceModel9gridModel(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->gridModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::gridModel
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel9gridModel(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DModel *value) {
  self->gridModel = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::sliceModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsSurface12SurfaceModel10sliceModel(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->sliceModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::sliceModel
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel10sliceModel(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DModel *value) {
  self->sliceModel = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::sliceGridModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsSurface12SurfaceModel14sliceGridModel(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->sliceGridModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::sliceGridModel
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel14sliceGridModel(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DModel *value) {
  self->sliceGridModel = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::fillModel
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsSurface12SurfaceModel9fillModel(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->fillModel;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsSurface::SurfaceModel::fillModel
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel9fillModel(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DModel *value) {
  self->fillModel = value;
}

//  reads the data member QList<QVector4D>
//      QQuickGraphsSurface::SurfaceModel::heights
extern "C" Q_DECL_EXPORT
QList<QVector4D> *ritual_get_19QQuickGraphsSurface12SurfaceModel7heights(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->heights;
}

//  writes the data member QList<QVector4D>
//      QQuickGraphsSurface::SurfaceModel::heights
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel7heights(
    QQuickGraphsSurface::SurfaceModel *self,
    const QList<QVector4D> *value) {
  self->heights = *value;
}

//  reads the data member QList<quint32>
//      QQuickGraphsSurface::SurfaceModel::indices
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_19QQuickGraphsSurface12SurfaceModel7indices(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->indices;
}

//  writes the data member QList<quint32>
//      QQuickGraphsSurface::SurfaceModel::indices
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel7indices(
    QQuickGraphsSurface::SurfaceModel *self,
    const QList<unsigned int> *value) {
  self->indices = *value;
}

//  reads the data member QList<quint32>
//      QQuickGraphsSurface::SurfaceModel::gridIndices
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_19QQuickGraphsSurface12SurfaceModel11gridIndices(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->gridIndices;
}

//  writes the data member QList<quint32>
//      QQuickGraphsSurface::SurfaceModel::gridIndices
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel11gridIndices(
    QQuickGraphsSurface::SurfaceModel *self,
    const QList<unsigned int> *value) {
  self->gridIndices = *value;
}

//  reads the data member QSurface3DSeries *
//      QQuickGraphsSurface::SurfaceModel::series
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_get_19QQuickGraphsSurface12SurfaceModel6series(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->series;
}

//  writes the data member QSurface3DSeries *
//      QQuickGraphsSurface::SurfaceModel::series
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel6series(
    QQuickGraphsSurface::SurfaceModel *self,
    QSurface3DSeries *value) {
  self->series = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsSurface::SurfaceModel::gradientTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_19QQuickGraphsSurface12SurfaceModel15gradientTexture(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->gradientTexture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsSurface::SurfaceModel::gradientTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel15gradientTexture(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DTexture *value) {
  self->gradientTexture = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsSurface::SurfaceModel::texture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_19QQuickGraphsSurface12SurfaceModel7texture(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->texture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsSurface::SurfaceModel::texture
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel7texture(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DTexture *value) {
  self->texture = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsSurface::SurfaceModel::heightTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_19QQuickGraphsSurface12SurfaceModel13heightTexture(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->heightTexture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsSurface::SurfaceModel::heightTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel13heightTexture(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DTexture *value) {
  self->heightTexture = value;
}

//  reads the data member QQuick3DCustomMaterial *
//      QQuickGraphsSurface::SurfaceModel::customMaterial
extern "C" Q_DECL_EXPORT
QQuick3DCustomMaterial *ritual_get_19QQuickGraphsSurface12SurfaceModel14customMaterial(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->customMaterial;
}

//  writes the data member QQuick3DCustomMaterial *
//      QQuickGraphsSurface::SurfaceModel::customMaterial
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel14customMaterial(
    QQuickGraphsSurface::SurfaceModel *self,
    QQuick3DCustomMaterial *value) {
  self->customMaterial = value;
}

//  reads the data member qsizetype
//      QQuickGraphsSurface::SurfaceModel::columnCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsSurface12SurfaceModel11columnCount(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->columnCount;
}

//  writes the data member qsizetype
//      QQuickGraphsSurface::SurfaceModel::columnCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel11columnCount(
    QQuickGraphsSurface::SurfaceModel *self,
    qsizetype value) {
  self->columnCount = value;
}

//  reads the data member qsizetype
//      QQuickGraphsSurface::SurfaceModel::rowCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsSurface12SurfaceModel8rowCount(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->rowCount;
}

//  writes the data member qsizetype
//      QQuickGraphsSurface::SurfaceModel::rowCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel8rowCount(
    QQuickGraphsSurface::SurfaceModel *self,
    qsizetype value) {
  self->rowCount = value;
}

//  reads the data member bool QQuickGraphsSurface::SurfaceModel::picked
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsSurface12SurfaceModel6picked(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->picked;
}

//  writes the data member bool QQuickGraphsSurface::SurfaceModel::picked
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel6picked(
    QQuickGraphsSurface::SurfaceModel *self,
    bool value) {
  self->picked = value;
}

//  reads the data member QVector3D
//      QQuickGraphsSurface::SurfaceModel::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuickGraphsSurface12SurfaceModel9boundsMin(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D
//      QQuickGraphsSurface::SurfaceModel::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel9boundsMin(
    QQuickGraphsSurface::SurfaceModel *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D
//      QQuickGraphsSurface::SurfaceModel::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuickGraphsSurface12SurfaceModel9boundsMax(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D
//      QQuickGraphsSurface::SurfaceModel::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel9boundsMax(
    QQuickGraphsSurface::SurfaceModel *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  reads the data member QRect
//      QQuickGraphsSurface::SurfaceModel::sampleSpace
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QQuickGraphsSurface12SurfaceModel11sampleSpace(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->sampleSpace;
}

//  writes the data member QRect
//      QQuickGraphsSurface::SurfaceModel::sampleSpace
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel11sampleSpace(
    QQuickGraphsSurface::SurfaceModel *self,
    const QRect *value) {
  self->sampleSpace = *value;
}

//  reads the data member bool QQuickGraphsSurface::SurfaceModel::ascendingX
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsSurface12SurfaceModel10ascendingX(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->ascendingX;
}

//  writes the data member bool QQuickGraphsSurface::SurfaceModel::ascendingX
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel10ascendingX(
    QQuickGraphsSurface::SurfaceModel *self,
    bool value) {
  self->ascendingX = value;
}

//  reads the data member bool QQuickGraphsSurface::SurfaceModel::ascendingZ
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsSurface12SurfaceModel10ascendingZ(
    QQuickGraphsSurface::SurfaceModel *self) {
  return self->ascendingZ;
}

//  writes the data member bool QQuickGraphsSurface::SurfaceModel::ascendingZ
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel10ascendingZ(
    QQuickGraphsSurface::SurfaceModel *self,
    bool value) {
  self->ascendingZ = value;
}

//  QList<QQuickGraphsSurface::SurfaceModel *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsSurface::SurfaceModel *> *ritual_list_make_QQuickGraphsSurface__SurfaceModel_ptr() {
  return new QList<QQuickGraphsSurface::SurfaceModel *>();
}

//  void QList<QQuickGraphsSurface::SurfaceModel *>::append(const
//      QQuickGraphsSurface::SurfaceModel * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsSurface__SurfaceModel_ptr(
    QList<QQuickGraphsSurface::SurfaceModel *> *self,
    QQuickGraphsSurface::SurfaceModel *element) {
  self->append(element);
}

//  qsizetype QList<QQuickGraphsSurface::SurfaceModel *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsSurface__SurfaceModel_ptr(
    const QList<QQuickGraphsSurface::SurfaceModel *> *self) {
  return self->size();
}

//  const QQuickGraphsSurface::SurfaceModel *
//      &QList<QQuickGraphsSurface::SurfaceModel *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::SurfaceModel *ritual_list_at_QQuickGraphsSurface__SurfaceModel_ptr(
    const QList<QQuickGraphsSurface::SurfaceModel *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickGraphsSurface::SurfaceModel *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsSurface__SurfaceModel_ptr(
    QList<QQuickGraphsSurface::SurfaceModel *> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  QQuickGraphsSurface::SurfaceModel::~SurfaceModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsSurface12SurfaceModelD1Ev(
    QQuickGraphsSurface::SurfaceModel *self) {
  delete self;
}

//  reads the data member QList<SurfaceVertex>
//      QQuickGraphsSurface::SurfaceModel::vertices
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsSurface::SurfaceVertex> *ritual_get_19QQuickGraphsSurface12SurfaceModel8vertices(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->vertices;
}

//  writes the data member QList<SurfaceVertex>
//      QQuickGraphsSurface::SurfaceModel::vertices
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel8vertices(
    QQuickGraphsSurface::SurfaceModel *self,
    const QList<QQuickGraphsSurface::SurfaceVertex> *value) {
  self->vertices = *value;
}

//  reads the data member SurfaceVertex
//      QQuickGraphsSurface::SurfaceModel::selectedVertex
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::SurfaceVertex *ritual_get_19QQuickGraphsSurface12SurfaceModel14selectedVertex(
    QQuickGraphsSurface::SurfaceModel *self) {
  return &self->selectedVertex;
}

//  writes the data member SurfaceVertex
//      QQuickGraphsSurface::SurfaceModel::selectedVertex
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface12SurfaceModel14selectedVertex(
    QQuickGraphsSurface::SurfaceModel *self,
    const QQuickGraphsSurface::SurfaceVertex *value) {
  self->selectedVertex = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  the QMetaType of QQuickGraphsSurface::SurfaceModel, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsSurface_SurfaceModel() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsSurface::SurfaceModel>());
}

//  the QMetaType of QList<QQuickGraphsSurface::SurfaceModel *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGraphsSurface__SurfaceModel_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGraphsSurface::SurfaceModel *>>());
}

//  the QMetaSequence of QList<QQuickGraphsSurface::SurfaceModel *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGraphsSurface__SurfaceModel_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGraphsSurface::SurfaceModel *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
