//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopengltexture.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_texture_mip_level_range,
//  ritual_cute_texture_min_mag_filters and
//  ritual_cute_texture_level_of_detail_range.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtOpenGL/qtopenglglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopengltexture.h>
#include <QtGui/qimage.h>
#include <QtGui/qcolor.h>
#include <QtCore/qdebug.h>
#include <utility>
#include <QtOpenGL/QOpenGLTexture>

//  QOpenGLTexture::QOpenGLTexture(Target target)
extern "C" Q_DECL_EXPORT
QOpenGLTexture *ritual_ZN14QOpenGLTextureC1ENS_6TargetE(
    QOpenGLTexture::Target target) {
  return new QOpenGLTexture(target);
}

//  QOpenGLTexture::QOpenGLTexture(const QImage &image, MipMapGeneration
//      genMipMaps)
extern "C" Q_DECL_EXPORT
QOpenGLTexture *ritual_ZN14QOpenGLTextureC1ERK6QImageNS_16MipMapGenerationE(
    const QImage *image,
    QOpenGLTexture::MipMapGeneration genMipMaps) {
  return new QOpenGLTexture(*image, genMipMaps);
}

//  QOpenGLTexture::~QOpenGLTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTextureD1Ev(QOpenGLTexture *self) {
  delete self;
}

//  Target QOpenGLTexture::target() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::Target ritual_ZNK14QOpenGLTexture6targetEv(
    const QOpenGLTexture *self) {
  return self->target();
}

//  bool QOpenGLTexture::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QOpenGLTexture6createEv(QOpenGLTexture *self) {
  return self->create();
}

//  void QOpenGLTexture::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7destroyEv(QOpenGLTexture *self) {
  self->destroy();
}

//  bool QOpenGLTexture::isCreated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QOpenGLTexture9isCreatedEv(const QOpenGLTexture *self) {
  return self->isCreated();
}

//  GLuint QOpenGLTexture::textureId() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK14QOpenGLTexture9textureIdEv(const QOpenGLTexture *self) {
  return self->textureId();
}

//  void QOpenGLTexture::bind()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture4bindEv(QOpenGLTexture *self) {
  self->bind();
}

//  void QOpenGLTexture::bind(uint unit, TextureUnitReset reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture4bindEjNS_16TextureUnitResetE(
    QOpenGLTexture *self,
    uint unit,
    QOpenGLTexture::TextureUnitReset reset) {
  self->bind(unit, reset);
}

//  void QOpenGLTexture::release()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7releaseEv(QOpenGLTexture *self) {
  self->release();
}

//  void QOpenGLTexture::release(uint unit, TextureUnitReset reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7releaseEjNS_16TextureUnitResetE(
    QOpenGLTexture *self,
    uint unit,
    QOpenGLTexture::TextureUnitReset reset) {
  self->release(unit, reset);
}

//  bool QOpenGLTexture::isBound() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QOpenGLTexture7isBoundEv(const QOpenGLTexture *self) {
  return self->isBound();
}

//  bool QOpenGLTexture::isBound(uint unit)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QOpenGLTexture7isBoundEj(QOpenGLTexture *self, uint unit) {
  return self->isBound(unit);
}

//  GLuint QOpenGLTexture::boundTextureId(BindingTarget target)
extern "C" Q_DECL_EXPORT
GLuint ritual_ZN14QOpenGLTexture14boundTextureIdENS_13BindingTargetE(
    QOpenGLTexture::BindingTarget target) {
  return QOpenGLTexture::boundTextureId(target);
}

//  GLuint QOpenGLTexture::boundTextureId(uint unit, BindingTarget target)
extern "C" Q_DECL_EXPORT
GLuint ritual_ZN14QOpenGLTexture14boundTextureIdEjNS_13BindingTargetE(
    uint unit,
    QOpenGLTexture::BindingTarget target) {
  return QOpenGLTexture::boundTextureId(unit, target);
}

