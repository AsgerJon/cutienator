//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/segmentsvisitor_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: Qt's 'Vector3D' is the SSE class
//  Qt3DCore::Vector3D_SSE where __SSE2__ is defined and QVector3D
//  elsewhere; the 'visit' ritual and its key for 'take' are written
//  for both, under that #if (the compiler refused a QVector3D for the
//  SSE class). Kept as it is when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/segmentsvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <cstring>

//  A Qt3DRender::Render::SegmentsVisitor that Python can take functions over in. Every Qt3DRender::Render::SegmentsVisitor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_SegmentsVisitorCall0)(const void *, uint, const Vector3D *, uint, const Vector3D *, int *);
class CuteQt3DRender_Render_SegmentsVisitor : public Qt3DRender::Render::SegmentsVisitor {
public:
  using Qt3DRender::Render::SegmentsVisitor::SegmentsVisitor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if defined(__SSE2__)
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render15SegmentsVisitor5visitEjRKN8Qt3DCore12Vector3D_SSEEjS5_")) {
      taken[0] = call;
      return true;
    }
#else
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render15SegmentsVisitor5visitEjRK9QVector3DjS4_")) {
      taken[0] = call;
      return true;
    }
#endif  // defined(__SSE2__)
    return false;
  }

  //  void Qt3DRender::Render::SegmentsVisitor::visit(uint andx, const
  //      Vector3D &a, uint bndx, const Vector3D &b)
  void visit(
      uint andx,
      const Vector3D &a,
      uint bndx,
      const Vector3D &b) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_SegmentsVisitorCall0 call = reinterpret_cast<CuteQt3DRender_Render_SegmentsVisitorCall0>(taken[0]);
      call(this, andx, &a, bndx, &b, &handled);
      if (handled) return;
    }
  }
};

//  Qt3DRender::Render::SegmentsVisitor::~SegmentsVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SegmentsVisitorD1Ev(
    Qt3DRender::Render::SegmentsVisitor *self) {
  delete self;
}

#if defined(__SSE2__)
//  void Qt3DRender::Render::SegmentsVisitor::visit(uint andx, const Vector3D
//      &a, uint bndx, const Vector3D &b)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SegmentsVisitor5visitEjRKN8Qt3DCore12Vector3D_SSEEjS5_(
    Qt3DRender::Render::SegmentsVisitor *self,
    uint andx,
    const Qt3DCore::Vector3D_SSE *a,
    uint bndx,
    const Qt3DCore::Vector3D_SSE *b) {
  self->visit(andx, *a, bndx, *b);
}
#else
//  void Qt3DRender::Render::SegmentsVisitor::visit(uint andx, const Vector3D
//      &a, uint bndx, const Vector3D &b)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SegmentsVisitor5visitEjRK9QVector3DjS4_(
    Qt3DRender::Render::SegmentsVisitor *self,
    uint andx,
    const QVector3D *a,
    uint bndx,
    const QVector3D *b) {
  self->visit(andx, *a, bndx, *b);
}
#endif  // defined(__SSE2__)

//  a Python function taken by a CuteQt3DRender_Render_SegmentsVisitor, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_SegmentsVisitor(
    Qt3DRender::Render::SegmentsVisitor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_SegmentsVisitor *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member NodeManagers *
