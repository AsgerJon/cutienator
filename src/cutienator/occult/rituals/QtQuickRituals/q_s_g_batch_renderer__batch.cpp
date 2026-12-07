//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#include <QtCore/qmath.h>
#include <QtCore/QElapsedTimer>
#include <QtCore/QtNumeric>
#include <QtGui/QGuiApplication>
#include <QtCore/private/qnumeric_p.h>
#include <QtQuick/private/qsgmaterialshader_p.h>
#include <QtQuick/private/qsgrhivisualizer_p.h>
#include <QtQuick/private/qsgnode_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 78, as local:qsgbatchrenderer.cpp:is2DSafe
namespace QSGBatchRenderer {
static bool is2DSafe(const QMatrix4x4 &m) { return m.flags() < QMatrix4x4::Rotation; }
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 735, as _ZN16QSGBatchRenderer5Batch18geometryWasChangedEP15QSGGeometryNode
namespace QSGBatchRenderer {
inline bool Batch::geometryWasChanged(QSGGeometryNode *gn)
{
    Element *e = first;
    Q_ASSERT_X(e, "Batch::geometryWasChanged", "Batch is expected to 'valid' at this time");
    // 'gn' is the first node in the batch, compare against the next one.
    while (e && (e->node == gn || e->removed))
        e = e->nextInBatch;
    if (!e || e->node->geometry()->attributes() == gn->geometry()->attributes()) {
        needsUpload = true;
        return true;
    } else {
        return false;
    }
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 711, as _ZNK16QSGBatchRenderer5Batch20isMaterialCompatibleEPNS_7ElementE
namespace QSGBatchRenderer {
inline BatchCompatibility Batch::isMaterialCompatible(Element *e) const
{
    Element *n = first;
    // Skip to the first node other than e which has not been removed
    while (n && (n == e || n->removed))
        n = n->nextInBatch;

    // Only 'e' in this batch, so a material change doesn't change anything as long as
    // its blending is still in sync with this batch...
    if (!n)
        return BatchIsCompatible;

    QSGMaterial *m = e->node->activeMaterial();
    QSGMaterial *nm = n->node->activeMaterial();
    return (nm->type() == m->type() && nm->viewCount() == m->viewCount() && nm->compare(m) == 0)
            ? BatchIsCompatible
            : BatchBreaksOnCompare;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 779, as _ZN16QSGBatchRenderer5Batch10invalidateEv
namespace QSGBatchRenderer {
inline void Batch::invalidate()
{
    cleanupRemovedElements();
    Element *e = first;
    first = nullptr;
    root = nullptr;
    while (e) {
        e->batch = nullptr;
        Element *n = e->nextInBatch;
        e->nextInBatch = nullptr;
        e = n;
    }
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 750, as _ZN16QSGBatchRenderer5Batch22cleanupRemovedElementsEv
namespace QSGBatchRenderer {
inline void Batch::cleanupRemovedElements()
{
    if (!needsPurge)
        return;

    // remove from front of batch..
    while (first && first->removed) {
        first = first->nextInBatch;
    }

    // Then continue and remove other nodes further out in the batch..
    if (first) {
        Element *e = first;
        while (e->nextInBatch) {
            if (e->nextInBatch->removed)
                e->nextInBatch = e->nextInBatch->nextInBatch;
            else
                e = e->nextInBatch;

        }
    }

    needsPurge = false;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 793, as _ZNK16QSGBatchRenderer5Batch21isTranslateOnlyToRootEv
namespace QSGBatchRenderer {
inline bool Batch::isTranslateOnlyToRoot() const {
    bool only = true;
    Element *e = first;
    while (e && only) {
        only &= e->translateOnlyToRoot;
        e = e->nextInBatch;
    }
    return only;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 820, as _ZNK16QSGBatchRenderer5Batch13isSafeToBatchEv
namespace QSGBatchRenderer {
inline bool Batch::isSafeToBatch() const {
    Element *e = first;
    while (e) {
        if (e->boundsOutsideFloatRange)
            return false;
        if (!is2DSafe(*e->node->matrix()))
            return false;
        e = e->nextInBatch;
    }
    return true;
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  QSGBatchRenderer::Batch::Batch()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Batch *ritual_ZN16QSGBatchRenderer5BatchC1Ev() {
  return new QSGBatchRenderer::Batch();
}

//  bool QSGBatchRenderer::Batch::geometryWasChanged(QSGGeometryNode *gn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QSGBatchRenderer5Batch18geometryWasChangedEP15QSGGeometryNode(
    QSGBatchRenderer::Batch *self,
    QSGGeometryNode *gn) {
  return self->geometryWasChanged(gn);
}

//  BatchCompatibility QSGBatchRenderer::Batch::isMaterialCompatible(Element
//      *e) const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::BatchCompatibility ritual_ZNK16QSGBatchRenderer5Batch20isMaterialCompatibleEPNS_7ElementE(
    const QSGBatchRenderer::Batch *self,
    QSGBatchRenderer::Element *e) {
  return self->isMaterialCompatible(e);
}

//  void QSGBatchRenderer::Batch::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer5Batch10invalidateEv(
    QSGBatchRenderer::Batch *self) {
  self->invalidate();
}

//  void QSGBatchRenderer::Batch::cleanupRemovedElements()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer5Batch22cleanupRemovedElementsEv(
    QSGBatchRenderer::Batch *self) {
  self->cleanupRemovedElements();
}

//  bool QSGBatchRenderer::Batch::isTranslateOnlyToRoot() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSGBatchRenderer5Batch21isTranslateOnlyToRootEv(
    const QSGBatchRenderer::Batch *self) {
  return self->isTranslateOnlyToRoot();
}

//  bool QSGBatchRenderer::Batch::isSafeToBatch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSGBatchRenderer5Batch13isSafeToBatchEv(
    const QSGBatchRenderer::Batch *self) {
  return self->isSafeToBatch();
}

//  void QSGBatchRenderer::Batch::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer5Batch4initEv(
    QSGBatchRenderer::Batch *self) {
  self->init();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  reads the data member Element * QSGBatchRenderer::Batch::first
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Element *ritual_get_16QSGBatchRenderer5Batch5first(
    QSGBatchRenderer::Batch *self) {
  return self->first;
}

//  writes the data member Element * QSGBatchRenderer::Batch::first
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch5first(
    QSGBatchRenderer::Batch *self,
    QSGBatchRenderer::Element *value) {
  self->first = value;
}

//  reads the data member Node * QSGBatchRenderer::Batch::root
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer5Batch4root(
    QSGBatchRenderer::Batch *self) {
  return self->root;
}

//  writes the data member Node * QSGBatchRenderer::Batch::root
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch4root(
    QSGBatchRenderer::Batch *self,
    QSGBatchRenderer::Node *value) {
  self->root = value;
}

//  reads the data member int QSGBatchRenderer::Batch::positionAttribute
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer5Batch17positionAttribute(
    QSGBatchRenderer::Batch *self) {
  return self->positionAttribute;
}

//  writes the data member int QSGBatchRenderer::Batch::positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch17positionAttribute(
    QSGBatchRenderer::Batch *self,
    int value) {
  self->positionAttribute = value;
}

//  reads the data member int QSGBatchRenderer::Batch::vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer5Batch11vertexCount(
    QSGBatchRenderer::Batch *self) {
  return self->vertexCount;
}

//  writes the data member int QSGBatchRenderer::Batch::vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch11vertexCount(
    QSGBatchRenderer::Batch *self,
    int value) {
  self->vertexCount = value;
}

//  reads the data member int QSGBatchRenderer::Batch::indexCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer5Batch10indexCount(
    QSGBatchRenderer::Batch *self) {
  return self->indexCount;
}

//  writes the data member int QSGBatchRenderer::Batch::indexCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch10indexCount(
    QSGBatchRenderer::Batch *self,
    int value) {
  self->indexCount = value;
}

//  reads the data member int QSGBatchRenderer::Batch::lastOrderInBatch
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer5Batch16lastOrderInBatch(
    QSGBatchRenderer::Batch *self) {
  return self->lastOrderInBatch;
}

//  writes the data member int QSGBatchRenderer::Batch::lastOrderInBatch
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch16lastOrderInBatch(
    QSGBatchRenderer::Batch *self,
    int value) {
  self->lastOrderInBatch = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::isOpaque
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch8isOpaque(
    QSGBatchRenderer::Batch *self) {
  return self->isOpaque;
}

//  writes the data member uint QSGBatchRenderer::Batch::isOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch8isOpaque(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->isOpaque = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::needsUpload
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch11needsUpload(
    QSGBatchRenderer::Batch *self) {
  return self->needsUpload;
}

//  writes the data member uint QSGBatchRenderer::Batch::needsUpload
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch11needsUpload(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->needsUpload = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::merged
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch6merged(
    QSGBatchRenderer::Batch *self) {
  return self->merged;
}

//  writes the data member uint QSGBatchRenderer::Batch::merged
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch6merged(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->merged = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::isRenderNode
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch12isRenderNode(
    QSGBatchRenderer::Batch *self) {
  return self->isRenderNode;
}

//  writes the data member uint QSGBatchRenderer::Batch::isRenderNode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch12isRenderNode(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->isRenderNode = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::ubufDataValid
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch13ubufDataValid(
    QSGBatchRenderer::Batch *self) {
  return self->ubufDataValid;
}

//  writes the data member uint QSGBatchRenderer::Batch::ubufDataValid
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch13ubufDataValid(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->ubufDataValid = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::needsPurge
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch10needsPurge(
    QSGBatchRenderer::Batch *self) {
  return self->needsPurge;
}

//  writes the data member uint QSGBatchRenderer::Batch::needsPurge
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch10needsPurge(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->needsPurge = value;
}

//  reads the data member uint QSGBatchRenderer::Batch::uploadedThisFrame
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer5Batch17uploadedThisFrame(
    QSGBatchRenderer::Batch *self) {
  return self->uploadedThisFrame;
}

//  writes the data member uint QSGBatchRenderer::Batch::uploadedThisFrame
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch17uploadedThisFrame(
    QSGBatchRenderer::Batch *self,
    uint value) {
  self->uploadedThisFrame = value;
}

//  reads the data member Buffer QSGBatchRenderer::Batch::vbo
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Buffer *ritual_get_16QSGBatchRenderer5Batch3vbo(
    QSGBatchRenderer::Batch *self) {
  return &self->vbo;
}

//  writes the data member Buffer QSGBatchRenderer::Batch::vbo
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch3vbo(
    QSGBatchRenderer::Batch *self,
    const QSGBatchRenderer::Buffer *value) {
  self->vbo = *value;
}

//  reads the data member Buffer QSGBatchRenderer::Batch::ibo
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Buffer *ritual_get_16QSGBatchRenderer5Batch3ibo(
    QSGBatchRenderer::Batch *self) {
  return &self->ibo;
}

//  writes the data member Buffer QSGBatchRenderer::Batch::ibo
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch3ibo(
    QSGBatchRenderer::Batch *self,
    const QSGBatchRenderer::Buffer *value) {
  self->ibo = *value;
}

//  reads the data member QRhiBuffer * QSGBatchRenderer::Batch::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer5Batch4ubuf(
    QSGBatchRenderer::Batch *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer * QSGBatchRenderer::Batch::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch4ubuf(
    QSGBatchRenderer::Batch *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  reads the data member ClipState QSGBatchRenderer::Batch::clipState
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ClipState *ritual_get_16QSGBatchRenderer5Batch9clipState(
    QSGBatchRenderer::Batch *self) {
  return &self->clipState;
}

//  writes the data member ClipState QSGBatchRenderer::Batch::clipState
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch9clipState(
    QSGBatchRenderer::Batch *self,
    const QSGBatchRenderer::ClipState *value) {
  self->clipState = *value;
}

//  reads the data member QColor QSGBatchRenderer::Batch::blendConstant
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QSGBatchRenderer5Batch13blendConstant(
    QSGBatchRenderer::Batch *self) {
  return &self->blendConstant;
}

//  writes the data member QColor QSGBatchRenderer::Batch::blendConstant
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer5Batch13blendConstant(
    QSGBatchRenderer::Batch *self,
    const QColor *value) {
  self->blendConstant = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Batch, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Batch() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Batch>());
}
