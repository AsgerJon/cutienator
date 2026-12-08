//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h
//  , Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderImageTexture::~QSSGRenderImageTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGRenderImageTextureD1Ev(QSSGRenderImageTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderImageTexture::QSSGRenderImageTexture()
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_ZN22QSSGRenderImageTextureC1Ev() {
  return new QSSGRenderImageTexture();
}

//  QSSGRenderImageTexture::QSSGRenderImageTexture(const
//      QSSGRenderImageTexture &other)
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_ZN22QSSGRenderImageTextureC1ERKS_(
    const QSSGRenderImageTexture *other) {
  return new QSSGRenderImageTexture(*other);
}

//  reads the data member QRhiTexture * QSSGRenderImageTexture::m_texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_22QSSGRenderImageTexture9m_texture(
    QSSGRenderImageTexture *self) {
  return self->m_texture;
}

//  writes the data member QRhiTexture * QSSGRenderImageTexture::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRenderImageTexture9m_texture(
    QSSGRenderImageTexture *self,
    QRhiTexture *value) {
  self->m_texture = value;
}

//  reads the data member int QSSGRenderImageTexture::m_mipmapCount
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGRenderImageTexture13m_mipmapCount(
    QSSGRenderImageTexture *self) {
  return self->m_mipmapCount;
}

//  writes the data member int QSSGRenderImageTexture::m_mipmapCount
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRenderImageTexture13m_mipmapCount(
    QSSGRenderImageTexture *self,
    int value) {
  self->m_mipmapCount = value;
}

//  reads the data member QSSGRenderImageTextureFlags
//      QSSGRenderImageTexture::m_flags
extern "C" Q_DECL_EXPORT
QSSGRenderImageTextureFlags *ritual_get_22QSSGRenderImageTexture7m_flags(
    QSSGRenderImageTexture *self) {
  return &self->m_flags;
}

//  writes the data member QSSGRenderImageTextureFlags
//      QSSGRenderImageTexture::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRenderImageTexture7m_flags(
    QSSGRenderImageTexture *self,
    const QSSGRenderImageTextureFlags *value) {
  self->m_flags = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderImageTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderImageTexture() {
  return new QMetaType(QMetaType::fromType<QSSGRenderImageTexture>());
}
