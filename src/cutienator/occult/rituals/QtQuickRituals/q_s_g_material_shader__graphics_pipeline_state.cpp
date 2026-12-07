//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgmaterialshader.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgmaterialshader.h>

//  QSGMaterialShader::GraphicsPipelineState::~GraphicsPipelineState()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShader21GraphicsPipelineStateD1Ev(
    QSGMaterialShader::GraphicsPipelineState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  QSGMaterialShader::GraphicsPipelineState::GraphicsPipelineState()
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState *ritual_ZN17QSGMaterialShader21GraphicsPipelineStateC1Ev() {
  return new QSGMaterialShader::GraphicsPipelineState();
}

//  QSGMaterialShader::GraphicsPipelineState::GraphicsPipelineState(const
//      QSGMaterialShader::GraphicsPipelineState &other)
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState *ritual_ZN17QSGMaterialShader21GraphicsPipelineStateC1ERKS0_(
    const QSGMaterialShader::GraphicsPipelineState *other) {
  return new QSGMaterialShader::GraphicsPipelineState(*other);
}

//  reads the data member bool
//      QSGMaterialShader::GraphicsPipelineState::blendEnable
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSGMaterialShader21GraphicsPipelineState11blendEnable(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->blendEnable;
}

//  writes the data member bool
//      QSGMaterialShader::GraphicsPipelineState::blendEnable
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState11blendEnable(
    QSGMaterialShader::GraphicsPipelineState *self,
    bool value) {
  self->blendEnable = value;
}

//  reads the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::srcColor
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::BlendFactor ritual_get_17QSGMaterialShader21GraphicsPipelineState8srcColor(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->srcColor;
}

//  writes the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::srcColor
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState8srcColor(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::BlendFactor value) {
  self->srcColor = value;
}

//  reads the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::dstColor
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::BlendFactor ritual_get_17QSGMaterialShader21GraphicsPipelineState8dstColor(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->dstColor;
}

//  writes the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::dstColor
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState8dstColor(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::BlendFactor value) {
  self->dstColor = value;
}

//  reads the data member ColorMask
//      QSGMaterialShader::GraphicsPipelineState::colorWrite
extern "C" Q_DECL_EXPORT
int ritual_get_17QSGMaterialShader21GraphicsPipelineState10colorWrite(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return static_cast<int>(self->colorWrite.toInt());
}

//  writes the data member ColorMask
//      QSGMaterialShader::GraphicsPipelineState::colorWrite
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState10colorWrite(
    QSGMaterialShader::GraphicsPipelineState *self,
    int value) {
  self->colorWrite = QFlags<QSGMaterialShader::GraphicsPipelineState::ColorMaskComponent>::fromInt(value);
}

//  reads the data member QColor
//      QSGMaterialShader::GraphicsPipelineState::blendConstant
extern "C" Q_DECL_EXPORT
QColor *ritual_get_17QSGMaterialShader21GraphicsPipelineState13blendConstant(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return &self->blendConstant;
}

//  writes the data member QColor
//      QSGMaterialShader::GraphicsPipelineState::blendConstant
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState13blendConstant(
    QSGMaterialShader::GraphicsPipelineState *self,
    const QColor *value) {
  self->blendConstant = *value;
}

//  reads the data member CullMode
//      QSGMaterialShader::GraphicsPipelineState::cullMode
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::CullMode ritual_get_17QSGMaterialShader21GraphicsPipelineState8cullMode(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->cullMode;
}

//  writes the data member CullMode
//      QSGMaterialShader::GraphicsPipelineState::cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState8cullMode(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::CullMode value) {
  self->cullMode = value;
}

//  reads the data member PolygonMode
//      QSGMaterialShader::GraphicsPipelineState::polygonMode
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::PolygonMode ritual_get_17QSGMaterialShader21GraphicsPipelineState11polygonMode(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->polygonMode;
}

//  writes the data member PolygonMode
//      QSGMaterialShader::GraphicsPipelineState::polygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState11polygonMode(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::PolygonMode value) {
  self->polygonMode = value;
}

//  reads the data member bool
//      QSGMaterialShader::GraphicsPipelineState::separateBlendFactors
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSGMaterialShader21GraphicsPipelineState20separateBlendFactors(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->separateBlendFactors;
}

//  writes the data member bool
//      QSGMaterialShader::GraphicsPipelineState::separateBlendFactors
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState20separateBlendFactors(
    QSGMaterialShader::GraphicsPipelineState *self,
    bool value) {
  self->separateBlendFactors = value;
}

//  reads the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::srcAlpha
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::BlendFactor ritual_get_17QSGMaterialShader21GraphicsPipelineState8srcAlpha(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->srcAlpha;
}

//  writes the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::srcAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState8srcAlpha(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::BlendFactor value) {
  self->srcAlpha = value;
}

//  reads the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::dstAlpha
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::BlendFactor ritual_get_17QSGMaterialShader21GraphicsPipelineState8dstAlpha(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->dstAlpha;
}

//  writes the data member BlendFactor
//      QSGMaterialShader::GraphicsPipelineState::dstAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState8dstAlpha(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::BlendFactor value) {
  self->dstAlpha = value;
}

//  reads the data member BlendOp
//      QSGMaterialShader::GraphicsPipelineState::opColor
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::BlendOp ritual_get_17QSGMaterialShader21GraphicsPipelineState7opColor(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->opColor;
}

//  writes the data member BlendOp
//      QSGMaterialShader::GraphicsPipelineState::opColor
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState7opColor(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::BlendOp value) {
  self->opColor = value;
}

//  reads the data member BlendOp
//      QSGMaterialShader::GraphicsPipelineState::opAlpha
extern "C" Q_DECL_EXPORT
QSGMaterialShader::GraphicsPipelineState::BlendOp ritual_get_17QSGMaterialShader21GraphicsPipelineState7opAlpha(
    QSGMaterialShader::GraphicsPipelineState *self) {
  return self->opAlpha;
}

//  writes the data member BlendOp
//      QSGMaterialShader::GraphicsPipelineState::opAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGMaterialShader21GraphicsPipelineState7opAlpha(
    QSGMaterialShader::GraphicsPipelineState *self,
    QSGMaterialShader::GraphicsPipelineState::BlendOp value) {
  self->opAlpha = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGMaterialShader::GraphicsPipelineState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGMaterialShader_GraphicsPipelineState() {
  return new QMetaType(QMetaType::fromType<QSGMaterialShader::GraphicsPipelineState>());
}