//  void QOpenGLTexture::setFormat(TextureFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture9setFormatENS_13TextureFormatE(
    QOpenGLTexture *self,
    QOpenGLTexture::TextureFormat format) {
  self->setFormat(format);
}

//  TextureFormat QOpenGLTexture::format() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::TextureFormat ritual_ZNK14QOpenGLTexture6formatEv(
    const QOpenGLTexture *self) {
  return self->format();
}

//  void QOpenGLTexture::setSize(int width, int height, int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setSizeEiii(
    QOpenGLTexture *self,
    int width,
    int height,
    int depth) {
  self->setSize(width, height, depth);
}

//  int QOpenGLTexture::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture5widthEv(const QOpenGLTexture *self) {
  return self->width();
}

//  int QOpenGLTexture::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture6heightEv(const QOpenGLTexture *self) {
  return self->height();
}

//  int QOpenGLTexture::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture5depthEv(const QOpenGLTexture *self) {
  return self->depth();
}

//  void QOpenGLTexture::setMipLevels(int levels)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture12setMipLevelsEi(
    QOpenGLTexture *self,
    int levels) {
  self->setMipLevels(levels);
}

//  int QOpenGLTexture::mipLevels() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture9mipLevelsEv(const QOpenGLTexture *self) {
  return self->mipLevels();
}

//  int QOpenGLTexture::maximumMipLevels() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture16maximumMipLevelsEv(
    const QOpenGLTexture *self) {
  return self->maximumMipLevels();
}

//  void QOpenGLTexture::setLayers(int layers)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture9setLayersEi(
    QOpenGLTexture *self,
    int layers) {
  self->setLayers(layers);
}

//  int QOpenGLTexture::layers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture6layersEv(const QOpenGLTexture *self) {
  return self->layers();
}

//  int QOpenGLTexture::faces() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture5facesEv(const QOpenGLTexture *self) {
  return self->faces();
}

//  void QOpenGLTexture::setSamples(int samples)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture10setSamplesEi(
    QOpenGLTexture *self,
    int samples) {
  self->setSamples(samples);
}

//  int QOpenGLTexture::samples() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture7samplesEv(const QOpenGLTexture *self) {
  return self->samples();
}

//  void QOpenGLTexture::setFixedSamplePositions(bool fixed)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture23setFixedSamplePositionsEb(
    QOpenGLTexture *self,
    bool fixed) {
  self->setFixedSamplePositions(fixed);
}

//  bool QOpenGLTexture::isFixedSamplePositions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QOpenGLTexture22isFixedSamplePositionsEv(
    const QOpenGLTexture *self) {
  return self->isFixedSamplePositions();
}

//  void QOpenGLTexture::allocateStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture15allocateStorageEv(QOpenGLTexture *self) {
  self->allocateStorage();
}

//  void QOpenGLTexture::allocateStorage(PixelFormat pixelFormat, PixelType
//      pixelType)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture15allocateStorageENS_11PixelFormatENS_9PixelTypeE(
    QOpenGLTexture *self,
    QOpenGLTexture::PixelFormat pixelFormat,
    QOpenGLTexture::PixelType pixelType) {
  self->allocateStorage(pixelFormat, pixelType);
}

//  bool QOpenGLTexture::isStorageAllocated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QOpenGLTexture18isStorageAllocatedEv(
    const QOpenGLTexture *self) {
  return self->isStorageAllocated();
}

//  QOpenGLTexture *QOpenGLTexture::createTextureView(Target target,
//      TextureFormat viewFormat, int minimumMipmapLevel, int
//      maximumMipmapLevel, int minimumLayer, int maximumLayer) const
extern "C" Q_DECL_EXPORT
QOpenGLTexture *ritual_ZNK14QOpenGLTexture17createTextureViewENS_6TargetENS_13TextureFormatEiiii(
    const QOpenGLTexture *self,
    QOpenGLTexture::Target target,
    QOpenGLTexture::TextureFormat viewFormat,
    int minimumMipmapLevel,
    int maximumMipmapLevel,
    int minimumLayer,
    int maximumLayer) {
  return self->createTextureView(
      target,
      viewFormat,
      minimumMipmapLevel,
      maximumMipmapLevel,
      minimumLayer,
      maximumLayer);
}

