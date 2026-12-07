//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/statevariant_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/statevariant_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::StateVariant::u_Data::u_Data()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StateVariant::u_Data *ritual_ZN10Qt3DRender6Render12StateVariant6u_DataC1Ev() {
  return new Qt3DRender::Render::StateVariant::u_Data();
}

//  Qt3DRender::Render::StateVariant::u_Data::u_Data(const u_Data &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StateVariant::u_Data *ritual_ZN10Qt3DRender6Render12StateVariant6u_DataC1ERKS2_(
    const Qt3DRender::Render::StateVariant::u_Data *other) {
  return new Qt3DRender::Render::StateVariant::u_Data(*other);
}

//  u_Data &Qt3DRender::Render::StateVariant::u_Data::operator=(const u_Data
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StateVariant::u_Data *ritual_ZN10Qt3DRender6Render12StateVariant6u_DataaSERKS2_(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::StateVariant::u_Data *other) {
  return &(self->operator=(*other));
}

//  Qt3DRender::Render::StateVariant::u_Data::~u_Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12StateVariant6u_DataD1Ev(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/renderstates_p.h>

//  reads the data member BlendEquationArguments
//      Qt3DRender::Render::StateVariant::u_Data::blendEquationArguments
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BlendEquationArguments *ritual_get_10Qt3DRender6Render12StateVariant6u_Data22blendEquationArguments(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->blendEquationArguments;
}

//  writes the data member BlendEquationArguments
//      Qt3DRender::Render::StateVariant::u_Data::blendEquationArguments
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data22blendEquationArguments(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::BlendEquationArguments *value) {
  self->blendEquationArguments = *value;
}

//  reads the data member BlendEquation
//      Qt3DRender::Render::StateVariant::u_Data::blendEquation
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BlendEquation *ritual_get_10Qt3DRender6Render12StateVariant6u_Data13blendEquation(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->blendEquation;
}

//  writes the data member BlendEquation
//      Qt3DRender::Render::StateVariant::u_Data::blendEquation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data13blendEquation(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::BlendEquation *value) {
  self->blendEquation = *value;
}

//  reads the data member AlphaFunc
//      Qt3DRender::Render::StateVariant::u_Data::alphaFunc
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AlphaFunc *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9alphaFunc(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->alphaFunc;
}

//  writes the data member AlphaFunc
//      Qt3DRender::Render::StateVariant::u_Data::alphaFunc
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9alphaFunc(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::AlphaFunc *value) {
  self->alphaFunc = *value;
}

//  reads the data member MSAAEnabled
//      Qt3DRender::Render::StateVariant::u_Data::msaaEnabled
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MSAAEnabled *ritual_get_10Qt3DRender6Render12StateVariant6u_Data11msaaEnabled(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->msaaEnabled;
}

//  writes the data member MSAAEnabled
//      Qt3DRender::Render::StateVariant::u_Data::msaaEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data11msaaEnabled(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::MSAAEnabled *value) {
  self->msaaEnabled = *value;
}

//  reads the data member DepthRange
//      Qt3DRender::Render::StateVariant::u_Data::depthRange
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::DepthRange *ritual_get_10Qt3DRender6Render12StateVariant6u_Data10depthRange(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->depthRange;
}

//  writes the data member DepthRange
//      Qt3DRender::Render::StateVariant::u_Data::depthRange
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data10depthRange(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::DepthRange *value) {
  self->depthRange = *value;
}

//  reads the data member DepthTest
//      Qt3DRender::Render::StateVariant::u_Data::depthTest
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::DepthTest *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9depthTest(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->depthTest;
}

//  writes the data member DepthTest
//      Qt3DRender::Render::StateVariant::u_Data::depthTest
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9depthTest(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::DepthTest *value) {
  self->depthTest = *value;
}

//  reads the data member NoDepthMask
//      Qt3DRender::Render::StateVariant::u_Data::noDepthMask
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NoDepthMask *ritual_get_10Qt3DRender6Render12StateVariant6u_Data11noDepthMask(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->noDepthMask;
}

//  writes the data member NoDepthMask
//      Qt3DRender::Render::StateVariant::u_Data::noDepthMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data11noDepthMask(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::NoDepthMask *value) {
  self->noDepthMask = *value;
}

//  reads the data member CullFace
//      Qt3DRender::Render::StateVariant::u_Data::cullFace
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CullFace *ritual_get_10Qt3DRender6Render12StateVariant6u_Data8cullFace(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->cullFace;
}

//  writes the data member CullFace
//      Qt3DRender::Render::StateVariant::u_Data::cullFace
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data8cullFace(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::CullFace *value) {
  self->cullFace = *value;
}

//  reads the data member FrontFace
//      Qt3DRender::Render::StateVariant::u_Data::frontFace
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrontFace *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9frontFace(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->frontFace;
}

//  writes the data member FrontFace
//      Qt3DRender::Render::StateVariant::u_Data::frontFace
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9frontFace(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::FrontFace *value) {
  self->frontFace = *value;
}

//  reads the data member Dithering
//      Qt3DRender::Render::StateVariant::u_Data::dithering
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Dithering *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9dithering(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->dithering;
}