//      Qt3DRender::Render::SegmentsVisitor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render15SegmentsVisitor9m_manager(
    Qt3DRender::Render::SegmentsVisitor *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::SegmentsVisitor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15SegmentsVisitor9m_manager(
    Qt3DRender::Render::SegmentsVisitor *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::SegmentsVisitor::m_nodeId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render15SegmentsVisitor8m_nodeId(
    Qt3DRender::Render::SegmentsVisitor *self) {
  return &self->m_nodeId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::SegmentsVisitor::m_nodeId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15SegmentsVisitor8m_nodeId(
    Qt3DRender::Render::SegmentsVisitor *self,
    const Qt3DCore::QNodeId *value) {
  self->m_nodeId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/segmentsvisitor_p.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DRender/qgeometryrenderer.h>
#include <Qt3DRender/private/managers_p.h>
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/buffermanager_p.h>
#include <Qt3DRender/private/geometryrenderer_p.h>
#include <Qt3DRender/private/geometryrenderermanager_p.h>
#include <Qt3DRender/private/geometry_p.h>
#include <Qt3DRender/private/attribute_p.h>
#include <Qt3DRender/private/buffer_p.h>
#include <Qt3DRender/private/trianglesvisitor_p.h>
#include <Qt3DRender/private/visitorutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 26, as local:segmentsvisitor.cpp:isSegmentBased
namespace Qt3DRender::Render {
namespace {
inline bool isSegmentBased(Qt3DRender::QGeometryRenderer::PrimitiveType type) noexcept
{
    switch (type) {
    case Qt3DRender::QGeometryRenderer::Lines:
    case Qt3DRender::QGeometryRenderer::LineStrip:
    case Qt3DRender::QGeometryRenderer::LineLoop:
    case Qt3DRender::QGeometryRenderer::LinesAdjacency:
    case Qt3DRender::QGeometryRenderer::LineStripAdjacency:
        return true;
    default:
        return false;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 41, as local:segmentsvisitor.cpp:traverseSegmentsIndexed
namespace Qt3DRender::Render {
namespace {
inline template<typename Index, typename Vertex>
void traverseSegmentsIndexed(Index *indices,
                             Vertex *vertices,
                             const BufferInfo &indexInfo,
                             const BufferInfo &vertexInfo,
                             SegmentsVisitor *visitor)
{
    uint i = 0;
    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx[2];
    Vector3D abc[2];
    while (i < indexInfo.count) {
        for (uint u = 0; u < 2; ++u) {
            ndx[u] = indices[i + u];
            const uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
        i += 2;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 68, as local:segmentsvisitor.cpp:traverseSegments
namespace Qt3DRender::Render {
namespace {
inline template<typename Vertex>
void traverseSegments(Vertex *vertices,
                      const BufferInfo &vertexInfo,
                      SegmentsVisitor *visitor)
{
    uint i = 0;

    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx[2];
    Vector3D abc[2];
    while (i < vertexInfo.count) {
        for (uint u = 0; u < 2; ++u) {
            ndx[u] = (i + u);
            const uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j)
                abc[u][j] = vertices[idx + j];
        }
        visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
        i += 2;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 93, as local:segmentsvisitor.cpp:traverseSegmentStripIndexed
namespace Qt3DRender::Render {
namespace {
inline template<typename Index, typename Vertex>
void traverseSegmentStripIndexed(Index *indices,
                                 Vertex *vertices,
                                 const BufferInfo &indexInfo,
                                 const BufferInfo &vertexInfo,
                                 SegmentsVisitor *visitor,
                                 bool loop)
{
    uint i = 0;
    uint stripStartIndex = 0;

    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx[2];
    Vector3D abc[2];
    while (i < indexInfo.count) {
        if (indexInfo.restartEnabled && indexInfo.restartIndexValue == static_cast<int>(indices[i])) {
            ++i;
            continue;
        }
        stripStartIndex = i;
        ndx[0] = indices[stripStartIndex];
        uint idx = ndx[0] * verticesStride;
        for (uint j = 0; j < maxVerticesDataSize; ++j)
            abc[0][j] = vertices[idx + j];
        ++i;
        while (i < indexInfo.count && (!indexInfo.restartEnabled || indexInfo.restartIndexValue != static_cast<int>(indices[i]))) {
            ndx[1] = indices[i];
            if (ndx[0] != ndx[1]) {
                idx = ndx[1] * verticesStride;
                for (uint j = 0; j < maxVerticesDataSize; ++j)
                    abc[1][j] = vertices[idx + j];
                visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
            }
            ++i;
            ndx[0] = ndx[1];
            abc[0] = abc[1];
        }
        if (loop) {
            ndx[1] = indices[stripStartIndex];
            if (ndx[0] != ndx[1]) {
                idx = ndx[1] * verticesStride;
                for (uint j = 0; j < maxVerticesDataSize; ++j)
                    abc[1][j] = vertices[idx + j];
                visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
            }
        }
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 145, as local:segmentsvisitor.cpp:traverseSegmentStrip
namespace Qt3DRender::Render {
namespace {
inline template<typename Vertex>
void traverseSegmentStrip(Vertex *vertices,
                          const BufferInfo &vertexInfo,
                          SegmentsVisitor *visitor,
                          bool loop)
{
    uint i = 0;

    if (vertexInfo.count < 1)
        return;

    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx[2];
    Vector3D abc[2];
    ndx[0] = i;
    uint idx = ndx[0] * verticesStride;
    for (uint j = 0; j < maxVerticesDataSize; ++j)
        abc[0][j] = vertices[idx + j];
    while (i < vertexInfo.count - 1) {
        ndx[1] = (i + 1);
        idx = ndx[1] * verticesStride;
        for (uint j = 0; j < maxVerticesDataSize; ++j)
            abc[1][j] = vertices[idx + j];
        visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
        ++i;
        ndx[0] = ndx[1];
        abc[0] = abc[1];
    }
    if (loop) {
        ndx[1] = 0;
        idx = ndx[1] * verticesStride;
        for (uint j = 0; j < maxVerticesDataSize; ++j)
            abc[1][j] = vertices[idx + j];
        visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 185, as local:segmentsvisitor.cpp:traverseSegmentAdjacencyIndexed
namespace Qt3DRender::Render {
namespace {
inline template<typename Index, typename Vertex>
void traverseSegmentAdjacencyIndexed(Index *indices,
                                     Vertex *vertices,
                                     const BufferInfo &indexInfo,
                                     const BufferInfo &vertexInfo,
                                     SegmentsVisitor *visitor)
{
    uint i = 1;
    uint n = indexInfo.count - 1;
    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx[2];
    Vector3D abc[2];
    while (i < n) {
        for (uint u = 0; u < 2; ++u) {
            ndx[u] = indices[i + u];
            const uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
        i += 2;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 213, as local:segmentsvisitor.cpp:traverseSegmentAdjacency
namespace Qt3DRender::Render {
namespace {
inline template<typename Vertex>
void traverseSegmentAdjacency(Vertex *vertices,
                              const BufferInfo &vertexInfo,
                              SegmentsVisitor *visitor)
{
    uint i = 1;
    uint n = vertexInfo.count - 1;

    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx[2];
    Vector3D abc[2];
    while (i < n) {
        for (uint u = 0; u < 2; ++u) {
            ndx[u] = (i + u);
            const uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j)
                abc[u][j] = vertices[idx + j];
        }
        visitor->visit(ndx[0], abc[0], ndx[1], abc[1]);
        i += 2;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 238, as local:segmentsvisitor.cpp:IndexedVertexExecutor
namespace Qt3DRender::Render {
namespace {
template<typename Index, typename Visitor>
struct IndexedVertexExecutor
{
    template<typename Vertex>
    void operator ()(const BufferInfo &vertexInfo, Vertex * vertices)
    {
        switch (m_primitiveType) {
        case Qt3DRender::QGeometryRenderer::Lines:
            traverseSegmentsIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::LineStrip:
            traverseSegmentStripIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor, false);
            return;
        case Qt3DRender::QGeometryRenderer::LineLoop:
            traverseSegmentStripIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor, true);
            return;
        case Qt3DRender::QGeometryRenderer::LinesAdjacency:
            traverseSegmentAdjacencyIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::LineStripAdjacency: // fall through
        default:
            Q_UNREACHABLE();
            return;
        }
    }

    BufferInfo m_indexBufferInfo;
    Index *m_indices;
    Qt3DRender::QGeometryRenderer::PrimitiveType m_primitiveType;
    Visitor* m_visitor;
};
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 270, as local:segmentsvisitor.cpp:IndexExecutor
namespace Qt3DRender::Render {
namespace {
template<typename Visitor>
struct IndexExecutor
{
    template<typename Index>
    void operator ()( const BufferInfo &indexInfo, Index *indices)
    {
        IndexedVertexExecutor<Index, Visitor> exec;
        exec.m_primitiveType = m_primitiveType;
        exec.m_indices = indices;
        exec.m_indexBufferInfo = indexInfo;
        exec.m_visitor = m_visitor;
        Qt3DRender::Render::Visitor::processBuffer(m_vertexBufferInfo, exec);
    }

    BufferInfo m_vertexBufferInfo;
    Qt3DRender::QGeometryRenderer::PrimitiveType m_primitiveType;
    Visitor* m_visitor;
};
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 289, as local:segmentsvisitor.cpp:VertexExecutor
namespace Qt3DRender::Render {
namespace {
template<typename Visitor>
struct VertexExecutor
{
    template<typename Vertex>
    void operator ()(const BufferInfo &vertexInfo, Vertex *vertices)
    {
        switch (m_primitiveType) {
        case Qt3DRender::QGeometryRenderer::Lines:
            traverseSegments(vertices, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::LineStrip:
            traverseSegmentStrip(vertices, vertexInfo, m_visitor, false);
            return;
        case Qt3DRender::QGeometryRenderer::LineLoop:
            traverseSegmentStrip(vertices, vertexInfo, m_visitor, true);
            return;
        case Qt3DRender::QGeometryRenderer::LinesAdjacency:
            traverseSegmentAdjacency(vertices, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::LineStripAdjacency:     // fall through
        default:
            Q_UNREACHABLE();
            return;
        }
    }

    Qt3DRender::QGeometryRenderer::PrimitiveType m_primitiveType;
    Visitor* m_visitor;
};
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 322, as _ZN10Qt3DRender6Render15SegmentsVisitorD2Ev
namespace Qt3DRender::Render {
inline SegmentsVisitor::~SegmentsVisitor()
{

}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 327, as _ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKN8Qt3DCore7QEntityE
namespace Qt3DRender::Render {
inline void SegmentsVisitor::apply(const Qt3DCore::QEntity *entity)
{
    GeometryRenderer *renderer = m_manager->geometryRendererManager()->lookupResource(entity->id());
    apply(renderer, entity->id());
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 333, as _ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKNS0_16GeometryRendererEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline void SegmentsVisitor::apply(const GeometryRenderer *renderer, const Qt3DCore::QNodeId id)
{
    m_nodeId = id;
    if (renderer && renderer->instanceCount() == 1 && isSegmentBased(renderer->primitiveType())) {
        Visitor::visitPrimitives<GeometryRenderer, VertexExecutor<SegmentsVisitor>,
                                 IndexExecutor<SegmentsVisitor>, SegmentsVisitor>(m_manager, renderer, this);
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/segmentsvisitor.cpp, line 342, as _ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKNS0_12PickingProxyEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline void SegmentsVisitor::apply(const PickingProxy *proxy, const Qt3DCore::QNodeId id)
{
    m_nodeId = id;
    if (proxy && proxy->instanceCount() == 1 && isSegmentBased(static_cast<Qt3DRender::QGeometryRenderer::PrimitiveType>(proxy->primitiveType()))) {
        Visitor::visitPrimitives<PickingProxy, VertexExecutor<SegmentsVisitor>,
                                 IndexExecutor<SegmentsVisitor>, SegmentsVisitor>(m_manager, proxy, this);
    }
}
}  // namespace Qt3DRender::Render

//  -----------------------------------------------------------------------

//  Qt3DRender::Render::SegmentsVisitor::SegmentsVisitor(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SegmentsVisitor *ritual_ZN10Qt3DRender6Render15SegmentsVisitorC1EPNS0_12NodeManagersE(
    Qt3DRender::Render::NodeManagers *manager) {
  return new CuteQt3DRender_Render_SegmentsVisitor(manager);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DRender::Render::SegmentsVisitor::apply(const Qt3DCore::QEntity
//      *entity)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKN8Qt3DCore7QEntityE(
    Qt3DRender::Render::SegmentsVisitor *self,
    const Qt3DCore::QEntity *entity) {
  self->apply(entity);
}

//  void Qt3DRender::Render::SegmentsVisitor::apply(const GeometryRenderer
//      *renderer, const Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKNS0_16GeometryRendererEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::SegmentsVisitor *self,
    const Qt3DRender::Render::GeometryRenderer *renderer,
    const Qt3DCore::QNodeId *id) {
  self->apply(renderer, *id);
}

//  void Qt3DRender::Render::SegmentsVisitor::apply(const PickingProxy
//      *proxy, const Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKNS0_12PickingProxyEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::SegmentsVisitor *self,
    const Qt3DRender::Render::PickingProxy *proxy,
    const Qt3DCore::QNodeId *id) {
  self->apply(proxy, *id);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::SegmentsVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SegmentsVisitor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SegmentsVisitor>());
}
