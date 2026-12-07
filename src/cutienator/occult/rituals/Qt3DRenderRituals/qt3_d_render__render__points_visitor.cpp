//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pointsvisitor_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: Qt's 'Vector3D' is the SSE class
//  Qt3DCore::Vector3D_SSE where __SSE2__ is defined and QVector3D
//  elsewhere; the 'visit' ritual and its key for 'take' are written
//  for both, under that #if (the compiler refused a QVector3D for the
//  SSE class). Kept as it is when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pointsvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <cstring>

//  A Qt3DRender::Render::PointsVisitor that Python can take functions over in. Every Qt3DRender::Render::PointsVisitor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_PointsVisitorCall0)(const void *, uint, const Vector3D *, int *);
class CuteQt3DRender_Render_PointsVisitor : public Qt3DRender::Render::PointsVisitor {
public:
  using Qt3DRender::Render::PointsVisitor::PointsVisitor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if defined(__SSE2__)
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render13PointsVisitor5visitEjRKN8Qt3DCore12Vector3D_SSEE")) {
      taken[0] = call;
      return true;
    }
#else
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render13PointsVisitor5visitEjRK9QVector3D")) {
      taken[0] = call;
      return true;
    }
#endif  // defined(__SSE2__)
    return false;
  }

  //  void Qt3DRender::Render::PointsVisitor::visit(uint ndx, const
  //      Vector3D &c)
  void visit(uint ndx, const Vector3D &c) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_PointsVisitorCall0 call = reinterpret_cast<CuteQt3DRender_Render_PointsVisitorCall0>(taken[0]);
      call(this, ndx, &c, &handled);
      if (handled) return;
    }
  }
};

//  Qt3DRender::Render::PointsVisitor::~PointsVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PointsVisitorD1Ev(
    Qt3DRender::Render::PointsVisitor *self) {
  delete self;
}

#if defined(__SSE2__)
//  void Qt3DRender::Render::PointsVisitor::visit(uint ndx, const Vector3D
//      &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PointsVisitor5visitEjRKN8Qt3DCore12Vector3D_SSEE(
    Qt3DRender::Render::PointsVisitor *self,
    uint ndx,
    const Qt3DCore::Vector3D_SSE *c) {
  self->visit(ndx, *c);
}
#else
//  void Qt3DRender::Render::PointsVisitor::visit(uint ndx, const Vector3D
//      &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PointsVisitor5visitEjRK9QVector3D(
    Qt3DRender::Render::PointsVisitor *self,
    uint ndx,
    const QVector3D *c) {
  self->visit(ndx, *c);
}
#endif  // defined(__SSE2__)

//  a Python function taken by a CuteQt3DRender_Render_PointsVisitor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_PointsVisitor(
    Qt3DRender::Render::PointsVisitor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_PointsVisitor *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member NodeManagers *
