//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::RenderNodeElement::RenderNodeElement(QSGRenderNode *rn)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RenderNodeElement *ritual_ZN16QSGBatchRenderer17RenderNodeElementC1EP13QSGRenderNode(
    QSGRenderNode *rn) {
  return new QSGBatchRenderer::RenderNodeElement(rn);
}

//  QSGBatchRenderer::RenderNodeElement::~RenderNodeElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer17RenderNodeElementD1Ev(
    QSGBatchRenderer::RenderNodeElement *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::RenderNodeElement::RenderNodeElement(const
//      QSGBatchRenderer::RenderNodeElement &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RenderNodeElement *ritual_ZN16QSGBatchRenderer17RenderNodeElementC1ERKS0_(
    const QSGBatchRenderer::RenderNodeElement *other) {
  return new QSGBatchRenderer::RenderNodeElement(*other);
}

//  reads the data member QSGRenderNode *
//      QSGBatchRenderer::RenderNodeElement::renderNode
extern "C" Q_DECL_EXPORT
QSGRenderNode *ritual_get_16QSGBatchRenderer17RenderNodeElement10renderNode(
    QSGBatchRenderer::RenderNodeElement *self) {
  return self->renderNode;
}

//  writes the data member QSGRenderNode *
//      QSGBatchRenderer::RenderNodeElement::renderNode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer17RenderNodeElement10renderNode(
    QSGBatchRenderer::RenderNodeElement *self,
    QSGRenderNode *value) {
  self->renderNode = value;
}
