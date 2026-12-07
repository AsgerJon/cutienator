//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderimage_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderImage::QSSGRenderImage(QSSGRenderGraphObject::Type type)
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_ZN15QSSGRenderImageC1EN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type type) {
  return new QSSGRenderImage(type);
}

//  QSSGRenderImage::~QSSGRenderImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderImageD1Ev(QSSGRenderImage *self) {
  delete self;
}

//  bool QSSGRenderImage::clearDirty()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QSSGRenderImage10clearDirtyEv(QSSGRenderImage *self) {
  return self->clearDirty();
}

//  void QSSGRenderImage::calculateTextureTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderImage25calculateTextureTransformEv(
    QSSGRenderImage *self) {
  self->calculateTextureTransform();
}

//  bool QSSGRenderImage::isImageTransformIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderImage24isImageTransformIdentityEv(
    const QSSGRenderImage *self) {
  return self->isImageTransformIdentity();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrendererutil_p.h>
#include <QtGui/qvectornd.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#include <QtGui/qmatrix4x4.h>

//  reads the data member QSSGRenderGraphObject * QSSGRenderImage::m_parent
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_get_15QSSGRenderImage8m_parent(
    QSSGRenderImage *self) {
  return self->m_parent;
}

//  writes the data member QSSGRenderGraphObject * QSSGRenderImage::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage8m_parent(
    QSSGRenderImage *self,
    QSSGRenderGraphObject *value) {
  self->m_parent = value;
}

//  reads the data member QSSGRenderPath QSSGRenderImage::m_imagePath
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_get_15QSSGRenderImage11m_imagePath(
    QSSGRenderImage *self) {
  return &self->m_imagePath;
}

//  writes the data member QSSGRenderPath QSSGRenderImage::m_imagePath
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage11m_imagePath(
    QSSGRenderImage *self,
    const QSSGRenderPath *value) {
  self->m_imagePath = *value;
}

//  reads the data member QSGTexture * QSSGRenderImage::m_qsgTexture
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_get_15QSSGRenderImage12m_qsgTexture(
    QSSGRenderImage *self) {
  return self->m_qsgTexture;
}

//  writes the data member QSGTexture * QSSGRenderImage::m_qsgTexture
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage12m_qsgTexture(
    QSSGRenderImage *self,
    QSGTexture *value) {
  self->m_qsgTexture = value;
}

//  reads the data member QSSGRenderTextureData *
//      QSSGRenderImage::m_rawTextureData
extern "C" Q_DECL_EXPORT
QSSGRenderTextureData *ritual_get_15QSSGRenderImage16m_rawTextureData(
    QSSGRenderImage *self) {
  return self->m_rawTextureData;
}

//  writes the data member QSSGRenderTextureData *
//      QSSGRenderImage::m_rawTextureData
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage16m_rawTextureData(
    QSSGRenderImage *self,
    QSSGRenderTextureData *value) {
  self->m_rawTextureData = value;
}

//  reads the data member QSSGRenderExtension *
//      QSSGRenderImage::m_extensionsSource
extern "C" Q_DECL_EXPORT
QSSGRenderExtension *ritual_get_15QSSGRenderImage18m_extensionsSource(
    QSSGRenderImage *self) {
  return self->m_extensionsSource;
}

//  writes the data member QSSGRenderExtension *
//      QSSGRenderImage::m_extensionsSource
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage18m_extensionsSource(
    QSSGRenderImage *self,
    QSSGRenderExtension *value) {
  self->m_extensionsSource = value;
}

//  reads the data member Flags QSSGRenderImage::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderImage7m_flags(QSSGRenderImage *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QSSGRenderImage::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage7m_flags(QSSGRenderImage *self, int value) {
  self->m_flags = QFlags<QSSGRenderImage::Flag>::fromInt(value);
}

//  reads the data member QVector2D QSSGRenderImage::m_scale
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_15QSSGRenderImage7m_scale(QSSGRenderImage *self) {
  return &self->m_scale;
}

//  writes the data member QVector2D QSSGRenderImage::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage7m_scale(
    QSSGRenderImage *self,
    const QVector2D *value) {
  self->m_scale = *value;
}

//  reads the data member QVector2D QSSGRenderImage::m_pivot
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_15QSSGRenderImage7m_pivot(QSSGRenderImage *self) {
  return &self->m_pivot;
}

//  writes the data member QVector2D QSSGRenderImage::m_pivot
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage7m_pivot(
    QSSGRenderImage *self,
    const QVector2D *value) {
  self->m_pivot = *value;
}

//  reads the data member QVector2D QSSGRenderImage::m_position
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_15QSSGRenderImage10m_position(QSSGRenderImage *self) {
  return &self->m_position;
}

//  writes the data member QVector2D QSSGRenderImage::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage10m_position(
    QSSGRenderImage *self,
    const QVector2D *value) {
  self->m_position = *value;
}

//  reads the data member float QSSGRenderImage::m_rotation
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderImage10m_rotation(QSSGRenderImage *self) {
  return self->m_rotation;
}