//  bool QOpenGLTexture::isTextureView() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QOpenGLTexture13isTextureViewEv(
    const QOpenGLTexture *self) {
  return self->isTextureView();
}

//  void QOpenGLTexture::setData(int mipLevel, int layer, CubeMapFace
//      cubeFace, PixelFormat sourceFormat, PixelType sourceType, const void
//      *data, const QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiNS_11CubeMapFaceENS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int layer,
    QOpenGLTexture::CubeMapFace cubeFace,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      mipLevel,
      layer,
      cubeFace,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setData(int mipLevel, int layer, int layerCount,
//      CubeMapFace cubeFace, PixelFormat sourceFormat, PixelType sourceType,
//      const void *data, const QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiiNS_11CubeMapFaceENS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int layer,
    int layerCount,
    QOpenGLTexture::CubeMapFace cubeFace,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      mipLevel,
      layer,
      layerCount,
      cubeFace,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setData(int mipLevel, int layer, PixelFormat
//      sourceFormat, PixelType sourceType, const void *data, const
//      QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiNS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int layer,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(mipLevel, layer, sourceFormat, sourceType, data, options);
}

//  void QOpenGLTexture::setData(int mipLevel, PixelFormat sourceFormat,
//      PixelType sourceType, const void *data, const
//      QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiNS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(mipLevel, sourceFormat, sourceType, data, options);
}

//  void QOpenGLTexture::setData(PixelFormat sourceFormat, PixelType
//      sourceType, const void *data, const QOpenGLPixelTransferOptions
//      *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataENS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(sourceFormat, sourceType, data, options);
}

//  void QOpenGLTexture::setData(int xOffset, int yOffset, int zOffset, int
//      width, int height, int depth, PixelFormat sourceFormat, PixelType
//      sourceType, const void *data, const QOpenGLPixelTransferOptions
//      *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiiiiiNS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int xOffset,
    int yOffset,
    int zOffset,
    int width,
    int height,
    int depth,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      xOffset,
      yOffset,
      zOffset,
      width,
      height,
      depth,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setData(int xOffset, int yOffset, int zOffset, int
//      width, int height, int depth, int mipLevel, PixelFormat sourceFormat,
//      PixelType sourceType, const void *data, const
//      QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiiiiiiNS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int xOffset,
    int yOffset,
    int zOffset,
    int width,
    int height,
    int depth,
    int mipLevel,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      xOffset,
      yOffset,
      zOffset,
      width,
      height,
      depth,
      mipLevel,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setData(int xOffset, int yOffset, int zOffset, int
//      width, int height, int depth, int mipLevel, int layer, PixelFormat
//      sourceFormat, PixelType sourceType, const void *data, const
//      QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiiiiiiiNS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int xOffset,
    int yOffset,
    int zOffset,
    int width,
    int height,
    int depth,
    int mipLevel,
    int layer,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      xOffset,
      yOffset,
      zOffset,
      width,
      height,
      depth,
      mipLevel,
      layer,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setData(int xOffset, int yOffset, int zOffset, int
//      width, int height, int depth, int mipLevel, int layer, CubeMapFace
//      cubeFace, PixelFormat sourceFormat, PixelType sourceType, const void
//      *data, const QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiiiiiiiNS_11CubeMapFaceENS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int xOffset,
    int yOffset,
    int zOffset,
    int width,
    int height,
    int depth,
    int mipLevel,
    int layer,
    QOpenGLTexture::CubeMapFace cubeFace,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      xOffset,
      yOffset,
      zOffset,
      width,
      height,
      depth,
      mipLevel,
      layer,
      cubeFace,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setData(int xOffset, int yOffset, int zOffset, int
//      width, int height, int depth, int mipLevel, int layer, CubeMapFace
//      cubeFace, int layerCount, PixelFormat sourceFormat, PixelType
//      sourceType, const void *data, const QOpenGLPixelTransferOptions
//      *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataEiiiiiiiiNS_11CubeMapFaceEiNS_11PixelFormatENS_9PixelTypeEPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int xOffset,
    int yOffset,
    int zOffset,
    int width,
    int height,
    int depth,
    int mipLevel,
    int layer,
    QOpenGLTexture::CubeMapFace cubeFace,
    int layerCount,
    QOpenGLTexture::PixelFormat sourceFormat,
    QOpenGLTexture::PixelType sourceType,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setData(
      xOffset,
      yOffset,
      zOffset,
      width,
      height,
      depth,
      mipLevel,
      layer,
      cubeFace,
      layerCount,
      sourceFormat,
      sourceType,
      data,
      options);
}

//  void QOpenGLTexture::setCompressedData(int mipLevel, int layer,
//      CubeMapFace cubeFace, int dataSize, const void *data, const
//      QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture17setCompressedDataEiiNS_11CubeMapFaceEiPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int layer,
    QOpenGLTexture::CubeMapFace cubeFace,
    int dataSize,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setCompressedData(
      mipLevel,
      layer,
      cubeFace,
      dataSize,
      data,
      options);
}

//  void QOpenGLTexture::setCompressedData(int mipLevel, int layer, int
//      layerCount, CubeMapFace cubeFace, int dataSize, const void *data,
//      const QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture17setCompressedDataEiiiNS_11CubeMapFaceEiPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int layer,
    int layerCount,
    QOpenGLTexture::CubeMapFace cubeFace,
    int dataSize,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setCompressedData(
      mipLevel,
      layer,
      layerCount,
      cubeFace,
      dataSize,
      data,
      options);
}

//  void QOpenGLTexture::setCompressedData(int mipLevel, int layer, int
//      dataSize, const void *data, const QOpenGLPixelTransferOptions *const
//      options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture17setCompressedDataEiiiPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int layer,
    int dataSize,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setCompressedData(mipLevel, layer, dataSize, data, options);
}

