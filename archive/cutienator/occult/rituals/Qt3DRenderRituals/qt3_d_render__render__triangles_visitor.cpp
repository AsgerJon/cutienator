//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/trianglesvisitor_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: Qt's 'Vector3D' is the SSE class
//  Qt3DCore::Vector3D_SSE where __SSE2__ is defined and QVector3D
//  elsewhere; the 'visit' ritual and its key for 'take' are written
//  for both, under that #if (the compiler refused a QVector3D for the
//  SSE class). Kept as it is when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/trianglesvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <cstring>

//  A Qt3DRender::Render::TrianglesVisitor that Python can take functions over in. Every Qt3DRender::Render::TrianglesVisitor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_TrianglesVisitorCall0)(const void *, uint, const Vector3D *, uint, const Vector3D *, uint, const Vector3D *, int *);
class CuteQt3DRender_Render_TrianglesVisitor : public Qt3DRender::Render::TrianglesVisitor {
public:
  using Qt3DRender::Render::TrianglesVisitor::TrianglesVisitor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if defined(__SSE2__)
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render16TrianglesVisitor5visitEjRKN8Qt3DCore12Vector3D_SSEEjS5_jS5_")) {
      taken[0] = call;
      return true;
    }
#else
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render16TrianglesVisitor5visitEjRK9QVector3DjS4_jS4_")) {
      taken[0] = call;
      return true;
    }
#endif  // defined(__SSE2__)
    return false;
  }

  //  void Qt3DRender::Render::TrianglesVisitor::visit(uint andx, const
  //      Vector3D &a, uint bndx, const Vector3D &b, uint cndx, const
  //      Vector3D &c)
  void visit(
      uint andx,
      const Vector3D &a,
      uint bndx,
      const Vector3D &b,
      uint cndx,
      const Vector3D &c) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_TrianglesVisitorCall0 call = reinterpret_cast<CuteQt3DRender_Render_TrianglesVisitorCall0>(taken[0]);
      call(this, andx, &a, bndx, &b, cndx, &c, &handled);
      if (handled) return;
    }
  }
};

//  Qt3DRender::Render::TrianglesVisitor::~TrianglesVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16TrianglesVisitorD1Ev(
    Qt3DRender::Render::TrianglesVisitor *self) {
  delete self;
}

#if defined(__SSE2__)
//  void Qt3DRender::Render::TrianglesVisitor::visit(uint andx, const
//      Vector3D &a, uint bndx, const Vector3D &b, uint cndx, const Vector3D
//      &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16TrianglesVisitor5visitEjRKN8Qt3DCore12Vector3D_SSEEjS5_jS5_(
    Qt3DRender::Render::TrianglesVisitor *self,
    uint andx,
    const Qt3DCore::Vector3D_SSE *a,
    uint bndx,
    const Qt3DCore::Vector3D_SSE *b,
    uint cndx,
    const Qt3DCore::Vector3D_SSE *c) {
  self->visit(andx, *a, bndx, *b, cndx, *c);
}
#else
//  void Qt3DRender::Render::TrianglesVisitor::visit(uint andx, const
//      Vector3D &a, uint bndx, const Vector3D &b, uint cndx, const Vector3D
//      &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16TrianglesVisitor5visitEjRK9QVector3DjS4_jS4_(
    Qt3DRender::Render::TrianglesVisitor *self,
    uint andx,
    const QVector3D *a,
    uint bndx,
    const QVector3D *b,
    uint cndx,
    const QVector3D *c) {
  self->visit(andx, *a, bndx, *b, cndx, *c);
}
#endif  // defined(__SSE2__)

//  a Python function taken by a CuteQt3DRender_Render_TrianglesVisitor, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_TrianglesVisitor(
    Qt3DRender::Render::TrianglesVisitor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_TrianglesVisitor *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member NodeManagers *