//  writes the data member float QSSGRenderImage::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage10m_rotation(
    QSSGRenderImage *self,
    float value) {
  self->m_rotation = value;
}

//  reads the data member bool QSSGRenderImage::m_flipU
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderImage7m_flipU(QSSGRenderImage *self) {
  return self->m_flipU;
}

//  writes the data member bool QSSGRenderImage::m_flipU
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage7m_flipU(
    QSSGRenderImage *self,
    bool value) {
  self->m_flipU = value;
}

//  reads the data member bool QSSGRenderImage::m_flipV
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderImage7m_flipV(QSSGRenderImage *self) {
  return self->m_flipV;
}

//  writes the data member bool QSSGRenderImage::m_flipV
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage7m_flipV(
    QSSGRenderImage *self,
    bool value) {
  self->m_flipV = value;
}

//  reads the data member int QSSGRenderImage::m_indexUV
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderImage9m_indexUV(QSSGRenderImage *self) {
  return self->m_indexUV;
}

//  writes the data member int QSSGRenderImage::m_indexUV
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage9m_indexUV(
    QSSGRenderImage *self,
    int value) {
  self->m_indexUV = value;
}

//  reads the data member MappingModes QSSGRenderImage::m_mappingMode
extern "C" Q_DECL_EXPORT
QSSGRenderImage::MappingModes ritual_get_15QSSGRenderImage13m_mappingMode(
    QSSGRenderImage *self) {
  return self->m_mappingMode;
}

//  writes the data member MappingModes QSSGRenderImage::m_mappingMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage13m_mappingMode(
    QSSGRenderImage *self,
    QSSGRenderImage::MappingModes value) {
  self->m_mappingMode = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderImage::m_horizontalTilingMode
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_15QSSGRenderImage22m_horizontalTilingMode(
    QSSGRenderImage *self) {
  return self->m_horizontalTilingMode;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderImage::m_horizontalTilingMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage22m_horizontalTilingMode(
    QSSGRenderImage *self,
    QSSGRenderTextureCoordOp value) {
  self->m_horizontalTilingMode = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderImage::m_verticalTilingMode
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_15QSSGRenderImage20m_verticalTilingMode(
    QSSGRenderImage *self) {
  return self->m_verticalTilingMode;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderImage::m_verticalTilingMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage20m_verticalTilingMode(
    QSSGRenderImage *self,
    QSSGRenderTextureCoordOp value) {
  self->m_verticalTilingMode = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderImage::m_depthTilingMode
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_15QSSGRenderImage17m_depthTilingMode(
    QSSGRenderImage *self) {
  return self->m_depthTilingMode;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderImage::m_depthTilingMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage17m_depthTilingMode(
    QSSGRenderImage *self,
    QSSGRenderTextureCoordOp value) {
  self->m_depthTilingMode = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderImage::m_magFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_15QSSGRenderImage15m_magFilterType(
    QSSGRenderImage *self) {
  return self->m_magFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderImage::m_magFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage15m_magFilterType(
    QSSGRenderImage *self,
    QSSGRenderTextureFilterOp value) {
  self->m_magFilterType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderImage::m_minFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_15QSSGRenderImage15m_minFilterType(
    QSSGRenderImage *self) {
  return self->m_minFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderImage::m_minFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage15m_minFilterType(
    QSSGRenderImage *self,
    QSSGRenderTextureFilterOp value) {
  self->m_minFilterType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderImage::m_mipFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_15QSSGRenderImage15m_mipFilterType(
    QSSGRenderImage *self) {
  return self->m_mipFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderImage::m_mipFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage15m_mipFilterType(
    QSSGRenderImage *self,
    QSSGRenderTextureFilterOp value) {
  self->m_mipFilterType = value;
}

//  reads the data member QSSGRenderTextureFormat QSSGRenderImage::m_format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_15QSSGRenderImage8m_format(
    QSSGRenderImage *self) {
  return &self->m_format;
}

//  writes the data member QSSGRenderTextureFormat QSSGRenderImage::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage8m_format(
    QSSGRenderImage *self,
    const QSSGRenderTextureFormat *value) {
  self->m_format = *value;
}

//  reads the data member bool QSSGRenderImage::m_generateMipmaps
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderImage17m_generateMipmaps(QSSGRenderImage *self) {
  return self->m_generateMipmaps;
}

//  writes the data member bool QSSGRenderImage::m_generateMipmaps
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage17m_generateMipmaps(
    QSSGRenderImage *self,
    bool value) {
  self->m_generateMipmaps = value;
}

//  reads the data member QMatrix4x4 QSSGRenderImage::m_textureTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_15QSSGRenderImage18m_textureTransform(
    QSSGRenderImage *self) {
  return &self->m_textureTransform;
}

//  writes the data member QMatrix4x4 QSSGRenderImage::m_textureTransform
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderImage18m_textureTransform(
    QSSGRenderImage *self,
    const QMatrix4x4 *value) {
  self->m_textureTransform = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderImage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderImage() {
  return new QMetaType(QMetaType::fromType<QSSGRenderImage>());
}