//  void QOpenGLTexture::setCompressedData(int mipLevel, int dataSize, const
//      void *data, const QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture17setCompressedDataEiiPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int mipLevel,
    int dataSize,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setCompressedData(mipLevel, dataSize, data, options);
}

//  void QOpenGLTexture::setCompressedData(int dataSize, const void *data,
//      const QOpenGLPixelTransferOptions *const options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture17setCompressedDataEiPKvPK27QOpenGLPixelTransferOptions(
    QOpenGLTexture *self,
    int dataSize,
    const void *data,
    const QOpenGLPixelTransferOptions *const options) {
  self->setCompressedData(dataSize, data, options);
}

//  void QOpenGLTexture::setData(const QImage &image, MipMapGeneration
//      genMipMaps)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture7setDataERK6QImageNS_16MipMapGenerationE(
    QOpenGLTexture *self,
    const QImage *image,
    QOpenGLTexture::MipMapGeneration genMipMaps) {
  self->setData(*image, genMipMaps);
}

//  bool QOpenGLTexture::hasFeature(Feature feature)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QOpenGLTexture10hasFeatureENS_7FeatureE(
    QOpenGLTexture::Feature feature) {
  return QOpenGLTexture::hasFeature(feature);
}

//  void QOpenGLTexture::setMipBaseLevel(int baseLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture15setMipBaseLevelEi(
    QOpenGLTexture *self,
    int baseLevel) {
  self->setMipBaseLevel(baseLevel);
}

//  int QOpenGLTexture::mipBaseLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture12mipBaseLevelEv(const QOpenGLTexture *self) {
  return self->mipBaseLevel();
}

//  void QOpenGLTexture::setMipMaxLevel(int maxLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setMipMaxLevelEi(
    QOpenGLTexture *self,
    int maxLevel) {
  self->setMipMaxLevel(maxLevel);
}

//  int QOpenGLTexture::mipMaxLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QOpenGLTexture11mipMaxLevelEv(const QOpenGLTexture *self) {
  return self->mipMaxLevel();
}

