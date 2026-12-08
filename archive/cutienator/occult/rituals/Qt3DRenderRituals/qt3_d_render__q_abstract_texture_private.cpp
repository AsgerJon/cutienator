//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qabstracttexture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qabstracttexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  Qt3DRender::QAbstractTexturePrivate::QAbstractTexturePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexturePrivate *ritual_ZN10Qt3DRender23QAbstractTexturePrivateC1Ev() {
  return new Qt3DRender::QAbstractTexturePrivate();
}

//  QAbstractTexture *Qt3DRender::QAbstractTexturePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_ZN10Qt3DRender23QAbstractTexturePrivate6q_funcEv(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->q_func();
}

//  const QAbstractTexture *Qt3DRender::QAbstractTexturePrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QAbstractTexture *ritual_ZNK10Qt3DRender23QAbstractTexturePrivate6q_funcEv(
    const Qt3DRender::QAbstractTexturePrivate *self) {
  return self->q_func();
}

//  QTextureGeneratorPtr Qt3DRender::QAbstractTexturePrivate::dataFunctor()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureGeneratorPtr *ritual_ZNK10Qt3DRender23QAbstractTexturePrivate11dataFunctorEv(
    const Qt3DRender::QAbstractTexturePrivate *self) {
  return new Qt3DRender::QTextureGeneratorPtr(self->dataFunctor());
}

//  void Qt3DRender::QAbstractTexturePrivate::setDataFunctor(const
//      QTextureGeneratorPtr &generator)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QAbstractTexturePrivate14setDataFunctorERK14QSharedPointerINS_17QTextureGeneratorEE(
    Qt3DRender::QAbstractTexturePrivate *self,
    const Qt3DRender::QTextureGeneratorPtr *generator) {
  self->setDataFunctor(*generator);
}

//  void
//      Qt3DRender::QAbstractTexturePrivate::setStatus(QAbstractTexture::Stat
//      us status)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QAbstractTexturePrivate9setStatusENS_16QAbstractTexture6StatusE(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::Status status) {
  self->setStatus(status);
}

//  void Qt3DRender::QAbstractTexturePrivate::setHandle(const QVariant
//      &handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QAbstractTexturePrivate9setHandleERK8QVariant(
    Qt3DRender::QAbstractTexturePrivate *self,
    const QVariant *handle) {
  self->setHandle(*handle);
}

//  void Qt3DRender::QAbstractTexturePrivate::setHandleType(QAbstractTexture:
//      :HandleType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QAbstractTexturePrivate13setHandleTypeENS_16QAbstractTexture10HandleTypeE(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::HandleType type) {
  self->setHandleType(type);
}

//  a Qt3DRender::QTextureGeneratorPtr a ritual of
//      Qt3DRender::QAbstractTexturePrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractTexturePrivate__Qt3DRender_QTextureGeneratorPtr(
    Qt3DRender::QTextureGeneratorPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/qabstracttextureimage.h>
#include <Qt3DRender/qtexturedataupdate.h>
#include <QtCore/qlist.h>

//  reads the data member QAbstractTexture::Target
//      Qt3DRender::QAbstractTexturePrivate::m_target
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Target ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_target(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_target;
}

//  writes the data member QAbstractTexture::Target
//      Qt3DRender::QAbstractTexturePrivate::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_target(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::Target value) {
  self->m_target = value;
}

//  reads the data member QAbstractTexture::TextureFormat
//      Qt3DRender::QAbstractTexturePrivate::m_format
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::TextureFormat ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_format(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_format;
}

//  writes the data member QAbstractTexture::TextureFormat
//      Qt3DRender::QAbstractTexturePrivate::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_format(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::TextureFormat value) {
  self->m_format = value;
}

//  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate7m_width(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_width;
}

//  writes the data member int Qt3DRender::QAbstractTexturePrivate::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate7m_width(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_width = value;
}

//  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_height(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_height;
}

//  writes the data member int Qt3DRender::QAbstractTexturePrivate::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_height(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_height = value;
}

//  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_depth
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate7m_depth(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_depth;
}

//  writes the data member int Qt3DRender::QAbstractTexturePrivate::m_depth
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate7m_depth(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_depth = value;
}