//      Qt3DRender::Render::PointsVisitor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render13PointsVisitor9m_manager(
    Qt3DRender::Render::PointsVisitor *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::PointsVisitor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13PointsVisitor9m_manager(
    Qt3DRender::Render::PointsVisitor *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PointsVisitor::m_nodeId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render13PointsVisitor8m_nodeId(
    Qt3DRender::Render::PointsVisitor *self) {
  return &self->m_nodeId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PointsVisitor::m_nodeId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13PointsVisitor8m_nodeId(
    Qt3DRender::Render::PointsVisitor *self,
    const Qt3DCore::QNodeId *value) {
  self->m_nodeId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pointsvisitor_p.h>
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

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 27, as local:pointsvisitor.cpp:traverseCoordinatesIndexed
namespace Qt3DRender::Render {
namespace {
inline template<typename Index, typename Vertex>
void traverseCoordinatesIndexed(Index *indices,
                                Vertex *vertices,
                                const BufferInfo &indexInfo,
                                const BufferInfo &vertexInfo,
                                PointsVisitor *visitor)
{
    uint i = 0;
    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx;
    Vector3D abc;
    while (i < indexInfo.count) {
        ndx = indices[i];
        const uint idx = ndx * verticesStride;
        for (uint j = 0; j < maxVerticesDataSize; ++j) {
            abc[j] = vertices[idx + j];
        }
        visitor->visit(ndx, abc);
        ++i;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 52, as local:pointsvisitor.cpp:traverseCoordinates
namespace Qt3DRender::Render {
namespace {
inline template<typename Vertex>
void traverseCoordinates(Vertex *vertices,
                         const BufferInfo &vertexInfo,
                         PointsVisitor *visitor)
{
    const uint verticesStride = vertexInfo.byteStride / sizeof(Vertex);
    const uint maxVerticesDataSize = qMin(vertexInfo.dataSize, 3U);

    uint ndx = 0;
    Vector3D abc;
    while (ndx < vertexInfo.count) {
        const uint idx = ndx * verticesStride;
        for (uint j = 0; j < maxVerticesDataSize; ++j)
            abc[j] = vertices[idx + j];
        visitor->visit(ndx, abc);
        ++ndx;
    }
}
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 71, as local:pointsvisitor.cpp:IndexedVertexExecutor
namespace Qt3DRender::Render {
namespace {
template<typename Index, typename Visitor>
struct IndexedVertexExecutor
{
    template<typename Vertex>
    void operator ()(const BufferInfo &vertexInfo, Vertex * vertices)
    {
        traverseCoordinatesIndexed(m_indices, vertices, m_indexBufferInfo, vertexInfo, m_visitor);
    }

    BufferInfo m_indexBufferInfo;
    Index *m_indices;
    Qt3DRender::QGeometryRenderer::PrimitiveType m_primitiveType;
    Visitor* m_visitor;
};
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 86, as local:pointsvisitor.cpp:IndexExecutor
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

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 105, as local:pointsvisitor.cpp:VertexExecutor
namespace Qt3DRender::Render {
namespace {
template<typename Visitor>
struct VertexExecutor
{
    template<typename Vertex>
    void operator ()(const BufferInfo &vertexInfo, Vertex *vertices)
    {
        switch (m_primitiveType) {
        case Qt3DRender::QGeometryRenderer::Points:
            traverseCoordinates(vertices, vertexInfo, m_visitor);
            return;
        default:
            Q_UNREACHABLE_RETURN();
        }
    }

    Qt3DRender::QGeometryRenderer::PrimitiveType m_primitiveType;
    Visitor* m_visitor;
};
}  // namespace
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 127, as _ZN10Qt3DRender6Render13PointsVisitorD2Ev
namespace Qt3DRender::Render {
inline PointsVisitor::~PointsVisitor()
{

}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 132, as _ZN10Qt3DRender6Render13PointsVisitor5applyEPKN8Qt3DCore7QEntityE
namespace Qt3DRender::Render {
inline void PointsVisitor::apply(const Qt3DCore::QEntity *entity)
{
    GeometryRenderer *renderer = m_manager->geometryRendererManager()->lookupResource(entity->id());
    apply(renderer, entity->id());
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 138, as _ZN10Qt3DRender6Render13PointsVisitor5applyEPKNS0_16GeometryRendererEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline void PointsVisitor::apply(const GeometryRenderer *renderer, const Qt3DCore::QNodeId id)
{
    m_nodeId = id;
    if (renderer && renderer->instanceCount() == 1) {
        Visitor::visitPrimitives<GeometryRenderer, VertexExecutor<PointsVisitor>,
                                 IndexExecutor<PointsVisitor>, PointsVisitor>(m_manager, renderer, this);
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/pointsvisitor.cpp, line 147, as _ZN10Qt3DRender6Render13PointsVisitor5applyEPKNS0_12PickingProxyEN8Qt3DCore7QNodeIdE
namespace Qt3DRender::Render {
inline void PointsVisitor::apply(const PickingProxy *proxy, const Qt3DCore::QNodeId id)
{
    m_nodeId = id;
    if (proxy && proxy->instanceCount() == 1) {
        Visitor::visitPrimitives<PickingProxy, VertexExecutor<PointsVisitor>,
                                 IndexExecutor<PointsVisitor>, PointsVisitor>(m_manager, proxy, this);
    }
}
}  // namespace Qt3DRender::Render

//  -----------------------------------------------------------------------

//  Qt3DRender::Render::PointsVisitor::PointsVisitor(NodeManagers *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PointsVisitor *ritual_ZN10Qt3DRender6Render13PointsVisitorC1EPNS0_12NodeManagersE(
    Qt3DRender::Render::NodeManagers *manager) {
  return new CuteQt3DRender_Render_PointsVisitor(manager);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DRender::Render::PointsVisitor::apply(const Qt3DCore::QEntity
//      *entity)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PointsVisitor5applyEPKN8Qt3DCore7QEntityE(
    Qt3DRender::Render::PointsVisitor *self,
    const Qt3DCore::QEntity *entity) {
  self->apply(entity);
}

//  void Qt3DRender::Render::PointsVisitor::apply(const GeometryRenderer
//      *renderer, const Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PointsVisitor5applyEPKNS0_16GeometryRendererEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::PointsVisitor *self,
    const Qt3DRender::Render::GeometryRenderer *renderer,
    const Qt3DCore::QNodeId *id) {
  self->apply(renderer, *id);
}

//  void Qt3DRender::Render::PointsVisitor::apply(const PickingProxy *proxy,
//      const Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PointsVisitor5applyEPKNS0_12PickingProxyEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::PointsVisitor *self,
    const Qt3DRender::Render::PickingProxy *proxy,
    const Qt3DCore::QNodeId *id) {
  self->apply(proxy, *id);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::PointsVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PointsVisitor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PointsVisitor>());
}
