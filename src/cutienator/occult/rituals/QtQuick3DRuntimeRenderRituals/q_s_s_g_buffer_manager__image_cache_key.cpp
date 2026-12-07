//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBufferManager::ImageCacheKey::~ImageCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGBufferManager13ImageCacheKeyD1Ev(
    QSSGBufferManager::ImageCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrendererutil_p.h>
#include <QtCore/qstring.h>

//  QSSGBufferManager::ImageCacheKey::ImageCacheKey()
extern "C" Q_DECL_EXPORT
QSSGBufferManager::ImageCacheKey *ritual_ZN17QSSGBufferManager13ImageCacheKeyC1Ev() {
  return new QSSGBufferManager::ImageCacheKey();
}

//  QSSGBufferManager::ImageCacheKey::ImageCacheKey(const
//      QSSGBufferManager::ImageCacheKey &other)
extern "C" Q_DECL_EXPORT
QSSGBufferManager::ImageCacheKey *ritual_ZN17QSSGBufferManager13ImageCacheKeyC1ERKS0_(
    const QSSGBufferManager::ImageCacheKey *other) {
  return new QSSGBufferManager::ImageCacheKey(*other);
}

//  reads the data member QSSGRenderPath
//      QSSGBufferManager::ImageCacheKey::path
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_get_17QSSGBufferManager13ImageCacheKey4path(
    QSSGBufferManager::ImageCacheKey *self) {
  return &self->path;
}

//  writes the data member QSSGRenderPath
//      QSSGBufferManager::ImageCacheKey::path
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager13ImageCacheKey4path(
    QSSGBufferManager::ImageCacheKey *self,
    const QSSGRenderPath *value) {
  self->path = *value;
}

//  reads the data member int QSSGBufferManager::ImageCacheKey::mipMode
extern "C" Q_DECL_EXPORT
int ritual_get_17QSSGBufferManager13ImageCacheKey7mipMode(
    QSSGBufferManager::ImageCacheKey *self) {
  return self->mipMode;
}

//  writes the data member int QSSGBufferManager::ImageCacheKey::mipMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager13ImageCacheKey7mipMode(
    QSSGBufferManager::ImageCacheKey *self,
    int value) {
  self->mipMode = value;
}

//  reads the data member int QSSGBufferManager::ImageCacheKey::type
extern "C" Q_DECL_EXPORT
int ritual_get_17QSSGBufferManager13ImageCacheKey4type(
    QSSGBufferManager::ImageCacheKey *self) {
  return self->type;
}

//  writes the data member int QSSGBufferManager::ImageCacheKey::type
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager13ImageCacheKey4type(
    QSSGBufferManager::ImageCacheKey *self,
    int value) {
  self->type = value;
}

//  reads the data member QString QSSGBufferManager::ImageCacheKey::key
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSSGBufferManager13ImageCacheKey3key(
    QSSGBufferManager::ImageCacheKey *self) {
  return new QString(self->key);
}

//  writes the data member QString QSSGBufferManager::ImageCacheKey::key
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager13ImageCacheKey3key(
    QSSGBufferManager::ImageCacheKey *self,
    const QString *value) {
  self->key = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBufferManager::ImageCacheKey, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBufferManager_ImageCacheKey() {
  return new QMetaType(QMetaType::fromType<QSSGBufferManager::ImageCacheKey>());
}
