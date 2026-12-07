//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/texture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/texture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::Texture::TextureUpdateInfo::~TextureUpdateInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render7Texture17TextureUpdateInfoD1Ev(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  Qt3DRender::Render::Texture::TextureUpdateInfo::TextureUpdateInfo()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Texture::TextureUpdateInfo *ritual_ZN10Qt3DRender6Render7Texture17TextureUpdateInfoC1Ev() {
  return new Qt3DRender::Render::Texture::TextureUpdateInfo();
}

//  Qt3DRender::Render::Texture::TextureUpdateInfo::TextureUpdateInfo(const
//      Qt3DRender::Render::Texture::TextureUpdateInfo &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Texture::TextureUpdateInfo *ritual_ZN10Qt3DRender6Render7Texture17TextureUpdateInfoC1ERKS2_(
    const Qt3DRender::Render::Texture::TextureUpdateInfo *other) {
  return new Qt3DRender::Render::Texture::TextureUpdateInfo(*other);
}

//  reads the data member TextureProperties
//      Qt3DRender::Render::Texture::TextureUpdateInfo::properties
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureProperties *ritual_get_10Qt3DRender6Render7Texture17TextureUpdateInfo10properties(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self) {
  return &self->properties;
}

//  writes the data member TextureProperties
//      Qt3DRender::Render::Texture::TextureUpdateInfo::properties
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render7Texture17TextureUpdateInfo10properties(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self,
    const Qt3DRender::Render::TextureProperties *value) {
  self->properties = *value;
}

//  reads the data member QVariant
//      Qt3DRender::Render::Texture::TextureUpdateInfo::handle
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender6Render7Texture17TextureUpdateInfo6handle(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self) {
  return &self->handle;
}

//  writes the data member QVariant
//      Qt3DRender::Render::Texture::TextureUpdateInfo::handle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render7Texture17TextureUpdateInfo6handle(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self,
    const QVariant *value) {
  self->handle = *value;
}

//  reads the data member QAbstractTexture::HandleType
//      Qt3DRender::Render::Texture::TextureUpdateInfo::handleType
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::HandleType ritual_get_10Qt3DRender6Render7Texture17TextureUpdateInfo10handleType(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self) {
  return self->handleType;
}

//  writes the data member QAbstractTexture::HandleType
//      Qt3DRender::Render::Texture::TextureUpdateInfo::handleType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render7Texture17TextureUpdateInfo10handleType(
    Qt3DRender::Render::Texture::TextureUpdateInfo *self,
    Qt3DRender::QAbstractTexture::HandleType value) {
  self->handleType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Texture::TextureUpdateInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Texture_TextureUpdateInfo() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Texture::TextureUpdateInfo>());
}
