//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qtextureimagedata_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qtextureimagedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/QByteArray>
#include <functional>

//  Qt3DRender::QTextureImageDataPrivate::QTextureImageDataPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataPrivate *ritual_ZN10Qt3DRender24QTextureImageDataPrivateC1Ev() {
  return new Qt3DRender::QTextureImageDataPrivate();
}

//  void Qt3DRender::QTextureImageDataPrivate::setData(const QByteArray
//      &data, int blockSize, bool isCompressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QTextureImageDataPrivate7setDataERK10QByteArrayib(
    Qt3DRender::QTextureImageDataPrivate *self,
    const QByteArray *data,
    int blockSize,
    bool isCompressed) {
  self->setData(*data, blockSize, isCompressed);
}

//  void Qt3DRender::QTextureImageDataPrivate::setData(const QByteArray
//      &data, std::function<QByteArray (QByteArray, int, int, int)>
//      dataExtractor, bool isCompressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QTextureImageDataPrivate7setDataERK10QByteArraySt8functionIFS1_S1_iiiEEb(
    Qt3DRender::QTextureImageDataPrivate *self,
    const QByteArray *data,
    const std::function<QByteArray (QByteArray, int, int, int)> *dataExtractor,
    bool isCompressed) {
  self->setData(*data, *dataExtractor, isCompressed);
}

//  QByteArray Qt3DRender::QTextureImageDataPrivate::data(int layer, int
//      face, int mipmapLevel) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DRender24QTextureImageDataPrivate4dataEiii(
    const Qt3DRender::QTextureImageDataPrivate *self,
    int layer,
    int face,
    int mipmapLevel) {
  return new QByteArray(self->data(layer, face, mipmapLevel));
}

//  QTextureImageDataPrivate
//      *Qt3DRender::QTextureImageDataPrivate::get(QTextureImageData
//      *imageData)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataPrivate *ritual_ZN10Qt3DRender24QTextureImageDataPrivate3getEPNS_17QTextureImageDataE(
    Qt3DRender::QTextureImageData *imageData) {
  return Qt3DRender::QTextureImageDataPrivate::get(imageData);
}

//  int Qt3DRender::QTextureImageDataPrivate::ddsLayerSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender24QTextureImageDataPrivate12ddsLayerSizeEv(
    const Qt3DRender::QTextureImageDataPrivate *self) {
  return self->ddsLayerSize();
}

//  int Qt3DRender::QTextureImageDataPrivate::ddsFaceSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender24QTextureImageDataPrivate11ddsFaceSizeEv(
    const Qt3DRender::QTextureImageDataPrivate *self) {
  return self->ddsFaceSize();
}

//  int Qt3DRender::QTextureImageDataPrivate::mipmapLevelSize(int level)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender24QTextureImageDataPrivate15mipmapLevelSizeEi(
    const Qt3DRender::QTextureImageDataPrivate *self,
    int level) {
  return self->mipmapLevelSize(level);
}

//  QByteArray Qt3DRender::QTextureImageDataPrivate::ktxData(int layer, int
//      face, int mipmapLevel) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DRender24QTextureImageDataPrivate7ktxDataEiii(
    const Qt3DRender::QTextureImageDataPrivate *self,
    int layer,
    int face,
    int mipmapLevel) {
  return new QByteArray(self->ktxData(layer, face, mipmapLevel));
}

//  Qt3DRender::QTextureImageDataPrivate::~QTextureImageDataPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QTextureImageDataPrivateD1Ev(
    Qt3DRender::QTextureImageDataPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QTextureImageDataPrivate::QTextureImageDataPrivate(const
//      Qt3DRender::QTextureImageDataPrivate &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataPrivate *ritual_ZN10Qt3DRender24QTextureImageDataPrivateC1ERKS0_(
    const Qt3DRender::QTextureImageDataPrivate *other) {
  return new Qt3DRender::QTextureImageDataPrivate(*other);
}

//  reads the data member int Qt3DRender::QTextureImageDataPrivate::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_width(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_width;
}

//  writes the data member int Qt3DRender::QTextureImageDataPrivate::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_width(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_width = value;
}

//  reads the data member int Qt3DRender::QTextureImageDataPrivate::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_height(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_height;
}

//  writes the data member int Qt3DRender::QTextureImageDataPrivate::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_height(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_height = value;
}

//  reads the data member int Qt3DRender::QTextureImageDataPrivate::m_depth
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_depth(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_depth;
}

//  writes the data member int Qt3DRender::QTextureImageDataPrivate::m_depth
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_depth(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_depth = value;
}

//  reads the data member int Qt3DRender::QTextureImageDataPrivate::m_layers
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_layers(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_layers;
}

//  writes the data member int Qt3DRender::QTextureImageDataPrivate::m_layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_layers(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_layers = value;
}