//  void QOpenGLTexture::setMipLevelRange(int baseLevel, int maxLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture16setMipLevelRangeEii(
    QOpenGLTexture *self,
    int baseLevel,
    int maxLevel) {
  self->setMipLevelRange(baseLevel, maxLevel);
}

//  std::pair<int, int> QOpenGLTexture::mipLevelRange() const
extern "C" Q_DECL_EXPORT
std::pair<int, int> *ritual_ZNK14QOpenGLTexture13mipLevelRangeEv(
    const QOpenGLTexture *self) {
  return new std::pair<int, int>(self->mipLevelRange());
}

//  void QOpenGLTexture::setAutoMipMapGenerationEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture30setAutoMipMapGenerationEnabledEb(
    QOpenGLTexture *self,
    bool enabled) {
  self->setAutoMipMapGenerationEnabled(enabled);
}

//  bool QOpenGLTexture::isAutoMipMapGenerationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QOpenGLTexture29isAutoMipMapGenerationEnabledEv(
    const QOpenGLTexture *self) {
  return self->isAutoMipMapGenerationEnabled();
}

//  void QOpenGLTexture::generateMipMaps()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture15generateMipMapsEv(QOpenGLTexture *self) {
  self->generateMipMaps();
}

//  void QOpenGLTexture::generateMipMaps(int baseLevel, bool resetBaseLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture15generateMipMapsEib(
    QOpenGLTexture *self,
    int baseLevel,
    bool resetBaseLevel) {
  self->generateMipMaps(baseLevel, resetBaseLevel);
}

//  void QOpenGLTexture::setSwizzleMask(SwizzleComponent component,
//      SwizzleValue value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setSwizzleMaskENS_16SwizzleComponentENS_12SwizzleValueE(
    QOpenGLTexture *self,
    QOpenGLTexture::SwizzleComponent component,
    QOpenGLTexture::SwizzleValue value) {
  self->setSwizzleMask(component, value);
}

//  void QOpenGLTexture::setSwizzleMask(SwizzleValue r, SwizzleValue g,
//      SwizzleValue b, SwizzleValue a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setSwizzleMaskENS_12SwizzleValueES0_S0_S0_(
    QOpenGLTexture *self,
    QOpenGLTexture::SwizzleValue r,
    QOpenGLTexture::SwizzleValue g,
    QOpenGLTexture::SwizzleValue b,
    QOpenGLTexture::SwizzleValue a) {
  self->setSwizzleMask(r, g, b, a);
}

//  SwizzleValue QOpenGLTexture::swizzleMask(SwizzleComponent component)
//      const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::SwizzleValue ritual_ZNK14QOpenGLTexture11swizzleMaskENS_16SwizzleComponentE(
    const QOpenGLTexture *self,
    QOpenGLTexture::SwizzleComponent component) {
  return self->swizzleMask(component);
}

//  void QOpenGLTexture::setDepthStencilMode(DepthStencilMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture19setDepthStencilModeENS_16DepthStencilModeE(
    QOpenGLTexture *self,
    QOpenGLTexture::DepthStencilMode mode) {
  self->setDepthStencilMode(mode);
}

//  DepthStencilMode QOpenGLTexture::depthStencilMode() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::DepthStencilMode ritual_ZNK14QOpenGLTexture16depthStencilModeEv(
    const QOpenGLTexture *self) {
  return self->depthStencilMode();
}

//  void QOpenGLTexture::setComparisonFunction(ComparisonFunction function)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture21setComparisonFunctionENS_18ComparisonFunctionE(
    QOpenGLTexture *self,
    QOpenGLTexture::ComparisonFunction function) {
  self->setComparisonFunction(function);
}

//  ComparisonFunction QOpenGLTexture::comparisonFunction() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::ComparisonFunction ritual_ZNK14QOpenGLTexture18comparisonFunctionEv(
    const QOpenGLTexture *self) {
  return self->comparisonFunction();
}