//  writes the data member Dithering
//      Qt3DRender::Render::StateVariant::u_Data::dithering
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9dithering(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::Dithering *value) {
  self->dithering = *value;
}

//  reads the data member ScissorTest
//      Qt3DRender::Render::StateVariant::u_Data::scissorTest
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ScissorTest *ritual_get_10Qt3DRender6Render12StateVariant6u_Data11scissorTest(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->scissorTest;
}

//  writes the data member ScissorTest
//      Qt3DRender::Render::StateVariant::u_Data::scissorTest
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data11scissorTest(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::ScissorTest *value) {
  self->scissorTest = *value;
}

//  reads the data member StencilTest
//      Qt3DRender::Render::StateVariant::u_Data::stencilTest
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StencilTest *ritual_get_10Qt3DRender6Render12StateVariant6u_Data11stencilTest(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->stencilTest;
}

//  writes the data member StencilTest
//      Qt3DRender::Render::StateVariant::u_Data::stencilTest
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data11stencilTest(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::StencilTest *value) {
  self->stencilTest = *value;
}

//  reads the data member AlphaCoverage
//      Qt3DRender::Render::StateVariant::u_Data::alphaCoverage
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AlphaCoverage *ritual_get_10Qt3DRender6Render12StateVariant6u_Data13alphaCoverage(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->alphaCoverage;
}

//  writes the data member AlphaCoverage
//      Qt3DRender::Render::StateVariant::u_Data::alphaCoverage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data13alphaCoverage(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::AlphaCoverage *value) {
  self->alphaCoverage = *value;
}

//  reads the data member PointSize
//      Qt3DRender::Render::StateVariant::u_Data::pointSize
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PointSize *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9pointSize(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->pointSize;
}

//  writes the data member PointSize
//      Qt3DRender::Render::StateVariant::u_Data::pointSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9pointSize(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::PointSize *value) {
  self->pointSize = *value;
}

//  reads the data member PolygonOffset
//      Qt3DRender::Render::StateVariant::u_Data::polygonOffset
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PolygonOffset *ritual_get_10Qt3DRender6Render12StateVariant6u_Data13polygonOffset(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->polygonOffset;
}

//  writes the data member PolygonOffset
//      Qt3DRender::Render::StateVariant::u_Data::polygonOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data13polygonOffset(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::PolygonOffset *value) {
  self->polygonOffset = *value;
}

//  reads the data member ColorMask
//      Qt3DRender::Render::StateVariant::u_Data::colorMask
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ColorMask *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9colorMask(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->colorMask;
}

//  writes the data member ColorMask
//      Qt3DRender::Render::StateVariant::u_Data::colorMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9colorMask(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::ColorMask *value) {
  self->colorMask = *value;
}

//  reads the data member ClipPlane
//      Qt3DRender::Render::StateVariant::u_Data::clipPlane
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ClipPlane *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9clipPlane(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->clipPlane;
}

//  writes the data member ClipPlane
//      Qt3DRender::Render::StateVariant::u_Data::clipPlane
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9clipPlane(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::ClipPlane *value) {
  self->clipPlane = *value;
}

//  reads the data member SeamlessCubemap
//      Qt3DRender::Render::StateVariant::u_Data::seamlessCubemap
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SeamlessCubemap *ritual_get_10Qt3DRender6Render12StateVariant6u_Data15seamlessCubemap(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->seamlessCubemap;
}

//  writes the data member SeamlessCubemap
//      Qt3DRender::Render::StateVariant::u_Data::seamlessCubemap
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data15seamlessCubemap(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::SeamlessCubemap *value) {
  self->seamlessCubemap = *value;
}

//  reads the data member StencilOp
//      Qt3DRender::Render::StateVariant::u_Data::stencilOp
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StencilOp *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9stencilOp(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->stencilOp;
}

//  writes the data member StencilOp
//      Qt3DRender::Render::StateVariant::u_Data::stencilOp
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9stencilOp(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::StencilOp *value) {
  self->stencilOp = *value;
}

//  reads the data member StencilMask
//      Qt3DRender::Render::StateVariant::u_Data::stencilMask
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StencilMask *ritual_get_10Qt3DRender6Render12StateVariant6u_Data11stencilMask(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->stencilMask;
}

//  writes the data member StencilMask
//      Qt3DRender::Render::StateVariant::u_Data::stencilMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data11stencilMask(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::StencilMask *value) {
  self->stencilMask = *value;
}

//  reads the data member LineWidth
//      Qt3DRender::Render::StateVariant::u_Data::lineWidth
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LineWidth *ritual_get_10Qt3DRender6Render12StateVariant6u_Data9lineWidth(
    Qt3DRender::Render::StateVariant::u_Data *self) {
  return &self->lineWidth;
}

//  writes the data member LineWidth
//      Qt3DRender::Render::StateVariant::u_Data::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12StateVariant6u_Data9lineWidth(
    Qt3DRender::Render::StateVariant::u_Data *self,
    const Qt3DRender::Render::LineWidth *value) {
  self->lineWidth = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::StateVariant::u_Data, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_StateVariant_u_Data() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::StateVariant::u_Data>());
}