//  reads the data member int Qt3DRender::QTextureImageDataPrivate::m_faces
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_faces(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_faces;
}

//  writes the data member int Qt3DRender::QTextureImageDataPrivate::m_faces
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_faces(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_faces = value;
}

//  reads the data member int
//      Qt3DRender::QTextureImageDataPrivate::m_mipLevels
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_mipLevels(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_mipLevels;
}

//  writes the data member int
//      Qt3DRender::QTextureImageDataPrivate::m_mipLevels
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_mipLevels(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_mipLevels = value;
}

//  reads the data member int
//      Qt3DRender::QTextureImageDataPrivate::m_blockSize
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_blockSize(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_blockSize;
}

//  writes the data member int
//      Qt3DRender::QTextureImageDataPrivate::m_blockSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_blockSize(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_blockSize = value;
}

//  reads the data member int
//      Qt3DRender::QTextureImageDataPrivate::m_alignment
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_alignment(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_alignment;
}

//  writes the data member int
//      Qt3DRender::QTextureImageDataPrivate::m_alignment
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_alignment(
    Qt3DRender::QTextureImageDataPrivate *self,
    int value) {
  self->m_alignment = value;
}

//  reads the data member QOpenGLTexture::Target
//      Qt3DRender::QTextureImageDataPrivate::m_target
extern "C" Q_DECL_EXPORT
QOpenGLTexture::Target ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_target(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_target;
}

//  writes the data member QOpenGLTexture::Target
//      Qt3DRender::QTextureImageDataPrivate::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_target(
    Qt3DRender::QTextureImageDataPrivate *self,
    QOpenGLTexture::Target value) {
  self->m_target = value;
}

//  reads the data member QOpenGLTexture::TextureFormat
//      Qt3DRender::QTextureImageDataPrivate::m_format
extern "C" Q_DECL_EXPORT
QOpenGLTexture::TextureFormat ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_format(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_format;
}

//  writes the data member QOpenGLTexture::TextureFormat
//      Qt3DRender::QTextureImageDataPrivate::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_format(
    Qt3DRender::QTextureImageDataPrivate *self,
    QOpenGLTexture::TextureFormat value) {
  self->m_format = value;
}

//  reads the data member QOpenGLTexture::PixelFormat
//      Qt3DRender::QTextureImageDataPrivate::m_pixelFormat
extern "C" Q_DECL_EXPORT
QOpenGLTexture::PixelFormat ritual_get_10Qt3DRender24QTextureImageDataPrivate13m_pixelFormat(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_pixelFormat;
}

//  writes the data member QOpenGLTexture::PixelFormat
//      Qt3DRender::QTextureImageDataPrivate::m_pixelFormat
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate13m_pixelFormat(
    Qt3DRender::QTextureImageDataPrivate *self,
    QOpenGLTexture::PixelFormat value) {
  self->m_pixelFormat = value;
}

//  reads the data member QOpenGLTexture::PixelType
//      Qt3DRender::QTextureImageDataPrivate::m_pixelType
extern "C" Q_DECL_EXPORT
QOpenGLTexture::PixelType ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_pixelType(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_pixelType;
}

//  writes the data member QOpenGLTexture::PixelType
//      Qt3DRender::QTextureImageDataPrivate::m_pixelType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_pixelType(
    Qt3DRender::QTextureImageDataPrivate *self,
    QOpenGLTexture::PixelType value) {
  self->m_pixelType = value;
}

//  reads the data member bool
//      Qt3DRender::QTextureImageDataPrivate::m_isCompressed
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender24QTextureImageDataPrivate14m_isCompressed(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_isCompressed;
}

//  writes the data member bool
//      Qt3DRender::QTextureImageDataPrivate::m_isCompressed
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate14m_isCompressed(
    Qt3DRender::QTextureImageDataPrivate *self,
    bool value) {
  self->m_isCompressed = value;
}

//  reads the data member bool Qt3DRender::QTextureImageDataPrivate::m_isKtx
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_isKtx(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return self->m_isKtx;
}

//  writes the data member bool Qt3DRender::QTextureImageDataPrivate::m_isKtx
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_isKtx(
    Qt3DRender::QTextureImageDataPrivate *self,
    bool value) {
  self->m_isKtx = value;
}

//  reads the data member QByteArray
//      Qt3DRender::QTextureImageDataPrivate::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender24QTextureImageDataPrivate6m_data(
    Qt3DRender::QTextureImageDataPrivate *self) {
  return &self->m_data;
}

//  writes the data member QByteArray
//      Qt3DRender::QTextureImageDataPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QTextureImageDataPrivate6m_data(
    Qt3DRender::QTextureImageDataPrivate *self,
    const QByteArray *value) {
  self->m_data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QTextureImageDataPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QTextureImageDataPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QTextureImageDataPrivate>());
}
