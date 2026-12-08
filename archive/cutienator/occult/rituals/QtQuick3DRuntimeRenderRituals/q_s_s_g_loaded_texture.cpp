//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLoadedTexture::~QSSGLoadedTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGLoadedTextureD1Ev(QSSGLoadedTexture *self) {
  delete self;
}

//  void QSSGLoadedTexture::setFormatFromComponents()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGLoadedTexture23setFormatFromComponentsEv(
    QSSGLoadedTexture *self) {
  self->setFormatFromComponents();
}

//  bool QSSGLoadedTexture::scanForTransparency() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QSSGLoadedTexture19scanForTransparencyEv(
    const QSSGLoadedTexture *self) {
  return self->scanForTransparency();
}

//  QSSGLoadedTexture *QSSGLoadedTexture::load(const QString &inPath, const
//      QSSGRenderTextureFormat &inFormat, bool inFlipY)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTexture4loadERK7QStringRK23QSSGRenderTextureFormatb(
    const QString *inPath,
    const QSSGRenderTextureFormat *inFormat,
    bool inFlipY) {
  return QSSGLoadedTexture::load(*inPath, *inFormat, inFlipY);
}

//  QSSGLoadedTexture *QSSGLoadedTexture::loadQImage(const QString &inPath,
//      qint32 flipVertical)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTexture10loadQImageERK7QStringi(
    const QString *inPath,
    qint32 flipVertical) {
  return QSSGLoadedTexture::loadQImage(*inPath, flipVertical);
}

//  QSSGLoadedTexture *QSSGLoadedTexture::loadCompressedImage(const QString
//      &inPath)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTexture19loadCompressedImageERK7QString(
    const QString *inPath) {
  return QSSGLoadedTexture::loadCompressedImage(*inPath);
}

//  QSSGLoadedTexture *QSSGLoadedTexture::loadHdrImage(const
//      QSharedPointer<QIODevice> &source, const QSSGRenderTextureFormat
//      &inFormat)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTexture12loadHdrImageERK14QSharedPointerI9QIODeviceERK23QSSGRenderTextureFormat(
    const QSharedPointer<QIODevice> *source,
    const QSSGRenderTextureFormat *inFormat) {
  return QSSGLoadedTexture::loadHdrImage(*source, *inFormat);
}

//  QSSGLoadedTexture
//      *QSSGLoadedTexture::loadTextureData(QSSGRenderTextureData
//      *textureData)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTexture15loadTextureDataEP21QSSGRenderTextureData(
    QSSGRenderTextureData *textureData) {
  return QSSGLoadedTexture::loadTextureData(textureData);
}