//  void QOpenGLTexture::setComparisonMode(ComparisonMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture17setComparisonModeENS_14ComparisonModeE(
    QOpenGLTexture *self,
    QOpenGLTexture::ComparisonMode mode) {
  self->setComparisonMode(mode);
}

//  ComparisonMode QOpenGLTexture::comparisonMode() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::ComparisonMode ritual_ZNK14QOpenGLTexture14comparisonModeEv(
    const QOpenGLTexture *self) {
  return self->comparisonMode();
}

//  void QOpenGLTexture::setMinificationFilter(Filter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture21setMinificationFilterENS_6FilterE(
    QOpenGLTexture *self,
    QOpenGLTexture::Filter filter) {
  self->setMinificationFilter(filter);
}

//  Filter QOpenGLTexture::minificationFilter() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::Filter ritual_ZNK14QOpenGLTexture18minificationFilterEv(
    const QOpenGLTexture *self) {
  return self->minificationFilter();
}

//  void QOpenGLTexture::setMagnificationFilter(Filter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture22setMagnificationFilterENS_6FilterE(
    QOpenGLTexture *self,
    QOpenGLTexture::Filter filter) {
  self->setMagnificationFilter(filter);
}

//  Filter QOpenGLTexture::magnificationFilter() const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::Filter ritual_ZNK14QOpenGLTexture19magnificationFilterEv(
    const QOpenGLTexture *self) {
  return self->magnificationFilter();
}

//  void QOpenGLTexture::setMinMagFilters(Filter minificationFilter, Filter
//      magnificationFilter)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture16setMinMagFiltersENS_6FilterES0_(
    QOpenGLTexture *self,
    QOpenGLTexture::Filter minificationFilter,
    QOpenGLTexture::Filter magnificationFilter) {
  self->setMinMagFilters(minificationFilter, magnificationFilter);
}

//  std::pair<Filter, Filter> QOpenGLTexture::minMagFilters() const
extern "C" Q_DECL_EXPORT
std::pair<QOpenGLTexture::Filter, QOpenGLTexture::Filter> *ritual_ZNK14QOpenGLTexture13minMagFiltersEv(
    const QOpenGLTexture *self) {
  return new std::pair<QOpenGLTexture::Filter, QOpenGLTexture::Filter>(
      self->minMagFilters());
}

//  void QOpenGLTexture::setMaximumAnisotropy(float anisotropy)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture20setMaximumAnisotropyEf(
    QOpenGLTexture *self,
    float anisotropy) {
  self->setMaximumAnisotropy(anisotropy);
}

//  float QOpenGLTexture::maximumAnisotropy() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14QOpenGLTexture17maximumAnisotropyEv(
    const QOpenGLTexture *self) {
  return self->maximumAnisotropy();
}

//  void QOpenGLTexture::setWrapMode(WrapMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture11setWrapModeENS_8WrapModeE(
    QOpenGLTexture *self,
    QOpenGLTexture::WrapMode mode) {
  self->setWrapMode(mode);
}

//  void QOpenGLTexture::setWrapMode(CoordinateDirection direction, WrapMode
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture11setWrapModeENS_19CoordinateDirectionENS_8WrapModeE(
    QOpenGLTexture *self,
    QOpenGLTexture::CoordinateDirection direction,
    QOpenGLTexture::WrapMode mode) {
  self->setWrapMode(direction, mode);
}

//  WrapMode QOpenGLTexture::wrapMode(CoordinateDirection direction) const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::WrapMode ritual_ZNK14QOpenGLTexture8wrapModeENS_19CoordinateDirectionE(
    const QOpenGLTexture *self,
    QOpenGLTexture::CoordinateDirection direction) {
  return self->wrapMode(direction);
}

//  void QOpenGLTexture::setBorderColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setBorderColorERK6QColor(
    QOpenGLTexture *self,
    const QColor *color) {
  self->setBorderColor(*color);
}

//  void QOpenGLTexture::setBorderColor(float r, float g, float b, float a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setBorderColorEffff(
    QOpenGLTexture *self,
    float r,
    float g,
    float b,
    float a) {
  self->setBorderColor(r, g, b, a);
}

