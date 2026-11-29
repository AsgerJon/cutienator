//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderShaderMetadata::Image::Image()
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_ZN24QSSGRenderShaderMetadata5ImageC1Ev() {
  return new QSSGRenderShaderMetadata::Image();
}

//  QSSGRenderShaderMetadata::Image::Image(const Uniform &u)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_ZN24QSSGRenderShaderMetadata5ImageC1ERKNS_7UniformE(
    const QSSGRenderShaderMetadata::Uniform *u) {
  return new QSSGRenderShaderMetadata::Image(*u);
}

//  QSSGRenderShaderMetadata::Image::~Image()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderShaderMetadata5ImageD1Ev(
    QSSGRenderShaderMetadata::Image *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGRenderShaderMetadata::Image::Image(const
//      QSSGRenderShaderMetadata::Image &other)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_ZN24QSSGRenderShaderMetadata5ImageC1ERKS0_(
    const QSSGRenderShaderMetadata::Image *other) {
  return new QSSGRenderShaderMetadata::Image(*other);
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::Image::imageType
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata5Image9imageType(
    QSSGRenderShaderMetadata::Image *self) {
  return &self->imageType;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::Image::imageType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata5Image9imageType(
    QSSGRenderShaderMetadata::Image *self,
    const QByteArray *value) {
  self->imageType = *value;
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::Image::qualifiers
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata5Image10qualifiers(
    QSSGRenderShaderMetadata::Image *self) {
  return &self->qualifiers;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::Image::qualifiers
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata5Image10qualifiers(
    QSSGRenderShaderMetadata::Image *self,
    const QByteArray *value) {
  self->qualifiers = *value;
}
