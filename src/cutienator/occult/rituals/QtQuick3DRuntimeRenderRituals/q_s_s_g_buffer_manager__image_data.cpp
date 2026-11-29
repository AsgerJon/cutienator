//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBufferManager::ImageData::~ImageData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGBufferManager9ImageDataD1Ev(
    QSSGBufferManager::ImageData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h>

//  QSSGBufferManager::ImageData::ImageData()
extern "C" Q_DECL_EXPORT
QSSGBufferManager::ImageData *ritual_ZN17QSSGBufferManager9ImageDataC1Ev() {
  return new QSSGBufferManager::ImageData();
}

//  QSSGBufferManager::ImageData::ImageData(const
//      QSSGBufferManager::ImageData &other)
extern "C" Q_DECL_EXPORT
QSSGBufferManager::ImageData *ritual_ZN17QSSGBufferManager9ImageDataC1ERKS0_(
    const QSSGBufferManager::ImageData *other) {
  return new QSSGBufferManager::ImageData(*other);
}

//  reads the data member QSSGRenderImageTexture
//      QSSGBufferManager::ImageData::renderImageTexture
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_17QSSGBufferManager9ImageData18renderImageTexture(
    QSSGBufferManager::ImageData *self) {
  return &self->renderImageTexture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGBufferManager::ImageData::renderImageTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager9ImageData18renderImageTexture(
    QSSGBufferManager::ImageData *self,
    const QSSGRenderImageTexture *value) {
  self->renderImageTexture = *value;
}

//  reads the data member uint32_t QSSGBufferManager::ImageData::version
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_17QSSGBufferManager9ImageData7version(
    QSSGBufferManager::ImageData *self) {
  return self->version;
}

//  writes the data member uint32_t QSSGBufferManager::ImageData::version
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager9ImageData7version(
    QSSGBufferManager::ImageData *self,
    uint32_t value) {
  self->version = value;
}