//  void QOpenGLTexture::setBorderColor(int r, int g, int b, int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setBorderColorEiiii(
    QOpenGLTexture *self,
    int r,
    int g,
    int b,
    int a) {
  self->setBorderColor(r, g, b, a);
}

//  void QOpenGLTexture::setBorderColor(uint r, uint g, uint b, uint a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture14setBorderColorEjjjj(
    QOpenGLTexture *self,
    uint r,
    uint g,
    uint b,
    uint a) {
  self->setBorderColor(r, g, b, a);
}

//  QColor QOpenGLTexture::borderColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK14QOpenGLTexture11borderColorEv(
    const QOpenGLTexture *self) {
  return new QColor(self->borderColor());
}

//  void QOpenGLTexture::borderColor(float *border) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QOpenGLTexture11borderColorEPf(
    const QOpenGLTexture *self,
    float *border) {
  self->borderColor(border);
}

//  void QOpenGLTexture::borderColor(int *border) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QOpenGLTexture11borderColorEPi(
    const QOpenGLTexture *self,
    int *border) {
  self->borderColor(border);
}

//  void QOpenGLTexture::borderColor(unsigned int *border) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QOpenGLTexture11borderColorEPj(
    const QOpenGLTexture *self,
    unsigned int *border) {
  self->borderColor(border);
}

//  void QOpenGLTexture::setMinimumLevelOfDetail(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture23setMinimumLevelOfDetailEf(
    QOpenGLTexture *self,
    float value) {
  self->setMinimumLevelOfDetail(value);
}

//  float QOpenGLTexture::minimumLevelOfDetail() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14QOpenGLTexture20minimumLevelOfDetailEv(
    const QOpenGLTexture *self) {
  return self->minimumLevelOfDetail();
}

//  void QOpenGLTexture::setMaximumLevelOfDetail(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture23setMaximumLevelOfDetailEf(
    QOpenGLTexture *self,
    float value) {
  self->setMaximumLevelOfDetail(value);
}

//  float QOpenGLTexture::maximumLevelOfDetail() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14QOpenGLTexture20maximumLevelOfDetailEv(
    const QOpenGLTexture *self) {
  return self->maximumLevelOfDetail();
}

//  void QOpenGLTexture::setLevelOfDetailRange(float min, float max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture21setLevelOfDetailRangeEff(
    QOpenGLTexture *self,
    float min,
    float max) {
  self->setLevelOfDetailRange(min, max);
}

//  std::pair<float, float> QOpenGLTexture::levelOfDetailRange() const
extern "C" Q_DECL_EXPORT
std::pair<float, float> *ritual_ZNK14QOpenGLTexture18levelOfDetailRangeEv(
    const QOpenGLTexture *self) {
  return new std::pair<float, float>(self->levelOfDetailRange());
}

//  void QOpenGLTexture::setLevelofDetailBias(float bias)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOpenGLTexture20setLevelofDetailBiasEf(
    QOpenGLTexture *self,
    float bias) {
  self->setLevelofDetailBias(bias);
}

//  float QOpenGLTexture::levelofDetailBias() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14QOpenGLTexture17levelofDetailBiasEv(
    const QOpenGLTexture *self) {
  return self->levelofDetailBias();
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QOpenGLTexture *t)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugPK14QOpenGLTexture(
    const QDebug *dbg,
    const QOpenGLTexture *t) {
  return new QDebug(operator<<(*dbg, t));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)



//  a std::pair<int, int> a ritual of QOpenGLTexture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLTexture__std_pair_int_int(
    std::pair<int, int> *self) {
  delete self;
}

//  a std::pair<QOpenGLTexture::Filter, QOpenGLTexture::Filter> a ritual of
//      QOpenGLTexture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLTexture__std_pair_QOpenGLTexture_Filter_QOpenGLTexture_Filter(
    std::pair<QOpenGLTexture::Filter, QOpenGLTexture::Filter> *self) {
  delete self;
}

