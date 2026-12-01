//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>

//  Qt3DExtras::QTextureAtlasData::Update::Update()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasData::Update *ritual_ZN10Qt3DExtras17QTextureAtlasData6UpdateC1Ev() {
  return new Qt3DExtras::QTextureAtlasData::Update();
}

//  reads the data member AtlasTexture
//      Qt3DExtras::QTextureAtlasData::Update::textureInfo
extern "C" Q_DECL_EXPORT
Qt3DExtras::AtlasTexture *ritual_get_10Qt3DExtras17QTextureAtlasData6Update11textureInfo(
    Qt3DExtras::QTextureAtlasData::Update *self) {
  return &self->textureInfo;
}

//  writes the data member AtlasTexture
//      Qt3DExtras::QTextureAtlasData::Update::textureInfo
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras17QTextureAtlasData6Update11textureInfo(
    Qt3DExtras::QTextureAtlasData::Update *self,
    const Qt3DExtras::AtlasTexture *value) {
  self->textureInfo = *value;
}

//  reads the data member QImage Qt3DExtras::QTextureAtlasData::Update::image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_10Qt3DExtras17QTextureAtlasData6Update5image(
    Qt3DExtras::QTextureAtlasData::Update *self) {
  return &self->image;
}

//  writes the data member QImage
//      Qt3DExtras::QTextureAtlasData::Update::image
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras17QTextureAtlasData6Update5image(
    Qt3DExtras::QTextureAtlasData::Update *self,
    const QImage *value) {
  self->image = *value;
}
