//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtextureatlas_p.h>
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#include <Qt3DRender/qtexturedata.h>
#include <Qt3DRender/qabstracttextureimage.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 108, as _ZN10Qt3DExtras22QTextureAtlasGeneratorD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasGenerator::~QTextureAtlasGenerator()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 112, as _ZN10Qt3DExtras22QTextureAtlasGeneratorclEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline Qt3DRender::QTextureDataPtr QTextureAtlasGenerator::operator()()
{
    Qt3DRender::QTextureImageDataPtr texImage = Qt3DRender::QTextureImageDataPtr::create();
    texImage->setTarget(QOpenGLTexture::Target2D);
    texImage->setWidth(m_data->width());
    texImage->setHeight(m_data->height());
    texImage->setDepth(1);
    texImage->setFaces(1);
    texImage->setLayers(1);
    texImage->setMipLevels(1);
    texImage->setFormat(static_cast<QOpenGLTexture::TextureFormat>(m_format));
    texImage->setPixelFormat(m_pixelFormat);
    texImage->setPixelType(QOpenGLTexture::UInt8);

    const QByteArray bytes = m_data->createUpdatedImageData();
    texImage->setData(bytes, 1);

    Qt3DRender::QTextureDataPtr generatedData = Qt3DRender::QTextureDataPtr::create();
    generatedData->setTarget(Qt3DRender::QAbstractTexture::Target2D);
    generatedData->setFormat(m_format);
    generatedData->setWidth(m_data->width());
    generatedData->setHeight(m_data->height());
    generatedData->setDepth(1);
    generatedData->setLayers(1);
    generatedData->addImageData(texImage);

    return generatedData;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 141, as _ZNK10Qt3DExtras22QTextureAtlasGeneratoreqERKN10Qt3DRender17QTextureGeneratorE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline bool QTextureAtlasGenerator::operator==(const QTextureGenerator &other) const
{
    const QTextureAtlasGenerator *otherFunctor = Qt3DCore::functor_cast<QTextureAtlasGenerator>(&other);
    return (otherFunctor != nullptr
            && otherFunctor->m_data == m_data
            && otherFunctor->m_atlasId == m_atlasId
            && otherFunctor->m_generation == m_generation);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 36, as _ZN10Qt3DExtras17QTextureAtlasData22createUpdatedImageDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QTextureAtlasData::createUpdatedImageData()
{
    m_mutex.lock();
    const QList<Update> updates = std::move(m_updates);
    m_mutex.unlock();

    // copy sub-images into the actual texture image
    for (const Update &update : updates) {
        const QImage &image = update.image;

        const int padding = update.textureInfo.padding;
        const QRect imgRect = update.textureInfo.position;
        const QRect alloc = imgRect.adjusted(-padding, -padding, padding, padding);

        // bytes per pixel
        if (image.depth() != m_image.depth()) {
            qWarning() << "[QTextureAtlas] Image depth does not match. Original =" << m_image.depth() << ", Sub-Image =" << image.depth();
            continue;
        }
        int bpp = image.depth() / 8;

        // copy image contents into texture image
        // use image border pixels to fill the padding region
        for (int y = alloc.top(); y <= alloc.bottom(); y++) {
            uchar *dstLine = m_image.scanLine(y);

            uchar *dstPadL = &dstLine[bpp * alloc.left()];
            uchar *dstPadR = &dstLine[bpp * imgRect.right()];
            uchar *dstImg  = &dstLine[bpp * imgRect.left()];

            // do padding with 0 in the upper/lower padding parts around the actual image
            if (y < imgRect.top() || y > imgRect.bottom()) {
                memset(dstPadL, 0, bpp * (imgRect.width() + 2 * padding));
                continue;
            }

            // copy left and right padding pixels
            memset(dstPadL, 0, bpp * padding);
            memset(dstPadR, 0, bpp * padding);

            // copy image scanline
            const int ySrc = qBound(0, y - imgRect.top(), image.height()-1);
            memcpy(dstImg, image.scanLine(ySrc), bpp * imgRect.width());
        }
    }

    return QByteArray(reinterpret_cast<const char*>(m_image.constBits()), m_image.sizeInBytes());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 99, as _ZN10Qt3DExtras22QTextureAtlasGeneratorC1EPKNS_20QTextureAtlasPrivateE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasGenerator::QTextureAtlasGenerator(const QTextureAtlasPrivate *texAtlas)
    : m_data(texAtlas->m_data)
    , m_format(texAtlas->m_format)
    , m_pixelFormat(texAtlas->m_pixelFormat)
    , m_generation(texAtlas->m_currGen)
    , m_atlasId(texAtlas->m_id)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 22, as _ZN10Qt3DExtras17QTextureAtlasDataD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasData::~QTextureAtlasData()
{
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QTextureAtlasGenerator that Python can take functions over in. Every Qt3DExtras::QTextureAtlasGenerator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qintptr (*CuteQt3DExtras_QTextureAtlasGeneratorCall0)(const void *, int *);
class CuteQt3DExtras_QTextureAtlasGenerator : public Qt3DExtras::QTextureAtlasGenerator {
public:
  using Qt3DExtras::QTextureAtlasGenerator::QTextureAtlasGenerator;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8Qt3DCore16QAbstractFunctor2idEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  qintptr Qt3DExtras::QTextureAtlasGenerator::id() const
  qintptr id() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasGeneratorCall0 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasGeneratorCall0>(taken[0]);
      qintptr given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DExtras::QTextureAtlasGenerator::id();
  }
};

//  Qt3DExtras::QTextureAtlasGenerator::~QTextureAtlasGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras22QTextureAtlasGeneratorD1Ev(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  delete self;
}

//  Qt3DRender::QTextureDataPtr
//      Qt3DExtras::QTextureAtlasGenerator::operator()()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureDataPtr *ritual_ZN10Qt3DExtras22QTextureAtlasGeneratorclEv(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  return new Qt3DRender::QTextureDataPtr(self->operator()());
}

//  bool Qt3DExtras::QTextureAtlasGenerator::operator==(const
//      QTextureGenerator &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DExtras22QTextureAtlasGeneratoreqERKN10Qt3DRender17QTextureGeneratorE(
    const Qt3DExtras::QTextureAtlasGenerator *self,
    const Qt3DRender::QTextureGenerator *other) {
  return self->operator==(*other);
}

