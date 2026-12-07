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

//  QQuickGraphsItem::Volume::Volume()
extern "C" Q_DECL_EXPORT
QQuickGraphsItem::Volume *ritual_ZN16QQuickGraphsItem6VolumeC1Ev() {
  return new QQuickGraphsItem::Volume();
}

//  reads the data member QQuick3DModel * QQuickGraphsItem::Volume::model
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsItem6Volume5model(
    QQuickGraphsItem::Volume *self) {
  return self->model;
}

//  writes the data member QQuick3DModel * QQuickGraphsItem::Volume::model
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume5model(
    QQuickGraphsItem::Volume *self,
    QQuick3DModel *value) {
  self->model = value;
}

//  reads the data member QQuick3DTexture * QQuickGraphsItem::Volume::texture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_16QQuickGraphsItem6Volume7texture(
    QQuickGraphsItem::Volume *self) {
  return self->texture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsItem::Volume::texture
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume7texture(
    QQuickGraphsItem::Volume *self,
    QQuick3DTexture *value) {
  self->texture = value;
}

//  reads the data member QQuick3DTextureData *
//      QQuickGraphsItem::Volume::textureData
extern "C" Q_DECL_EXPORT
QQuick3DTextureData *ritual_get_16QQuickGraphsItem6Volume11textureData(
    QQuickGraphsItem::Volume *self) {
  return self->textureData;
}

//  writes the data member QQuick3DTextureData *
//      QQuickGraphsItem::Volume::textureData
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume11textureData(
    QQuickGraphsItem::Volume *self,
    QQuick3DTextureData *value) {
  self->textureData = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsItem::Volume::colorTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_16QQuickGraphsItem6Volume12colorTexture(
    QQuickGraphsItem::Volume *self) {
  return self->colorTexture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsItem::Volume::colorTexture
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume12colorTexture(
    QQuickGraphsItem::Volume *self,
    QQuick3DTexture *value) {
  self->colorTexture = value;
}

//  reads the data member QQuick3DTextureData *
//      QQuickGraphsItem::Volume::colorTextureData
extern "C" Q_DECL_EXPORT
QQuick3DTextureData *ritual_get_16QQuickGraphsItem6Volume16colorTextureData(
    QQuickGraphsItem::Volume *self) {
  return self->colorTextureData;
}

//  writes the data member QQuick3DTextureData *
//      QQuickGraphsItem::Volume::colorTextureData
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume16colorTextureData(
    QQuickGraphsItem::Volume *self,
    QQuick3DTextureData *value) {
  self->colorTextureData = value;
}

//  reads the data member bool QQuickGraphsItem::Volume::updateTextureData
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickGraphsItem6Volume17updateTextureData(
    QQuickGraphsItem::Volume *self) {
  return self->updateTextureData;
}

//  writes the data member bool QQuickGraphsItem::Volume::updateTextureData
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume17updateTextureData(
    QQuickGraphsItem::Volume *self,
    bool value) {
  self->updateTextureData = value;
}

//  reads the data member bool
//      QQuickGraphsItem::Volume::updateColorTextureData
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickGraphsItem6Volume22updateColorTextureData(
    QQuickGraphsItem::Volume *self) {
  return self->updateColorTextureData;
}

//  writes the data member bool
//      QQuickGraphsItem::Volume::updateColorTextureData
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume22updateColorTextureData(
    QQuickGraphsItem::Volume *self,
    bool value) {
  self->updateColorTextureData = value;
}

//  reads the data member bool QQuickGraphsItem::Volume::useHighDefShader
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickGraphsItem6Volume16useHighDefShader(
    QQuickGraphsItem::Volume *self) {
  return self->useHighDefShader;
}

//  writes the data member bool QQuickGraphsItem::Volume::useHighDefShader
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume16useHighDefShader(
    QQuickGraphsItem::Volume *self,
    bool value) {
  self->useHighDefShader = value;
}

//  reads the data member bool QQuickGraphsItem::Volume::drawSlices
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickGraphsItem6Volume10drawSlices(
    QQuickGraphsItem::Volume *self) {
  return self->drawSlices;
}

//  writes the data member bool QQuickGraphsItem::Volume::drawSlices
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume10drawSlices(
    QQuickGraphsItem::Volume *self,
    bool value) {
  self->drawSlices = value;
}

//  reads the data member bool QQuickGraphsItem::Volume::drawSliceFrames
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickGraphsItem6Volume15drawSliceFrames(
    QQuickGraphsItem::Volume *self) {
  return self->drawSliceFrames;
}

//  writes the data member bool QQuickGraphsItem::Volume::drawSliceFrames
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume15drawSliceFrames(
    QQuickGraphsItem::Volume *self,
    bool value) {
  self->drawSliceFrames = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsItem::Volume::sliceFrameX
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsItem6Volume11sliceFrameX(
    QQuickGraphsItem::Volume *self) {
  return self->sliceFrameX;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsItem::Volume::sliceFrameX
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume11sliceFrameX(
    QQuickGraphsItem::Volume *self,
    QQuick3DModel *value) {
  self->sliceFrameX = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsItem::Volume::sliceFrameY
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsItem6Volume11sliceFrameY(
    QQuickGraphsItem::Volume *self) {
  return self->sliceFrameY;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsItem::Volume::sliceFrameY
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume11sliceFrameY(
    QQuickGraphsItem::Volume *self,
    QQuick3DModel *value) {
  self->sliceFrameY = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsItem::Volume::sliceFrameZ
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_16QQuickGraphsItem6Volume11sliceFrameZ(
    QQuickGraphsItem::Volume *self) {
  return self->sliceFrameZ;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsItem::Volume::sliceFrameZ
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume11sliceFrameZ(
    QQuickGraphsItem::Volume *self,
    QQuick3DModel *value) {
  self->sliceFrameZ = value;
}

//  reads the data member QQuick3DTexture *
//      QQuickGraphsItem::Volume::sliceFrameTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_16QQuickGraphsItem6Volume17sliceFrameTexture(
    QQuickGraphsItem::Volume *self) {
  return self->sliceFrameTexture;
}

//  writes the data member QQuick3DTexture *
//      QQuickGraphsItem::Volume::sliceFrameTexture
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickGraphsItem6Volume17sliceFrameTexture(
    QQuickGraphsItem::Volume *self,
    QQuick3DTexture *value) {
  self->sliceFrameTexture = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  QQuickGraphsItem::Volume::~Volume()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickGraphsItem6VolumeD1Ev(QQuickGraphsItem::Volume *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of QQuickGraphsItem::Volume, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsItem_Volume() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsItem::Volume>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