//      Qt3DRender::Render::TrianglesVisitor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render16TrianglesVisitor9m_manager(
    Qt3DRender::Render::TrianglesVisitor *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::TrianglesVisitor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16TrianglesVisitor9m_manager(
    Qt3DRender::Render::TrianglesVisitor *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::TrianglesVisitor::m_nodeId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render16TrianglesVisitor8m_nodeId(
    Qt3DRender::Render::TrianglesVisitor *self) {
  return &self->m_nodeId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::TrianglesVisitor::m_nodeId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16TrianglesVisitor8m_nodeId(
    Qt3DRender::Render::TrianglesVisitor *self,
    const Qt3DCore::QNodeId *value) {
  self->m_nodeId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/trianglesvisitor_p.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DRender/qgeometryrenderer.h>
#include <Qt3DRender/private/managers_p.h>
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/buffermanager_p.h>
#include <Qt3DRender/private/pickingproxy_p.h>
#include <Qt3DRender/private/geometryrenderer_p.h>
#include <Qt3DRender/private/geometryrenderermanager_p.h>
#include <Qt3DRender/private/geometry_p.h>
#include <Qt3DRender/private/attribute_p.h>
#include <Qt3DRender/private/buffer_p.h>
#include <Qt3DRender/private/visitorutils_p.h>
#include <Qt3DRender/private/bufferutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 30, as local:trianglesvisitor.cpp:isTriangleBased
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline bool isTriangleBased(Qt3DRender::QGeometryRenderer::PrimitiveType type) noexcept
{
    switch (type) {
    case Qt3DRender::QGeometryRenderer::Triangles:
    case Qt3DRender::QGeometryRenderer::TriangleStrip:
    case Qt3DRender::QGeometryRenderer::TriangleFan:
    case Qt3DRender::QGeometryRenderer::TrianglesAdjacency:
    case Qt3DRender::QGeometryRenderer::TriangleStripAdjacency:
        return true;
    default:
        return false;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 48, as local:trianglesvisitor.cpp:traverseTrianglesIndexed
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename index, typename vertex>
void traverseTrianglesIndexed(index *indices,
                              vertex *vertices,
                              const BufferInfo &indexInfo,
                              const BufferInfo &vertexInfo,
                              TrianglesVisitor* visitor)
{
    uint i = 0;
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];
    while (i < indexInfo.count) {
        for (uint u = 0; u < 3; ++u) {
            ndx[u] = indices[i + u];
            uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        i += 3;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 75, as local:trianglesvisitor.cpp:traverseTriangles
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename vertex>
void traverseTriangles(vertex *vertices,
                       const BufferInfo &vertexInfo,
                       TrianglesVisitor* visitor)
{
    uint i = 0;

    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];
    while (i < vertexInfo.count) {
        for (uint u = 0; u < 3; ++u) {
            ndx[u] = (i + u);
            uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        i += 3;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 100, as local:trianglesvisitor.cpp:checkDegenerate
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
static inline bool checkDegenerate(const uint ndx[3], const uint idx, const uint u)
{
    for (uint j = 0; j < u; ++j) {
        if (idx == ndx[j])
            return true;
    }
    return false;
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 110, as local:trianglesvisitor.cpp:traverseTriangleStripIndexed
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename index, typename vertex>
void traverseTriangleStripIndexed(index *indices,
                                  vertex *vertices,
                                  const BufferInfo &indexInfo,
                                  const BufferInfo &vertexInfo,
                                  TrianglesVisitor* visitor)
{
    uint i = 0;
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];
    while (i < indexInfo.count - 2) {
        if (indexInfo.restartEnabled && indexInfo.restartIndexValue == static_cast<int>(indices[i + 2])) {
            i += 3;
            continue;
        }
        bool degenerate = false;
        for (uint u = 0; u < 3; ++u) {
            ndx[u] = indices[i + u];
            if (checkDegenerate(ndx, ndx[u], u)) {
                degenerate = true;
                break;
            }
            uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j)
                abc[u][j] = vertices[idx + j];
        }
        if (!degenerate)
            visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        ++i;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 146, as local:trianglesvisitor.cpp:traverseTriangleStrip
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename vertex>
void traverseTriangleStrip(vertex *vertices,
                           const BufferInfo &vertexInfo,
                           TrianglesVisitor* visitor)
{
    uint i = 0;

    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];
    while (i < vertexInfo.count - 2) {
        for (uint u = 0; u < 3; ++u) {
            ndx[u] = (i + u);
            uint idx = ndx[u] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        ++i;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 172, as local:trianglesvisitor.cpp:traverseTriangleFanIndexed
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename index, typename vertex>
void traverseTriangleFanIndexed(index *indices,
                                vertex *vertices,
                                const BufferInfo &indexInfo,
                                const BufferInfo &vertexInfo,
                                TrianglesVisitor* visitor)
{
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];

    for (uint j = 0; j < maxVerticesDataSize; ++j) {
        abc[0][j] = vertices[static_cast<int>(indices[0]) * verticesStride + j];
    }
    ndx[0] = indices[0];
    uint i = 1;
    while (i < indexInfo.count - 1) {
        if (indexInfo.restartEnabled && indexInfo.restartIndexValue == static_cast<int>(indices[i + 1])) {
            ndx[0] = indices[i + 2];
            i += 3;
            continue;
        }
        for (uint u = 0; u < 2; ++u) {
            ndx[u + 1] = indices[i + u];
            uint idx = ndx[u + 1] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u + 1][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        ++i;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 209, as local:trianglesvisitor.cpp:traverseTriangleFan
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename vertex>
void traverseTriangleFan(vertex *vertices,
                         const BufferInfo &vertexInfo,
                         TrianglesVisitor* visitor)
{
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];

    for (uint j = 0; j < maxVerticesDataSize; ++j) {
        abc[0][j] = vertices[j];
    }
    ndx[0] = 0;

    uint i = 1;
    while (i < vertexInfo.count - 1) {
        for (uint u = 0; u < 2; ++u) {
            ndx[u + 1] = (i + u);
            uint idx = ndx[u + 1] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u + 1][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        i += 1;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 240, as local:trianglesvisitor.cpp:traverseTriangleAdjacencyIndexed
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename index, typename vertex>
void traverseTriangleAdjacencyIndexed(index *indices,
                                      vertex *vertices,
                                      const BufferInfo &indexInfo,
                                      const BufferInfo &vertexInfo,
                                      TrianglesVisitor* visitor)
{
    uint i = 0;
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];
    while (i < indexInfo.count) {
        for (uint u = 0; u < 6; u += 2) {
            ndx[u / 2] = indices[i + u];
            uint idx = ndx[u / 2] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u / 2][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        i += 6;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 267, as local:trianglesvisitor.cpp:traverseTriangleAdjacency
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
inline template<typename Vertex>
void traverseTriangleAdjacency(Vertex *vertices,
                               const BufferInfo &vertexInfo,
                               TrianglesVisitor* visitor)
{
    uint i = 0;

    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);
    const uint verticesStride = vertexInfo.byteStride ? vertexInfo.byteStride / sizeof(Vertex) : maxVerticesDataSize;

    uint ndx[3];
    Vector3D abc[3];
    while (i < vertexInfo.count) {
        for (uint u = 0; u < 6; u += 2) {
            ndx[u / 2] = (i + u);
            uint idx = ndx[u / 2] * verticesStride;
            for (uint j = 0; j < maxVerticesDataSize; ++j) {
                abc[u / 2][j] = vertices[idx + j];
            }
        }
        visitor->visit(ndx[2], abc[2], ndx[1], abc[1], ndx[0], abc[0]);
        i += 6;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 345, as local:trianglesvisitor.cpp:IndexedVertexExecutor
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
template<typename Index, typename Visitor>
struct IndexedVertexExecutor
{
    template<typename Vertex>
    void operator ()(const BufferInfo &vertexInfo, Vertex * vertices)
    {
        switch (m_primitiveType) {
        case Qt3DRender::QGeometryRenderer::Triangles:
            traverseTrianglesIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TriangleStrip:
            traverseTriangleStripIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TriangleFan:
            traverseTriangleFanIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TrianglesAdjacency:
            traverseTriangleAdjacencyIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TriangleStripAdjacency: // fall through
        default:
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

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 376, as local:trianglesvisitor.cpp:IndexExecutor
namespace Qt3DRender::Render {
using namespace Qt3DCore;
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

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 395, as local:trianglesvisitor.cpp:VertexExecutor
namespace Qt3DRender::Render {
using namespace Qt3DCore;
namespace {
template<typename Visitor>
struct VertexExecutor
{
    template<typename Vertex>
    void operator ()(const BufferInfo &vertexInfo, Vertex *vertices)
    {
        switch (m_primitiveType) {
        case Qt3DRender::QGeometryRenderer::Triangles:
            traverseTriangles(vertices, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TriangleStrip:
            traverseTriangleStrip(vertices, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TriangleFan:
            traverseTriangleFan(vertices, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TrianglesAdjacency:
            traverseTriangleAdjacency(vertices, vertexInfo, m_visitor);
            return;
        case Qt3DRender::QGeometryRenderer::TriangleStripAdjacency:     // fall through
        default:
            return;
        }
    }

    Qt3DRender::QGeometryRenderer::PrimitiveType m_primitiveType;
    Visitor* m_visitor;
};
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 427, as _ZN10Qt3DRender6Render16TrianglesVisitorD2Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline TrianglesVisitor::~TrianglesVisitor()
{

}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 432, as _ZN10Qt3DRender6Render16TrianglesVisitor5applyEPKN8Qt3DCore7QEntityE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void TrianglesVisitor::apply(const Qt3DCore::QEntity *entity)
{
    GeometryRenderer *renderer = m_manager->geometryRendererManager()->lookupResource(entity->id());
    apply(renderer, entity->id());
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/trianglesvisitor.cpp, line 438, as _ZN10Qt3DRender6Render16TrianglesVisitor5applyEPKNS0_16GeometryRendererEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void TrianglesVisitor::apply(const GeometryRenderer *renderer, const Qt3DCore::QNodeId id)
{
    m_nodeId = id;
    if (renderer && renderer->instanceCount() == 1 && isTriangleBased(renderer->primitiveType())) {
        Visitor::visitPrimitives<GeometryRenderer, VertexExecutor<TrianglesVisitor>,
                IndexExecutor<TrianglesVisitor>, TrianglesVisitor>(m_manager, renderer, this);
    }
}
}  // namespace Qt3DRender::Render

//  -----------------------------------------------------------------------

//  Qt3DRender::Render::TrianglesVisitor::TrianglesVisitor(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TrianglesVisitor *ritual_ZN10Qt3DRender6Render16TrianglesVisitorC1EPNS0_12NodeManagersE(
    Qt3DRender::Render::NodeManagers *manager) {
  return new CuteQt3DRender_Render_TrianglesVisitor(manager);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DRender::Render::TrianglesVisitor::apply(const Qt3DCore::QEntity
//      *entity)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16TrianglesVisitor5applyEPKN8Qt3DCore7QEntityE(
    Qt3DRender::Render::TrianglesVisitor *self,
    const Qt3DCore::QEntity *entity) {
  self->apply(entity);
}

//  void Qt3DRender::Render::TrianglesVisitor::apply(const GeometryRenderer
//      *renderer, const Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16TrianglesVisitor5applyEPKNS0_16GeometryRendererEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::TrianglesVisitor *self,
    const Qt3DRender::Render::GeometryRenderer *renderer,
    const Qt3DCore::QNodeId *id) {
  self->apply(renderer, *id);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::TrianglesVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_TrianglesVisitor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::TrianglesVisitor>());
}