//  qintptr Qt3DExtras::QTextureAtlasGenerator::id() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK10Qt3DExtras22QTextureAtlasGenerator2idEv(
    const Qt3DExtras::QTextureAtlasGenerator *self) {
  return self->id();
}

//  a Python function taken by a CuteQt3DExtras_QTextureAtlasGenerator, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QTextureAtlasGenerator(
    Qt3DExtras::QTextureAtlasGenerator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QTextureAtlasGenerator *>(self)->take(key, call);
}

//  qintptr Qt3DExtras::QTextureAtlasGenerator::id() const
extern "C" Q_DECL_EXPORT
qintptr ritual_own_ZNK10Qt3DExtras22QTextureAtlasGenerator2idEv(
    const Qt3DExtras::QTextureAtlasGenerator *self) {
  return self->Qt3DExtras::QTextureAtlasGenerator::id();
}

//  a Qt3DRender::QTextureDataPtr a ritual of
//      Qt3DExtras::QTextureAtlasGenerator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DExtras_QTextureAtlasGenerator__Qt3DRender_QTextureDataPtr(
    Qt3DRender::QTextureDataPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member Qt3DRender::QAbstractTexture::TextureFormat
//      Qt3DExtras::QTextureAtlasGenerator::m_format
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::TextureFormat ritual_get_10Qt3DExtras22QTextureAtlasGenerator8m_format(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  return self->m_format;
}

//  writes the data member Qt3DRender::QAbstractTexture::TextureFormat
//      Qt3DExtras::QTextureAtlasGenerator::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QTextureAtlasGenerator8m_format(
    Qt3DExtras::QTextureAtlasGenerator *self,
    Qt3DRender::QAbstractTexture::TextureFormat value) {
  self->m_format = value;
}