//  reads the data member bool
//      Qt3DRender::QAbstractTexturePrivate::m_autoMipMap
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender23QAbstractTexturePrivate12m_autoMipMap(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_autoMipMap;
}

//  writes the data member bool
//      Qt3DRender::QAbstractTexturePrivate::m_autoMipMap
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate12m_autoMipMap(
    Qt3DRender::QAbstractTexturePrivate *self,
    bool value) {
  self->m_autoMipMap = value;
}

//  reads the data member QAbstractTexture::Filter
//      Qt3DRender::QAbstractTexturePrivate::m_minFilter
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Filter ritual_get_10Qt3DRender23QAbstractTexturePrivate11m_minFilter(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_minFilter;
}

//  writes the data member QAbstractTexture::Filter
//      Qt3DRender::QAbstractTexturePrivate::m_minFilter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate11m_minFilter(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::Filter value) {
  self->m_minFilter = value;
}

//  reads the data member QAbstractTexture::Filter
//      Qt3DRender::QAbstractTexturePrivate::m_magFilter
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Filter ritual_get_10Qt3DRender23QAbstractTexturePrivate11m_magFilter(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_magFilter;
}

//  writes the data member QAbstractTexture::Filter
//      Qt3DRender::QAbstractTexturePrivate::m_magFilter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate11m_magFilter(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::Filter value) {
  self->m_magFilter = value;
}

//  reads the data member QAbstractTexture::Status
//      Qt3DRender::QAbstractTexturePrivate::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Status ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_status(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_status;
}

//  writes the data member QAbstractTexture::Status
//      Qt3DRender::QAbstractTexturePrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_status(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::Status value) {
  self->m_status = value;
}

//  reads the data member float
//      Qt3DRender::QAbstractTexturePrivate::m_maximumAnisotropy
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender23QAbstractTexturePrivate19m_maximumAnisotropy(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_maximumAnisotropy;
}

//  writes the data member float
//      Qt3DRender::QAbstractTexturePrivate::m_maximumAnisotropy
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate19m_maximumAnisotropy(
    Qt3DRender::QAbstractTexturePrivate *self,
    float value) {
  self->m_maximumAnisotropy = value;
}

//  reads the data member QAbstractTexture::ComparisonFunction
//      Qt3DRender::QAbstractTexturePrivate::m_comparisonFunction
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::ComparisonFunction ritual_get_10Qt3DRender23QAbstractTexturePrivate20m_comparisonFunction(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_comparisonFunction;
}

//  writes the data member QAbstractTexture::ComparisonFunction
//      Qt3DRender::QAbstractTexturePrivate::m_comparisonFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate20m_comparisonFunction(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::ComparisonFunction value) {
  self->m_comparisonFunction = value;
}

//  reads the data member QAbstractTexture::ComparisonMode
//      Qt3DRender::QAbstractTexturePrivate::m_comparisonMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::ComparisonMode ritual_get_10Qt3DRender23QAbstractTexturePrivate16m_comparisonMode(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_comparisonMode;
}

//  writes the data member QAbstractTexture::ComparisonMode
//      Qt3DRender::QAbstractTexturePrivate::m_comparisonMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate16m_comparisonMode(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::ComparisonMode value) {
  self->m_comparisonMode = value;
}

//  reads the data member QList<QAbstractTextureImage *>
//      Qt3DRender::QAbstractTexturePrivate::m_textureImages
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QAbstractTextureImage *> *ritual_get_10Qt3DRender23QAbstractTexturePrivate15m_textureImages(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return &self->m_textureImages;
}

//  writes the data member QList<QAbstractTextureImage *>
//      Qt3DRender::QAbstractTexturePrivate::m_textureImages
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate15m_textureImages(
    Qt3DRender::QAbstractTexturePrivate *self,
    const QList<Qt3DRender::QAbstractTextureImage *> *value) {
  self->m_textureImages = *value;
}

//  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_layers
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_layers(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_layers;
}

//  writes the data member int Qt3DRender::QAbstractTexturePrivate::m_layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_layers(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_layers = value;
}

//  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_samples
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate9m_samples(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_samples;
}

//  writes the data member int Qt3DRender::QAbstractTexturePrivate::m_samples
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate9m_samples(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_samples = value;
}

