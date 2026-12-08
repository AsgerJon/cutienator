//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBufferManager::CustomImageCacheKey::~CustomImageCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGBufferManager19CustomImageCacheKeyD1Ev(
    QSSGBufferManager::CustomImageCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  QSSGBufferManager::CustomImageCacheKey::CustomImageCacheKey()
extern "C" Q_DECL_EXPORT
QSSGBufferManager::CustomImageCacheKey *ritual_ZN17QSSGBufferManager19CustomImageCacheKeyC1Ev() {
  return new QSSGBufferManager::CustomImageCacheKey();
}

//  QSSGBufferManager::CustomImageCacheKey::CustomImageCacheKey(const
//      QSSGBufferManager::CustomImageCacheKey &other)
extern "C" Q_DECL_EXPORT
QSSGBufferManager::CustomImageCacheKey *ritual_ZN17QSSGBufferManager19CustomImageCacheKeyC1ERKS0_(
    const QSSGBufferManager::CustomImageCacheKey *other) {
  return new QSSGBufferManager::CustomImageCacheKey(*other);
}

//  reads the data member QSSGRenderTextureData *
//      QSSGBufferManager::CustomImageCacheKey::data
extern "C" Q_DECL_EXPORT
QSSGRenderTextureData *ritual_get_17QSSGBufferManager19CustomImageCacheKey4data(
    QSSGBufferManager::CustomImageCacheKey *self) {
  return self->data;
}

//  writes the data member QSSGRenderTextureData *
//      QSSGBufferManager::CustomImageCacheKey::data
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager19CustomImageCacheKey4data(
    QSSGBufferManager::CustomImageCacheKey *self,
    QSSGRenderTextureData *value) {
  self->data = value;
}

//  reads the data member QSize
//      QSSGBufferManager::CustomImageCacheKey::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_17QSSGBufferManager19CustomImageCacheKey9pixelSize(
    QSSGBufferManager::CustomImageCacheKey *self) {
  return &self->pixelSize;
}

//  writes the data member QSize
//      QSSGBufferManager::CustomImageCacheKey::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager19CustomImageCacheKey9pixelSize(
    QSSGBufferManager::CustomImageCacheKey *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member MipMode
//      QSSGBufferManager::CustomImageCacheKey::mipMode
extern "C" Q_DECL_EXPORT
QSSGBufferManager::MipMode ritual_get_17QSSGBufferManager19CustomImageCacheKey7mipMode(
    QSSGBufferManager::CustomImageCacheKey *self) {
  return self->mipMode;
}

//  writes the data member MipMode
//      QSSGBufferManager::CustomImageCacheKey::mipMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager19CustomImageCacheKey7mipMode(
    QSSGBufferManager::CustomImageCacheKey *self,
    QSSGBufferManager::MipMode value) {
  self->mipMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBufferManager::CustomImageCacheKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBufferManager_CustomImageCacheKey() {
  return new QMetaType(QMetaType::fromType<QSSGBufferManager::CustomImageCacheKey>());
}