//  a std::pair<float, float> a ritual of QOpenGLTexture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLTexture__std_pair_float_float(
    std::pair<float, float> *self) {
  delete self;
}

//  std::pair<int, int> QOpenGLTexture::mipLevelRange() const, written by
//  hand on 2026-12-06. The two members of the pair Qt gives are written to
//  the two places Python hands over, so no std::pair crosses to Python and
//  none is left for Python to remove.
extern "C" Q_DECL_EXPORT
void ritual_cute_texture_mip_level_range(
    const QOpenGLTexture *self,
    int *baseLevel,
    int *maxLevel) {
  const std::pair<int, int> range = self->mipLevelRange();
  *baseLevel = range.first;
  *maxLevel = range.second;
}

//  std::pair<Filter, Filter> QOpenGLTexture::minMagFilters() const,
//  written by hand on 2026-12-06, as ritual_cute_texture_mip_level_range:
//  each member, a Filter, written as its number to the place Python hands
//  over for it.
extern "C" Q_DECL_EXPORT
void ritual_cute_texture_min_mag_filters(
    const QOpenGLTexture *self,
    int *minificationFilter,
    int *magnificationFilter) {
  const std::pair<QOpenGLTexture::Filter, QOpenGLTexture::Filter> filters =
      self->minMagFilters();
  *minificationFilter = int(filters.first);
  *magnificationFilter = int(filters.second);
}

//  std::pair<float, float> QOpenGLTexture::levelOfDetailRange() const,
//  written by hand on 2026-12-06, as ritual_cute_texture_mip_level_range.
extern "C" Q_DECL_EXPORT
void ritual_cute_texture_level_of_detail_range(
    const QOpenGLTexture *self,
    float *minimum,
    float *maximum) {
  const std::pair<float, float> range = self->levelOfDetailRange();
  *minimum = range.first;
  *maximum = range.second;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if !defined(QT_NO_OPENGL)

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: QMultiHash<QOpenGLContext
//      *, QOpenGLTexture *>()
extern "C" Q_DECL_EXPORT
QMultiHash<QOpenGLContext *, QOpenGLTexture *> *ritual_map_make_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr() {
  return new QMultiHash<QOpenGLContext *, QOpenGLTexture *>();
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self,
    QOpenGLContext *key,
    QOpenGLTexture *value) {
  self->insert(key, value);
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    const QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self) {
  return self->size();
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: the key at a place
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_map_key_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    const QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: the value at a place
extern "C" Q_DECL_EXPORT
QOpenGLTexture *ritual_map_value_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    const QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    const QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self,
    QOpenGLContext *key) {
  return self->contains(key);
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QOpenGLTexture *ritual_map_get_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    const QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self,
    QOpenGLContext *key) {
  return self->value(key);
}

//  QMultiHash<QOpenGLContext *, QOpenGLTexture *>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr(
    QMultiHash<QOpenGLContext *, QOpenGLTexture *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLTexture() {
  return new QMetaType(QMetaType::fromType<QOpenGLTexture>());
}

//  the meta-object moc wrote for QOpenGLTexture, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpenGLTexture() {
  return &QOpenGLTexture::staticMetaObject;
}

//  the QMetaType of QMultiHash<QOpenGLContext *, QOpenGLTexture *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr() {
  return new QMetaType(QMetaType::fromType<QMultiHash<QOpenGLContext *, QOpenGLTexture *>>());
}

//  the QMetaAssociation of QMultiHash<QOpenGLContext *, QOpenGLTexture *>,
//      as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_QOpenGLContext_ptr_QOpenGLTexture_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<QOpenGLContext *, QOpenGLTexture *>>());
}

//  An address of a QOpenGLTexture and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQOpenGLTexture {
  QOpenGLTexture *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQOpenGLTexture &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QOpenGLTexture() {
  return new QMetaType(QMetaType::fromType<CuteSaidQOpenGLTexture>());
}

#endif  // !defined(QT_NO_OPENGL)
