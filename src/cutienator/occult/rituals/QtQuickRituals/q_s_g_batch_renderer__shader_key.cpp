//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::ShaderKey::~ShaderKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer9ShaderKeyD1Ev(
    QSGBatchRenderer::ShaderKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::ShaderKey::ShaderKey()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ShaderKey *ritual_ZN16QSGBatchRenderer9ShaderKeyC1Ev() {
  return new QSGBatchRenderer::ShaderKey();
}

//  QSGBatchRenderer::ShaderKey::ShaderKey(const QSGBatchRenderer::ShaderKey
//      &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ShaderKey *ritual_ZN16QSGBatchRenderer9ShaderKeyC1ERKS0_(
    const QSGBatchRenderer::ShaderKey *other) {
  return new QSGBatchRenderer::ShaderKey(*other);
}

//  reads the data member QSGMaterialType * QSGBatchRenderer::ShaderKey::type
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_get_16QSGBatchRenderer9ShaderKey4type(
    QSGBatchRenderer::ShaderKey *self) {
  return self->type;
}

//  writes the data member QSGMaterialType *
//      QSGBatchRenderer::ShaderKey::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ShaderKey4type(
    QSGBatchRenderer::ShaderKey *self,
    QSGMaterialType *value) {
  self->type = value;
}

//  reads the data member QSGRendererInterface::RenderMode
//      QSGBatchRenderer::ShaderKey::renderMode
extern "C" Q_DECL_EXPORT
QSGRendererInterface::RenderMode ritual_get_16QSGBatchRenderer9ShaderKey10renderMode(
    QSGBatchRenderer::ShaderKey *self) {
  return self->renderMode;
}

//  writes the data member QSGRendererInterface::RenderMode
//      QSGBatchRenderer::ShaderKey::renderMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ShaderKey10renderMode(
    QSGBatchRenderer::ShaderKey *self,
    QSGRendererInterface::RenderMode value) {
  self->renderMode = value;
}

//  reads the data member int QSGBatchRenderer::ShaderKey::multiViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer9ShaderKey14multiViewCount(
    QSGBatchRenderer::ShaderKey *self) {
  return self->multiViewCount;
}

//  writes the data member int QSGBatchRenderer::ShaderKey::multiViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ShaderKey14multiViewCount(
    QSGBatchRenderer::ShaderKey *self,
    int value) {
  self->multiViewCount = value;
}
