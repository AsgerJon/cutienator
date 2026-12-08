//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qsgnode.h>
#include <QtQuick/private/qsgnode_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick/private/qsgnodeupdater_p.h>
#include <QtQuick/qsgmaterial.h>
#include <algorithm>
#include "limits.h"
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

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 50, as local:qsgbatchrenderer.cpp:size_of_type
namespace QSGBatchRenderer {
static inline int size_of_type(int type)
{
    static int sizes[] = {
        sizeof(char),
        sizeof(unsigned char),
        sizeof(short),
        sizeof(unsigned short),
        sizeof(int),
        sizeof(unsigned int),
        sizeof(float),
        2,
        3,
        4,
        sizeof(double)
    };
    Q_ASSERT(type >= QSGGeometry::ByteType && type <= QSGGeometry::DoubleType);
    return sizes[type - QSGGeometry::ByteType];
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 77, as local:qsgbatchrenderer.cpp:isScale
namespace QSGBatchRenderer {
static bool isScale(const QMatrix4x4 &m) { return m.flags() <= QMatrix4x4::Scale; }
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 630, as local:qsgbatchrenderer.cpp:qsg_positionAttribute
namespace QSGBatchRenderer {
inline int qsg_positionAttribute(QSGGeometry *g)
{
    int vaOffset = 0;
    for (int a=0; a<g->attributeCount(); ++a) {
        const QSGGeometry::Attribute &attr = g->attributes()[a];
        if (attr.isVertexCoordinate && attr.tupleSize == 2 && attr.type == QSGGeometry::FloatType) {
            return vaOffset;
        }
        vaOffset += attr.tupleSize * size_of_type(attr.type);
    }
    return -1;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgnode.cpp, line 360, as _ZN14QSGNodePrivate15mutabilityGroupEPK7QSGNode
inline quint8 QSGNodePrivate::mutabilityGroup(const QSGNode *node)
{
    return !node->d_ptr.isNull()
               ? node->d_ptr->m_mutabilityGroup
               : 0;
}

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 644, as _ZN16QSGBatchRenderer4Rect3mapERK10QMatrix4x4
namespace QSGBatchRenderer {
inline void Rect::map(const QMatrix4x4 &matrix)
{
    const float *m = matrix.constData();
    if (isScale(matrix)) {
        tl.x = tl.x * m[0] + m[12];
        tl.y = tl.y * m[5] + m[13];
        br.x = br.x * m[0] + m[12];
        br.y = br.y * m[5] + m[13];
        if (tl.x > br.x)
            qSwap(tl.x, br.x);
        if (tl.y > br.y)
            qSwap(tl.y, br.y);
    } else {
        Pt mtl = tl;
        Pt mtr = { br.x, tl.y };
        Pt mbl = { tl.x, br.y };
        Pt mbr = br;

        mtl.map(matrix);
        mtr.map(matrix);
        mbl.map(matrix);
        mbr.map(matrix);

        set(FLT_MAX, FLT_MAX, -FLT_MAX, -FLT_MAX);
        (*this) |= mtl;
        (*this) |= mtr;
        (*this) |= mbl;
        (*this) |= mbr;
    }
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 675, as _ZN16QSGBatchRenderer7Element13computeBoundsEv
namespace QSGBatchRenderer {
inline void Element::computeBounds()
{
    Q_ASSERT(!boundsComputed);
    boundsComputed = true;

    QSGGeometry *g = node->geometry();
    int offset = qsg_positionAttribute(g);
    if (offset == -1) {
        // No position attribute means overlaps with everything..
        bounds.set(-FLT_MAX, -FLT_MAX, FLT_MAX, FLT_MAX);
        return;
    }

    bounds.set(FLT_MAX, FLT_MAX, -FLT_MAX, -FLT_MAX);
    char *vd = (char *) g->vertexData() + offset;
    for (int i=0; i<g->vertexCount(); ++i) {
        bounds |= *(Pt *) vd;
        vd += g->sizeOfVertex();
    }
    bounds.map(*node->matrix());

    if (!qt_is_finite(bounds.tl.x) || bounds.tl.x == FLT_MAX)
        bounds.tl.x = -FLT_MAX;
    if (!qt_is_finite(bounds.tl.y) || bounds.tl.y == FLT_MAX)
        bounds.tl.y = -FLT_MAX;
    if (!qt_is_finite(bounds.br.x) || bounds.br.x == -FLT_MAX)
        bounds.br.x = FLT_MAX;
    if (!qt_is_finite(bounds.br.y) || bounds.br.y == -FLT_MAX)
        bounds.br.y = FLT_MAX;

    Q_ASSERT(bounds.tl.x <= bounds.br.x);
    Q_ASSERT(bounds.tl.y <= bounds.br.y);

    boundsOutsideFloatRange = bounds.isOutsideFloatRange();
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  QSGBatchRenderer::Element::Element()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Element *ritual_ZN16QSGBatchRenderer7ElementC1Ev() {
  return new QSGBatchRenderer::Element();
}

//  void QSGBatchRenderer::Element::setNode(QSGGeometryNode *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Element7setNodeEP15QSGGeometryNode(
    QSGBatchRenderer::Element *self,
    QSGGeometryNode *n) {
  self->setNode(n);
}

//  void QSGBatchRenderer::Element::ensureBoundsValid()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Element17ensureBoundsValidEv(
    QSGBatchRenderer::Element *self) {
  self->ensureBoundsValid();
}

//  void QSGBatchRenderer::Element::computeBounds()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Element13computeBoundsEv(
    QSGBatchRenderer::Element *self) {
  self->computeBounds();
}

//  QSGBatchRenderer::Element::~Element()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7ElementD1Ev(
    QSGBatchRenderer::Element *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::Element::Element(const QSGBatchRenderer::Element
//      &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Element *ritual_ZN16QSGBatchRenderer7ElementC1ERKS0_(
    const QSGBatchRenderer::Element *other) {
  return new QSGBatchRenderer::Element(*other);
}

//  reads the data member QSGGeometryNode * QSGBatchRenderer::Element::node
extern "C" Q_DECL_EXPORT
QSGGeometryNode *ritual_get_16QSGBatchRenderer7Element4node(
    QSGBatchRenderer::Element *self) {
  return self->node;
}

//  writes the data member QSGGeometryNode * QSGBatchRenderer::Element::node
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element4node(
    QSGBatchRenderer::Element *self,
    QSGGeometryNode *value) {
  self->node = value;
}

//  reads the data member Batch * QSGBatchRenderer::Element::batch
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Batch *ritual_get_16QSGBatchRenderer7Element5batch(
    QSGBatchRenderer::Element *self) {
  return self->batch;
}

//  writes the data member Batch * QSGBatchRenderer::Element::batch
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element5batch(
    QSGBatchRenderer::Element *self,
    QSGBatchRenderer::Batch *value) {
  self->batch = value;
}

//  reads the data member Element * QSGBatchRenderer::Element::nextInBatch
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Element *ritual_get_16QSGBatchRenderer7Element11nextInBatch(
    QSGBatchRenderer::Element *self) {
  return self->nextInBatch;
}

//  writes the data member Element * QSGBatchRenderer::Element::nextInBatch
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element11nextInBatch(
    QSGBatchRenderer::Element *self,
    QSGBatchRenderer::Element *value) {
  self->nextInBatch = value;
}

//  reads the data member Node * QSGBatchRenderer::Element::root
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer7Element4root(
    QSGBatchRenderer::Element *self) {
  return self->root;
}

//  writes the data member Node * QSGBatchRenderer::Element::root
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element4root(
    QSGBatchRenderer::Element *self,
    QSGBatchRenderer::Node *value) {
  self->root = value;
}

//  reads the data member Rect QSGBatchRenderer::Element::bounds
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Rect *ritual_get_16QSGBatchRenderer7Element6bounds(
    QSGBatchRenderer::Element *self) {
  return &self->bounds;
}

//  writes the data member Rect QSGBatchRenderer::Element::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element6bounds(
    QSGBatchRenderer::Element *self,
    const QSGBatchRenderer::Rect *value) {
  self->bounds = *value;
}

//  reads the data member int QSGBatchRenderer::Element::order
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7Element5order(
    QSGBatchRenderer::Element *self) {
  return self->order;
}

//  writes the data member int QSGBatchRenderer::Element::order
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element5order(
    QSGBatchRenderer::Element *self,
    int value) {
  self->order = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::Element::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QSGBatchRenderer7Element3srb(
    QSGBatchRenderer::Element *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::Element::srb
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element3srb(
    QSGBatchRenderer::Element *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Element::ps
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QSGBatchRenderer7Element2ps(
    QSGBatchRenderer::Element *self) {
  return self->ps;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Element::ps
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element2ps(
    QSGBatchRenderer::Element *self,
    QRhiGraphicsPipeline *value) {
  self->ps = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Element::depthPostPassPs
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QSGBatchRenderer7Element15depthPostPassPs(
    QSGBatchRenderer::Element *self) {
  return self->depthPostPassPs;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Element::depthPostPassPs
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element15depthPostPassPs(
    QSGBatchRenderer::Element *self,
    QRhiGraphicsPipeline *value) {
  self->depthPostPassPs = value;
}

//  reads the data member uint QSGBatchRenderer::Element::boundsComputed
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element14boundsComputed(
    QSGBatchRenderer::Element *self) {
  return self->boundsComputed;
}

//  writes the data member uint QSGBatchRenderer::Element::boundsComputed
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element14boundsComputed(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->boundsComputed = value;
}

//  reads the data member uint
//      QSGBatchRenderer::Element::boundsOutsideFloatRange
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element23boundsOutsideFloatRange(
    QSGBatchRenderer::Element *self) {
  return self->boundsOutsideFloatRange;
}

//  writes the data member uint
//      QSGBatchRenderer::Element::boundsOutsideFloatRange
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element23boundsOutsideFloatRange(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->boundsOutsideFloatRange = value;
}

//  reads the data member uint QSGBatchRenderer::Element::translateOnlyToRoot
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element19translateOnlyToRoot(
    QSGBatchRenderer::Element *self) {
  return self->translateOnlyToRoot;
}

//  writes the data member uint
//      QSGBatchRenderer::Element::translateOnlyToRoot
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element19translateOnlyToRoot(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->translateOnlyToRoot = value;
}

//  reads the data member uint QSGBatchRenderer::Element::removed
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element7removed(
    QSGBatchRenderer::Element *self) {
  return self->removed;
}

//  writes the data member uint QSGBatchRenderer::Element::removed
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element7removed(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->removed = value;
}

//  reads the data member uint QSGBatchRenderer::Element::orphaned
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element8orphaned(
    QSGBatchRenderer::Element *self) {
  return self->orphaned;
}

//  writes the data member uint QSGBatchRenderer::Element::orphaned
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element8orphaned(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->orphaned = value;
}

//  reads the data member uint QSGBatchRenderer::Element::isRenderNode
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element12isRenderNode(
    QSGBatchRenderer::Element *self) {
  return self->isRenderNode;
}

//  writes the data member uint QSGBatchRenderer::Element::isRenderNode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element12isRenderNode(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->isRenderNode = value;
}

//  reads the data member uint QSGBatchRenderer::Element::isMaterialBlended
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element17isMaterialBlended(
    QSGBatchRenderer::Element *self) {
  return self->isMaterialBlended;
}

//  writes the data member uint QSGBatchRenderer::Element::isMaterialBlended
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element17isMaterialBlended(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->isMaterialBlended = value;
}

//  reads the data member uint QSGBatchRenderer::Element::mutabilityGroup
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer7Element15mutabilityGroup(
    QSGBatchRenderer::Element *self) {
  return self->mutabilityGroup;
}

//  writes the data member uint QSGBatchRenderer::Element::mutabilityGroup
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Element15mutabilityGroup(
    QSGBatchRenderer::Element *self,
    uint value) {
  self->mutabilityGroup = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Element, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Element() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Element>());
}
