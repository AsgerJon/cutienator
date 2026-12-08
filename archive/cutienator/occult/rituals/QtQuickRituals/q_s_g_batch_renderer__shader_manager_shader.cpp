//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::ShaderManagerShader::~ShaderManagerShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer19ShaderManagerShaderD1Ev(
    QSGBatchRenderer::ShaderManagerShader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>

//  QSGBatchRenderer::ShaderManagerShader::ShaderManagerShader()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ShaderManagerShader *ritual_ZN16QSGBatchRenderer19ShaderManagerShaderC1Ev() {
  return new QSGBatchRenderer::ShaderManagerShader();
}

//  QSGBatchRenderer::ShaderManagerShader::ShaderManagerShader(const
//      QSGBatchRenderer::ShaderManagerShader &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ShaderManagerShader *ritual_ZN16QSGBatchRenderer19ShaderManagerShaderC1ERKS0_(
    const QSGBatchRenderer::ShaderManagerShader *other) {
  return new QSGBatchRenderer::ShaderManagerShader(*other);
}

//  reads the data member QSGMaterialShader *
//      QSGBatchRenderer::ShaderManagerShader::materialShader
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_get_16QSGBatchRenderer19ShaderManagerShader14materialShader(
    QSGBatchRenderer::ShaderManagerShader *self) {
  return self->materialShader;
}

//  writes the data member QSGMaterialShader *
//      QSGBatchRenderer::ShaderManagerShader::materialShader
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer19ShaderManagerShader14materialShader(
    QSGBatchRenderer::ShaderManagerShader *self,
    QSGMaterialShader *value) {
  self->materialShader = value;
}

//  reads the data member QRhiVertexInputLayout
//      QSGBatchRenderer::ShaderManagerShader::inputLayout
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_get_16QSGBatchRenderer19ShaderManagerShader11inputLayout(
    QSGBatchRenderer::ShaderManagerShader *self) {
  return &self->inputLayout;
}

//  writes the data member QRhiVertexInputLayout
//      QSGBatchRenderer::ShaderManagerShader::inputLayout
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer19ShaderManagerShader11inputLayout(
    QSGBatchRenderer::ShaderManagerShader *self,
    const QRhiVertexInputLayout *value) {
  self->inputLayout = *value;
}

//  reads the data member float
//      QSGBatchRenderer::ShaderManagerShader::lastOpacity
extern "C" Q_DECL_EXPORT
float ritual_get_16QSGBatchRenderer19ShaderManagerShader11lastOpacity(
    QSGBatchRenderer::ShaderManagerShader *self) {
  return self->lastOpacity;
}

//  writes the data member float
//      QSGBatchRenderer::ShaderManagerShader::lastOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer19ShaderManagerShader11lastOpacity(
    QSGBatchRenderer::ShaderManagerShader *self,
    float value) {
  self->lastOpacity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::ShaderManagerShader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_ShaderManagerShader() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::ShaderManagerShader>());
}