//  reads the data member QOpenGLTexture::PixelFormat
//      Qt3DExtras::QTextureAtlasGenerator::m_pixelFormat
extern "C" Q_DECL_EXPORT
QOpenGLTexture::PixelFormat ritual_get_10Qt3DExtras22QTextureAtlasGenerator13m_pixelFormat(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  return self->m_pixelFormat;
}

//  writes the data member QOpenGLTexture::PixelFormat
//      Qt3DExtras::QTextureAtlasGenerator::m_pixelFormat
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QTextureAtlasGenerator13m_pixelFormat(
    Qt3DExtras::QTextureAtlasGenerator *self,
    QOpenGLTexture::PixelFormat value) {
  self->m_pixelFormat = value;
}

//  reads the data member int
//      Qt3DExtras::QTextureAtlasGenerator::m_generation
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras22QTextureAtlasGenerator12m_generation(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  return self->m_generation;
}

//  writes the data member int
//      Qt3DExtras::QTextureAtlasGenerator::m_generation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QTextureAtlasGenerator12m_generation(
    Qt3DExtras::QTextureAtlasGenerator *self,
    int value) {
  self->m_generation = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DExtras::QTextureAtlasGenerator::m_atlasId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DExtras22QTextureAtlasGenerator9m_atlasId(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  return &self->m_atlasId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DExtras::QTextureAtlasGenerator::m_atlasId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QTextureAtlasGenerator9m_atlasId(
    Qt3DExtras::QTextureAtlasGenerator *self,
    const Qt3DCore::QNodeId *value) {
  self->m_atlasId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DExtras::QTextureAtlasGenerator::QTextureAtlasGenerator(const
//      QTextureAtlasPrivate *texAtlas)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasGenerator *ritual_ZN10Qt3DExtras22QTextureAtlasGeneratorC1EPKNS_20QTextureAtlasPrivateE(
    const Qt3DExtras::QTextureAtlasPrivate *texAtlas) {
  return new CuteQt3DExtras_QTextureAtlasGenerator(texAtlas);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QTextureAtlasDataPtr
//      Qt3DExtras::QTextureAtlasGenerator::m_data
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DExtras::QTextureAtlasData> *ritual_get_10Qt3DExtras22QTextureAtlasGenerator6m_data(
    Qt3DExtras::QTextureAtlasGenerator *self) {
  return new QSharedPointer<Qt3DExtras::QTextureAtlasData>(self->m_data);
}

//  writes the data member QTextureAtlasDataPtr
//      Qt3DExtras::QTextureAtlasGenerator::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QTextureAtlasGenerator6m_data(
    Qt3DExtras::QTextureAtlasGenerator *self,
    const QSharedPointer<Qt3DExtras::QTextureAtlasData> *value) {
  self->m_data = value ? *value : QSharedPointer<Qt3DExtras::QTextureAtlasData>();
}

//  a QSharedPointer<Qt3DRender::QTextureData> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureData *ritual_get_Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DRender_QTextureData(
    QSharedPointer<Qt3DRender::QTextureData> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureData> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureData> *ritual_share_Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DRender_QTextureData(
    Qt3DRender::QTextureData *self) {
  return new QSharedPointer<Qt3DRender::QTextureData>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DRender_QTextureData(
    QSharedPointer<Qt3DRender::QTextureData> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DExtras::QTextureAtlasData> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasData *ritual_get_Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DExtras_QTextureAtlasData(
    QSharedPointer<Qt3DExtras::QTextureAtlasData> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DExtras::QTextureAtlasData> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DExtras::QTextureAtlasData> *ritual_share_Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DExtras_QTextureAtlasData(
    Qt3DExtras::QTextureAtlasData *self) {
  return new QSharedPointer<Qt3DExtras::QTextureAtlasData>(self);
}

//  a QSharedPointer<Qt3DExtras::QTextureAtlasData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DExtras_QTextureAtlasData(
    QSharedPointer<Qt3DExtras::QTextureAtlasData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QTextureAtlasGenerator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QTextureAtlasGenerator() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QTextureAtlasGenerator>());
}
