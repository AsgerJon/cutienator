//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/texture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/texture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool Qt3DRender::Render::TextureParameters::operator==(const
//      TextureParameters &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render17TextureParameterseqERKS1_(
    const Qt3DRender::Render::TextureParameters *self,
    const Qt3DRender::Render::TextureParameters *o) {
  return self->operator==(*o);
}

//  bool Qt3DRender::Render::TextureParameters::operator!=(const
//      TextureParameters &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render17TextureParametersneERKS1_(
    const Qt3DRender::Render::TextureParameters *self,
    const Qt3DRender::Render::TextureParameters *o) {
  return self->operator!=(*o);
}

//  Qt3DRender::Render::TextureParameters::~TextureParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render17TextureParametersD1Ev(
    Qt3DRender::Render::TextureParameters *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::TextureParameters::TextureParameters()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureParameters *ritual_ZN10Qt3DRender6Render17TextureParametersC1Ev() {
  return new Qt3DRender::Render::TextureParameters();
}

//  Qt3DRender::Render::TextureParameters::TextureParameters(const
//      Qt3DRender::Render::TextureParameters &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureParameters *ritual_ZN10Qt3DRender6Render17TextureParametersC1ERKS1_(
    const Qt3DRender::Render::TextureParameters *other) {
  return new Qt3DRender::Render::TextureParameters(*other);
}

//  reads the data member QAbstractTexture::Filter
//      Qt3DRender::Render::TextureParameters::magnificationFilter
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Filter ritual_get_10Qt3DRender6Render17TextureParameters19magnificationFilter(
    Qt3DRender::Render::TextureParameters *self) {
  return self->magnificationFilter;
}

//  writes the data member QAbstractTexture::Filter
//      Qt3DRender::Render::TextureParameters::magnificationFilter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters19magnificationFilter(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QAbstractTexture::Filter value) {
  self->magnificationFilter = value;
}

//  reads the data member QAbstractTexture::Filter
//      Qt3DRender::Render::TextureParameters::minificationFilter
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Filter ritual_get_10Qt3DRender6Render17TextureParameters18minificationFilter(
    Qt3DRender::Render::TextureParameters *self) {
  return self->minificationFilter;
}

//  writes the data member QAbstractTexture::Filter
//      Qt3DRender::Render::TextureParameters::minificationFilter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters18minificationFilter(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QAbstractTexture::Filter value) {
  self->minificationFilter = value;
}

//  reads the data member QTextureWrapMode::WrapMode
//      Qt3DRender::Render::TextureParameters::wrapModeX
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureWrapMode::WrapMode ritual_get_10Qt3DRender6Render17TextureParameters9wrapModeX(
    Qt3DRender::Render::TextureParameters *self) {
  return self->wrapModeX;
}

//  writes the data member QTextureWrapMode::WrapMode
//      Qt3DRender::Render::TextureParameters::wrapModeX
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters9wrapModeX(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QTextureWrapMode::WrapMode value) {
  self->wrapModeX = value;
}

//  reads the data member QTextureWrapMode::WrapMode
//      Qt3DRender::Render::TextureParameters::wrapModeY
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureWrapMode::WrapMode ritual_get_10Qt3DRender6Render17TextureParameters9wrapModeY(
    Qt3DRender::Render::TextureParameters *self) {
  return self->wrapModeY;
}

//  writes the data member QTextureWrapMode::WrapMode
//      Qt3DRender::Render::TextureParameters::wrapModeY
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters9wrapModeY(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QTextureWrapMode::WrapMode value) {
  self->wrapModeY = value;
}

//  reads the data member QTextureWrapMode::WrapMode
//      Qt3DRender::Render::TextureParameters::wrapModeZ
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureWrapMode::WrapMode ritual_get_10Qt3DRender6Render17TextureParameters9wrapModeZ(
    Qt3DRender::Render::TextureParameters *self) {
  return self->wrapModeZ;
}

//  writes the data member QTextureWrapMode::WrapMode
//      Qt3DRender::Render::TextureParameters::wrapModeZ
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters9wrapModeZ(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QTextureWrapMode::WrapMode value) {
  self->wrapModeZ = value;
}

//  reads the data member float
//      Qt3DRender::Render::TextureParameters::maximumAnisotropy
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render17TextureParameters17maximumAnisotropy(
    Qt3DRender::Render::TextureParameters *self) {
  return self->maximumAnisotropy;
}

//  writes the data member float
//      Qt3DRender::Render::TextureParameters::maximumAnisotropy
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters17maximumAnisotropy(
    Qt3DRender::Render::TextureParameters *self,
    float value) {
  self->maximumAnisotropy = value;
}

//  reads the data member QAbstractTexture::ComparisonFunction
//      Qt3DRender::Render::TextureParameters::comparisonFunction
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::ComparisonFunction ritual_get_10Qt3DRender6Render17TextureParameters18comparisonFunction(
    Qt3DRender::Render::TextureParameters *self) {
  return self->comparisonFunction;
}

//  writes the data member QAbstractTexture::ComparisonFunction
//      Qt3DRender::Render::TextureParameters::comparisonFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters18comparisonFunction(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QAbstractTexture::ComparisonFunction value) {
  self->comparisonFunction = value;
}

//  reads the data member QAbstractTexture::ComparisonMode
//      Qt3DRender::Render::TextureParameters::comparisonMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::ComparisonMode ritual_get_10Qt3DRender6Render17TextureParameters14comparisonMode(
    Qt3DRender::Render::TextureParameters *self) {
  return self->comparisonMode;
}

//  writes the data member QAbstractTexture::ComparisonMode
//      Qt3DRender::Render::TextureParameters::comparisonMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureParameters14comparisonMode(
    Qt3DRender::Render::TextureParameters *self,
    Qt3DRender::QAbstractTexture::ComparisonMode value) {
  self->comparisonMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::TextureParameters, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_TextureParameters() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::TextureParameters>());
}