//  QSSGLoadedTexture *QSSGLoadedTexture::loadLightmapImage(const QString
//      &inPath, const QSSGRenderTextureFormat &inFormat, const QString &key)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTexture17loadLightmapImageERK7QStringRK23QSSGRenderTextureFormatS2_(
    const QString *inPath,
    const QSSGRenderTextureFormat *inFormat,
    const QString *key) {
  return QSSGLoadedTexture::loadLightmapImage(*inPath, *inFormat, *key);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/private/qtexturefiledata_p.h>
#include <QtGui/qimage.h>

//  QSSGLoadedTexture::QSSGLoadedTexture()
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTextureC1Ev() {
  return new QSSGLoadedTexture();
}

//  QSSGLoadedTexture::QSSGLoadedTexture(const QSSGLoadedTexture &other)
extern "C" Q_DECL_EXPORT
QSSGLoadedTexture *ritual_ZN17QSSGLoadedTextureC1ERKS_(
    const QSSGLoadedTexture *other) {
  return new QSSGLoadedTexture(*other);
}

//  reads the data member qint32 QSSGLoadedTexture::width
extern "C" Q_DECL_EXPORT
qint32 ritual_get_17QSSGLoadedTexture5width(QSSGLoadedTexture *self) {
  return self->width;
}

//  writes the data member qint32 QSSGLoadedTexture::width
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture5width(
    QSSGLoadedTexture *self,
    qint32 value) {
  self->width = value;
}

//  reads the data member qint32 QSSGLoadedTexture::height
extern "C" Q_DECL_EXPORT
qint32 ritual_get_17QSSGLoadedTexture6height(QSSGLoadedTexture *self) {
  return self->height;
}

//  writes the data member qint32 QSSGLoadedTexture::height
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture6height(
    QSSGLoadedTexture *self,
    qint32 value) {
  self->height = value;
}

//  reads the data member qint32 QSSGLoadedTexture::depth
extern "C" Q_DECL_EXPORT
qint32 ritual_get_17QSSGLoadedTexture5depth(QSSGLoadedTexture *self) {
  return self->depth;
}

//  writes the data member qint32 QSSGLoadedTexture::depth
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture5depth(
    QSSGLoadedTexture *self,
    qint32 value) {
  self->depth = value;
}

//  reads the data member qint32 QSSGLoadedTexture::components
extern "C" Q_DECL_EXPORT
qint32 ritual_get_17QSSGLoadedTexture10components(QSSGLoadedTexture *self) {
  return self->components;
}

//  writes the data member qint32 QSSGLoadedTexture::components
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture10components(
    QSSGLoadedTexture *self,
    qint32 value) {
  self->components = value;
}

//  reads the data member void * QSSGLoadedTexture::data
extern "C" Q_DECL_EXPORT
void *ritual_get_17QSSGLoadedTexture4data(QSSGLoadedTexture *self) {
  return self->data;
}

//  writes the data member void * QSSGLoadedTexture::data
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture4data(
    QSSGLoadedTexture *self,
    void *value) {
  self->data = value;
}

//  reads the data member bool QSSGLoadedTexture::ownsData
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSSGLoadedTexture8ownsData(QSSGLoadedTexture *self) {
  return self->ownsData;
}

//  writes the data member bool QSSGLoadedTexture::ownsData
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture8ownsData(
    QSSGLoadedTexture *self,
    bool value) {
  self->ownsData = value;
}

//  reads the data member QTextureFileData QSSGLoadedTexture::textureFileData
extern "C" Q_DECL_EXPORT
QTextureFileData *ritual_get_17QSSGLoadedTexture15textureFileData(
    QSSGLoadedTexture *self) {
  return &self->textureFileData;
}

//  writes the data member QTextureFileData
//      QSSGLoadedTexture::textureFileData
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture15textureFileData(
    QSSGLoadedTexture *self,
    const QTextureFileData *value) {
  self->textureFileData = *value;
}

//  reads the data member QImage QSSGLoadedTexture::image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_17QSSGLoadedTexture5image(QSSGLoadedTexture *self) {
  return &self->image;
}

//  writes the data member QImage QSSGLoadedTexture::image
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture5image(
    QSSGLoadedTexture *self,
    const QImage *value) {
  self->image = *value;
}

//  reads the data member quint32 QSSGLoadedTexture::dataSizeInBytes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_17QSSGLoadedTexture15dataSizeInBytes(
    QSSGLoadedTexture *self) {
  return self->dataSizeInBytes;
}

//  writes the data member quint32 QSSGLoadedTexture::dataSizeInBytes
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture15dataSizeInBytes(
    QSSGLoadedTexture *self,
    quint32 value) {
  self->dataSizeInBytes = value;
}

//  reads the data member QSSGRenderTextureFormat QSSGLoadedTexture::format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_17QSSGLoadedTexture6format(
    QSSGLoadedTexture *self) {
  return &self->format;
}

//  writes the data member QSSGRenderTextureFormat QSSGLoadedTexture::format
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture6format(
    QSSGLoadedTexture *self,
    const QSSGRenderTextureFormat *value) {
  self->format = *value;
}

//  reads the data member bool QSSGLoadedTexture::isSRGB
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSSGLoadedTexture6isSRGB(QSSGLoadedTexture *self) {
  return self->isSRGB;
}

//  writes the data member bool QSSGLoadedTexture::isSRGB
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLoadedTexture6isSRGB(
    QSSGLoadedTexture *self,
    bool value) {
  self->isSRGB = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>

//  a QSharedPointer<QIODevice> Python holds (get)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_QSSGLoadedTexture__qsp_QIODevice(
    QSharedPointer<QIODevice> *self) {
  return self->get();
}

//  a QSharedPointer<QIODevice> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QIODevice> *ritual_share_QSSGLoadedTexture__qsp_QIODevice(
    QIODevice *self) {
  return new QSharedPointer<QIODevice>(self);
}

//  a QSharedPointer<QIODevice> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGLoadedTexture__qsp_QIODevice(
    QSharedPointer<QIODevice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLoadedTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLoadedTexture() {
  return new QMetaType(QMetaType::fromType<QSSGLoadedTexture>());
}