//  reads the data member int
//      Qt3DRender::QAbstractTexturePrivate::m_mipmapLevels
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate14m_mipmapLevels(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_mipmapLevels;
}

//  writes the data member int
//      Qt3DRender::QAbstractTexturePrivate::m_mipmapLevels
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate14m_mipmapLevels(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_mipmapLevels = value;
}

//  reads the data member int
//      Qt3DRender::QAbstractTexturePrivate::m_sharedTextureId
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QAbstractTexturePrivate17m_sharedTextureId(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_sharedTextureId;
}

//  writes the data member int
//      Qt3DRender::QAbstractTexturePrivate::m_sharedTextureId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate17m_sharedTextureId(
    Qt3DRender::QAbstractTexturePrivate *self,
    int value) {
  self->m_sharedTextureId = value;
}

//  reads the data member QAbstractTexture::HandleType
//      Qt3DRender::QAbstractTexturePrivate::m_handleType
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::HandleType ritual_get_10Qt3DRender23QAbstractTexturePrivate12m_handleType(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return self->m_handleType;
}

//  writes the data member QAbstractTexture::HandleType
//      Qt3DRender::QAbstractTexturePrivate::m_handleType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate12m_handleType(
    Qt3DRender::QAbstractTexturePrivate *self,
    Qt3DRender::QAbstractTexture::HandleType value) {
  self->m_handleType = value;
}

//  reads the data member QVariant
//      Qt3DRender::QAbstractTexturePrivate::m_handle
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_handle(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return &self->m_handle;
}

//  writes the data member QVariant
//      Qt3DRender::QAbstractTexturePrivate::m_handle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_handle(
    Qt3DRender::QAbstractTexturePrivate *self,
    const QVariant *value) {
  self->m_handle = *value;
}

//  reads the data member QList<QTextureDataUpdate>
//      Qt3DRender::QAbstractTexturePrivate::m_pendingDataUpdates
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QTextureDataUpdate> *ritual_get_10Qt3DRender23QAbstractTexturePrivate20m_pendingDataUpdates(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return &self->m_pendingDataUpdates;
}

//  writes the data member QList<QTextureDataUpdate>
//      Qt3DRender::QAbstractTexturePrivate::m_pendingDataUpdates
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate20m_pendingDataUpdates(
    Qt3DRender::QAbstractTexturePrivate *self,
    const QList<Qt3DRender::QTextureDataUpdate> *value) {
  self->m_pendingDataUpdates = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/private/qtexturegenerator_p.h>

//  reads the data member QTextureGeneratorPtr
//      Qt3DRender::QAbstractTexturePrivate::m_dataFunctor
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureGenerator> *ritual_get_10Qt3DRender23QAbstractTexturePrivate13m_dataFunctor(
    Qt3DRender::QAbstractTexturePrivate *self) {
  return new QSharedPointer<Qt3DRender::QTextureGenerator>(self->m_dataFunctor);
}

//  writes the data member QTextureGeneratorPtr
//      Qt3DRender::QAbstractTexturePrivate::m_dataFunctor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QAbstractTexturePrivate13m_dataFunctor(
    Qt3DRender::QAbstractTexturePrivate *self,
    const QSharedPointer<Qt3DRender::QTextureGenerator> *value) {
  self->m_dataFunctor = value ? *value : QSharedPointer<Qt3DRender::QTextureGenerator>();
}

//  a QSharedPointer<Qt3DRender::QTextureGenerator> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureGenerator *ritual_get_Qt3DRender_QAbstractTexturePrivate__qsp_Qt3DRender_QTextureGenerator(
    QSharedPointer<Qt3DRender::QTextureGenerator> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureGenerator> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureGenerator> *ritual_share_Qt3DRender_QAbstractTexturePrivate__qsp_Qt3DRender_QTextureGenerator(
    Qt3DRender::QTextureGenerator *self) {
  return new QSharedPointer<Qt3DRender::QTextureGenerator>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureGenerator> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractTexturePrivate__qsp_Qt3DRender_QTextureGenerator(
    QSharedPointer<Qt3DRender::QTextureGenerator> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QAbstractTexturePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QAbstractTexturePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QAbstractTexturePrivate>());
}
