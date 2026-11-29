//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiTexture::~QSSGRhiTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRhiTextureD1Ev(QSSGRhiTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  QSSGRhiTexture::QSSGRhiTexture()
extern "C" Q_DECL_EXPORT
QSSGRhiTexture *ritual_ZN14QSSGRhiTextureC1Ev() {
  return new QSSGRhiTexture();
}

//  QSSGRhiTexture::QSSGRhiTexture(const QSSGRhiTexture &other)
extern "C" Q_DECL_EXPORT
QSSGRhiTexture *ritual_ZN14QSSGRhiTextureC1ERKS_(
    const QSSGRhiTexture *other) {
  return new QSSGRhiTexture(*other);
}

//  reads the data member QByteArray QSSGRhiTexture::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSSGRhiTexture4name(QSSGRhiTexture *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGRhiTexture::name
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRhiTexture4name(
    QSSGRhiTexture *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QRhiTexture * QSSGRhiTexture::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_14QSSGRhiTexture7texture(QSSGRhiTexture *self) {
  return self->texture;
}

//  writes the data member QRhiTexture * QSSGRhiTexture::texture
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRhiTexture7texture(
    QSSGRhiTexture *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QSSGRhiSamplerDescription
//      QSSGRhiTexture::samplerDesc
extern "C" Q_DECL_EXPORT
QSSGRhiSamplerDescription *ritual_get_14QSSGRhiTexture11samplerDesc(
    QSSGRhiTexture *self) {
  return &self->samplerDesc;
}

//  writes the data member QSSGRhiSamplerDescription
//      QSSGRhiTexture::samplerDesc
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRhiTexture11samplerDesc(
    QSSGRhiTexture *self,
    const QSSGRhiSamplerDescription *value) {
  self->samplerDesc = *value;
}
