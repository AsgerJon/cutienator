//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qcuboidgeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qcuboidgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qcuboidgeometry.h>
#include <Qt3DExtras/private/qcuboidgeometry_p.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/private/corelogging_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 20, as local:qcuboidgeometry.cpp:PositiveX
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
enum PlaneNormal {
    PositiveX,
    NegativeX,
    PositiveY,
    NegativeY,
    PositiveZ,
    NegativeZ
};
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 29, as local:qcuboidgeometry.cpp:createPlaneVertexData
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createPlaneVertexData(float w, float h, const QSize &resolution,
                           PlaneNormal normal, float planeDistance,
                           float *vertices)
{
    const float a0 = -w / 2.0f;
    const float b0 = -h / 2.0f;
    const float da = w / (resolution.width() - 1);
    const float db = h / (resolution.height() - 1);
    const float du = 1.0f / (resolution.width() - 1);
    const float dv = 1.0f / (resolution.height() - 1);

    switch (normal) {
    case NegativeX:
        // Iterate over z
        for (int j = resolution.height() - 1; j >= 0; --j) {
            const float b = b0 + static_cast<float>(j) * db;
            const float v = static_cast<float>(j) * dv;

            // Iterate over y
            for (int i = 0; i < resolution.width(); ++i) {
                const float a = a0 + static_cast<float>(i) * da;
                const float u = static_cast<float>(i) * du;

                // position
                *vertices++ = planeDistance;
                *vertices++ = a;
                *vertices++ = b;

                // texture coordinates
                *vertices++ = v;
                *vertices++ = u;

                // normal
                *vertices++ = -1.0f;
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;

                // tangent
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;
                *vertices++ = 1.0f;
            }
        }
        break;

    case PositiveX: {
        // Iterate over z
        for (int j = 0; j < resolution.height(); ++j) {
            const float b = b0 + static_cast<float>(j) * db;
            const float v = static_cast<float>(j) * dv;

            // Iterate over y
            for (int i = 0; i < resolution.width(); ++i) {
                const float a = a0 + static_cast<float>(i) * da;
                const float u = static_cast<float>(i) * du;

                // position
                *vertices++ = planeDistance;
                *vertices++ = a;
                *vertices++ = b;

                // texture coordinates
                *vertices++ = 1.0f - v;
                *vertices++ = u;

                // normal
                *vertices++ = 1.0f;
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;

                // tangent
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = -1.0f;
                *vertices++ = 1.0f;
            }
        }
        break;
    }

    case NegativeY:
        // Iterate over z
        for (int j = 0; j < resolution.height(); ++j) {
            const float b = b0 + static_cast<float>(j) * db;
            const float v = static_cast<float>(j) * dv;

            // Iterate over x
            // This iterates in the opposite sense to the other directions
            // so that the winding order is correct
            for (int i = 0; i < resolution.width(); ++i) {
                const float a = a0 + static_cast<float>(i) * da;
                const float u = static_cast<float>(i) * du;

                // position
                *vertices++ = a;
                *vertices++ = planeDistance;
                *vertices++ = b;

                // texture coordinates
                *vertices++ = u;
                *vertices++ = v;

                // normal
                *vertices++ = 0.0f;
                *vertices++ = -1.0f;
                *vertices++ = 0.0f;

                // tangent
                *vertices++ = 1.0f;
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;
            }
        }
        break;

    case PositiveY: {
        // Iterate over z
        for (int j = resolution.height() - 1; j >= 0; --j) {
            const float b = b0 + static_cast<float>(j) * db;
            const float v = static_cast<float>(j) * dv;

            // Iterate over x
            // This iterates in the opposite sense to the other directions
            // so that the winding order is correct
            for (int i = 0; i < resolution.width(); ++i) {
                const float a = a0 + static_cast<float>(i) * da;
                const float u = static_cast<float>(i) * du;

                // position
                *vertices++ = a;
                *vertices++ = planeDistance;
                *vertices++ = b;

                // texture coordinates
                *vertices++ = u;
                *vertices++ = 1.0f - v;

                // normal
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;
                *vertices++ = 0.0f;

                // tangent
                *vertices++ = 1.0f;
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;
            }
        }
        break;
    }

    case NegativeZ:
        // Iterate over y
        for (int j = 0; j < resolution.height(); ++j) {
            const float b = b0 + static_cast<float>(j) * db;
            const float v = static_cast<float>(j) * dv;

            // Iterate over x
            for (int i = resolution.width() - 1; i >= 0; --i) {
                const float a = a0 + static_cast<float>(i) * da;
                const float u = static_cast<float>(i) * du;

                // position
                *vertices++ = a;
                *vertices++ = b;
                *vertices++ = planeDistance;

                // texture coordinates
                *vertices++ = 1.0f - u;
                *vertices++ = v;

                // normal
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = -1.0f;

                // tangent
                *vertices++ = -1.0f;
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;
            }
        }
        break;

    case PositiveZ: {
        // Iterate over y
        for (int j = 0; j < resolution.height(); ++j) {
            const float b = b0 + static_cast<float>(j) * db;
            const float v = static_cast<float>(j) * dv;

            // Iterate over x
            for (int i = 0; i < resolution.width(); ++i) {
                const float a = a0 + static_cast<float>(i) * da;
                const float u = static_cast<float>(i) * du;

                // position
                *vertices++ = a;
                *vertices++ = b;
                *vertices++ = planeDistance;

                // texture coordinates
                *vertices++ = u;
                *vertices++ = v;

                // normal
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;

                // tangent
                *vertices++ = 1.0f;
                *vertices++ = 0.0f;
                *vertices++ = 0.0f;
                *vertices++ = 1.0f;
            }
        }
        break;
    }
    } // switch (normal)
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 254, as local:qcuboidgeometry.cpp:createPlaneIndexData
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createPlaneIndexData(const QSize &resolution, quint16 *indices, quint16 &baseVertex)
{
    // Populate indices taking care to get correct CCW winding on all faces
    // Iterate over v direction (rows)
    for (int j = 0; j < resolution.height() - 1; ++j) {
        const int rowStartIndex = j * resolution.width() + baseVertex;
        const int nextRowStartIndex = (j + 1) * resolution.width() + baseVertex;

        // Iterate over u direction (columns)
        for (int i = 0; i < resolution.width() - 1; ++i) {
            // Split quad into two triangles
            *indices++ = rowStartIndex + i;
            *indices++ = rowStartIndex + i + 1;
            *indices++ = nextRowStartIndex + i;

            *indices++ = nextRowStartIndex + i;
            *indices++ = rowStartIndex + i + 1;
            *indices++ = nextRowStartIndex + i + 1;
        }
    }
    baseVertex += resolution.width() * resolution.height();
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 350, as _ZN10Qt3DExtras22QCuboidGeometryPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QCuboidGeometryPrivate::QCuboidGeometryPrivate()
    : QGeometryPrivate()
    , m_xExtent(1.0f)
    , m_yExtent(1.0f)
    , m_zExtent(1.0f)
    , m_yzFaceResolution(2, 2)
    , m_xzFaceResolution(2, 2)
    , m_xyFaceResolution(2, 2)
    , m_positionAttribute(nullptr)
    , m_normalAttribute(nullptr)
    , m_texCoordAttribute(nullptr)
    , m_tangentAttribute(nullptr)
    , m_indexAttribute(nullptr)
    , m_vertexBuffer(nullptr)
    , m_indexBuffer(nullptr)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 277, as local:qcuboidgeometry.cpp:createCuboidVertexData
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline QByteArray createCuboidVertexData(float xExtent,
                                  float yExtent,
                                  float zExtent,
                                  const QSize &yzResolution,
                                  const QSize &xzResolution,
                                  const QSize &xyResolution)
{
    Q_ASSERT(xExtent > 0.0f && yExtent > 0.0f && zExtent > 0.0);
    Q_ASSERT(yzResolution.width() >= 2 && yzResolution.height() >=2);
    Q_ASSERT(xzResolution.width() >= 2 && xzResolution.height() >=2);
    Q_ASSERT(xyResolution.width() >= 2 && xyResolution.height() >=2);

    const int yzVerts = yzResolution.width() * yzResolution.height();
    const int xzVerts = xzResolution.width() * xzResolution.height();
    const int xyVerts = xyResolution.width() * xyResolution.height();
    const int nVerts = 2 * (yzVerts + xzVerts + xyVerts);

    const quint32 elementSize = 3 + 3 + 2 + 4;
    const quint32 stride = elementSize * sizeof(float);
    QByteArray vertexBytes;
    vertexBytes.resize(stride * nVerts);
    float* vertices = reinterpret_cast<float*>(vertexBytes.data());

    createPlaneVertexData(yExtent, zExtent, yzResolution, PositiveX, xExtent * 0.5f, vertices);
    vertices += yzVerts * elementSize;
    createPlaneVertexData(yExtent, zExtent, yzResolution, NegativeX, -xExtent * 0.5f, vertices);
    vertices += yzVerts * elementSize;
    createPlaneVertexData(xExtent, zExtent, xzResolution, PositiveY, yExtent * 0.5f, vertices);
    vertices += xzVerts * elementSize;
    createPlaneVertexData(xExtent, zExtent, xzResolution, NegativeY, -yExtent * 0.5f, vertices);
    vertices += xzVerts * elementSize;
    createPlaneVertexData(xExtent, yExtent, xyResolution, PositiveZ, zExtent * 0.5f, vertices);
    vertices += xyVerts * elementSize;
    createPlaneVertexData(xExtent, yExtent, xyResolution, NegativeZ, -zExtent * 0.5f, vertices);

    return vertexBytes;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 315, as local:qcuboidgeometry.cpp:createCuboidIndexData
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline QByteArray createCuboidIndexData(const QSize &yzResolution,
                                 const QSize &xzResolution,
                                 const QSize &xyResolution)
{
    Q_ASSERT(yzResolution.width() >= 2 && yzResolution.height() >= 2);
    Q_ASSERT(xzResolution.width() >= 2 && xzResolution.height() >= 2);
    Q_ASSERT(xyResolution.width() >= 2 && xyResolution.height() >= 2);

    const int yzIndices = 2 * 3 * (yzResolution.width() - 1) * (yzResolution.height() - 1);
    const int xzIndices = 2 * 3 * (xzResolution.width() - 1) * (xzResolution.height() - 1);
    const int xyIndices = 2 * 3 * (xyResolution.width() - 1) * (xyResolution.height() - 1);
    const qsizetype indexCount = 2 * (yzIndices + xzIndices + xyIndices);

    QByteArray indexData;
    indexData.resize(indexCount * sizeof(quint16));
    quint16 *indices = reinterpret_cast<quint16 *>(indexData.data());
    quint16 baseIndex = 0;

    createPlaneIndexData(yzResolution, indices, baseIndex);
    indices += yzIndices;
    createPlaneIndexData(yzResolution, indices, baseIndex);
    indices += yzIndices;
    createPlaneIndexData(xzResolution, indices, baseIndex);
    indices += xzIndices;
    createPlaneIndexData(xzResolution, indices, baseIndex);
    indices += xzIndices;
    createPlaneIndexData(xyResolution, indices, baseIndex);
    indices += xyIndices;
    createPlaneIndexData(xyResolution, indices, baseIndex);

    return indexData;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 368, as _ZN10Qt3DExtras22QCuboidGeometryPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QCuboidGeometryPrivate::init()
{
    Q_Q(QCuboidGeometry);
    m_positionAttribute = new Qt3DCore::QAttribute(q);
    m_normalAttribute = new Qt3DCore::QAttribute(q);
    m_texCoordAttribute = new Qt3DCore::QAttribute(q);
    m_tangentAttribute = new Qt3DCore::QAttribute(q);
    m_indexAttribute = new Qt3DCore::QAttribute(q);
    m_vertexBuffer = new Qt3DCore::QBuffer(q);
    m_indexBuffer = new Qt3DCore::QBuffer(q);

    // vec3 pos vec2 tex vec3 normal vec4 tangent
    const quint32 stride = (3 + 2 + 3 + 4) * sizeof(float);
    const int yzIndices = 2 * 3 * (m_yzFaceResolution.width() - 1) * (m_yzFaceResolution.height() - 1);
    const int xzIndices = 2 * 3 * (m_xzFaceResolution.width() - 1) * (m_xzFaceResolution.height() - 1);
    const int xyIndices = 2 * 3 * (m_xyFaceResolution.width() - 1) * (m_xyFaceResolution.height() - 1);
    const int yzVerts = m_yzFaceResolution.width() * m_yzFaceResolution.height();
    const int xzVerts = m_xzFaceResolution.width() * m_xzFaceResolution.height();
    const int xyVerts = m_xyFaceResolution.width() * m_xyFaceResolution.height();

    const int nVerts = 2 * (yzVerts + xzVerts + xyVerts);
    const int indexCount = 2 * (yzIndices + xzIndices + xyIndices);

    m_positionAttribute->setName(QAttribute::defaultPositionAttributeName());
    m_positionAttribute->setVertexBaseType(QAttribute::Float);
    m_positionAttribute->setVertexSize(3);
    m_positionAttribute->setAttributeType(QAttribute::VertexAttribute);
    m_positionAttribute->setBuffer(m_vertexBuffer);
    m_positionAttribute->setByteStride(stride);
    m_positionAttribute->setCount(nVerts);

    m_texCoordAttribute->setName(QAttribute::defaultTextureCoordinateAttributeName());
    m_texCoordAttribute->setVertexBaseType(QAttribute::Float);
    m_texCoordAttribute->setVertexSize(2);
    m_texCoordAttribute->setAttributeType(QAttribute::VertexAttribute);
    m_texCoordAttribute->setBuffer(m_vertexBuffer);
    m_texCoordAttribute->setByteStride(stride);
    m_texCoordAttribute->setByteOffset(3 * sizeof(float));
    m_texCoordAttribute->setCount(nVerts);

    m_normalAttribute->setName(QAttribute::defaultNormalAttributeName());
    m_normalAttribute->setVertexBaseType(QAttribute::Float);
    m_normalAttribute->setVertexSize(3);
    m_normalAttribute->setAttributeType(QAttribute::VertexAttribute);
    m_normalAttribute->setBuffer(m_vertexBuffer);
    m_normalAttribute->setByteStride(stride);
    m_normalAttribute->setByteOffset(5 * sizeof(float));
    m_normalAttribute->setCount(nVerts);

    m_tangentAttribute->setName(QAttribute::defaultTangentAttributeName());
    m_tangentAttribute->setVertexBaseType(QAttribute::Float);
    m_tangentAttribute->setVertexSize(4);
    m_tangentAttribute->setAttributeType(QAttribute::VertexAttribute);
    m_tangentAttribute->setBuffer(m_vertexBuffer);
    m_tangentAttribute->setByteStride(stride);
    m_tangentAttribute->setByteOffset(8 * sizeof(float));
    m_tangentAttribute->setCount(nVerts);

    m_indexAttribute->setAttributeType(QAttribute::IndexAttribute);
    m_indexAttribute->setVertexBaseType(QAttribute::UnsignedShort);
    m_indexAttribute->setBuffer(m_indexBuffer);

    m_indexAttribute->setCount(indexCount);

    m_vertexBuffer->setData(generateVertexData());
    m_indexBuffer->setData(generateIndexData());

    q->addAttribute(m_positionAttribute);
    q->addAttribute(m_texCoordAttribute);
    q->addAttribute(m_normalAttribute);
    q->addAttribute(m_tangentAttribute);
    q->addAttribute(m_indexAttribute);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 442, as _ZNK10Qt3DExtras22QCuboidGeometryPrivate18generateVertexDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QCuboidGeometryPrivate::generateVertexData() const
{
    return createCuboidVertexData(m_xExtent, m_yExtent, m_zExtent,
                                  m_yzFaceResolution, m_xzFaceResolution, m_xyFaceResolution);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcuboidgeometry.cpp, line 448, as _ZNK10Qt3DExtras22QCuboidGeometryPrivate17generateIndexDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QCuboidGeometryPrivate::generateIndexData() const
{
    return createCuboidIndexData(m_yzFaceResolution, m_xzFaceResolution, m_xyFaceResolution);
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QCuboidGeometryPrivate that Python can take functions over in. Every Qt3DExtras::QCuboidGeometryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QCuboidGeometryPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QCuboidGeometryPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QCuboidGeometryPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QCuboidGeometryPrivate : public Qt3DExtras::QCuboidGeometryPrivate {
public:
  using Qt3DExtras::QCuboidGeometryPrivate::QCuboidGeometryPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QGeometryPrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QCuboidGeometryPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QCuboidGeometryPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryPrivate::setScene(scene);
  }

  //  void Qt3DCore::QGeometryPrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QCuboidGeometryPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QCuboidGeometryPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryPrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DExtras_QCuboidGeometryPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QCuboidGeometryPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QCuboidGeometryPrivate::QCuboidGeometryPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QCuboidGeometryPrivate *ritual_ZN10Qt3DExtras22QCuboidGeometryPrivateC1Ev() {
  return new CuteQt3DExtras_QCuboidGeometryPrivate();
}

//  QCuboidGeometry *Qt3DExtras::QCuboidGeometryPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QCuboidGeometry *ritual_ZN10Qt3DExtras22QCuboidGeometryPrivate6q_funcEv(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->q_func();
}

//  const QCuboidGeometry *Qt3DExtras::QCuboidGeometryPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QCuboidGeometry *ritual_ZNK10Qt3DExtras22QCuboidGeometryPrivate6q_funcEv(
    const Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QCuboidGeometryPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QCuboidGeometryPrivate(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QCuboidGeometryPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  reads the data member float Qt3DExtras::QCuboidGeometryPrivate::m_xExtent
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras22QCuboidGeometryPrivate9m_xExtent(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_xExtent;
}

//  writes the data member float
//      Qt3DExtras::QCuboidGeometryPrivate::m_xExtent
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate9m_xExtent(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    float value) {
  self->m_xExtent = value;
}

//  reads the data member float Qt3DExtras::QCuboidGeometryPrivate::m_yExtent
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras22QCuboidGeometryPrivate9m_yExtent(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_yExtent;
}

//  writes the data member float
//      Qt3DExtras::QCuboidGeometryPrivate::m_yExtent
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate9m_yExtent(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    float value) {
  self->m_yExtent = value;
}

//  reads the data member float Qt3DExtras::QCuboidGeometryPrivate::m_zExtent
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras22QCuboidGeometryPrivate9m_zExtent(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_zExtent;
}

//  writes the data member float
//      Qt3DExtras::QCuboidGeometryPrivate::m_zExtent
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate9m_zExtent(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    float value) {
  self->m_zExtent = value;
}

//  reads the data member QSize
//      Qt3DExtras::QCuboidGeometryPrivate::m_yzFaceResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_yzFaceResolution(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return &self->m_yzFaceResolution;
}

//  writes the data member QSize
//      Qt3DExtras::QCuboidGeometryPrivate::m_yzFaceResolution
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_yzFaceResolution(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    const QSize *value) {
  self->m_yzFaceResolution = *value;
}

//  reads the data member QSize
//      Qt3DExtras::QCuboidGeometryPrivate::m_xzFaceResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_xzFaceResolution(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return &self->m_xzFaceResolution;
}

//  writes the data member QSize
//      Qt3DExtras::QCuboidGeometryPrivate::m_xzFaceResolution
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_xzFaceResolution(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    const QSize *value) {
  self->m_xzFaceResolution = *value;
}

//  reads the data member QSize
//      Qt3DExtras::QCuboidGeometryPrivate::m_xyFaceResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_xyFaceResolution(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return &self->m_xyFaceResolution;
}

//  writes the data member QSize
//      Qt3DExtras::QCuboidGeometryPrivate::m_xyFaceResolution
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_xyFaceResolution(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    const QSize *value) {
  self->m_xyFaceResolution = *value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_positionAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_positionAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_normalAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_normalAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_texCoordAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_texCoordAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_tangentAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_tangentAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_tangentAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_tangentAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_tangentAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_tangentAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_indexAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCuboidGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_indexAttribute = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCuboidGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_vertexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCuboidGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_vertexBuffer = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCuboidGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras22QCuboidGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  return self->m_indexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCuboidGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QCuboidGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QCuboidGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_indexBuffer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>

//  void Qt3DExtras::QCuboidGeometryPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras22QCuboidGeometryPrivate4initEv(
    Qt3DExtras::QCuboidGeometryPrivate *self) {
  self->init();
}

//  QByteArray Qt3DExtras::QCuboidGeometryPrivate::generateVertexData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DExtras22QCuboidGeometryPrivate18generateVertexDataEv(
    const Qt3DExtras::QCuboidGeometryPrivate *self) {
  return new QByteArray(self->generateVertexData());
}

//  QByteArray Qt3DExtras::QCuboidGeometryPrivate::generateIndexData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DExtras22QCuboidGeometryPrivate17generateIndexDataEv(
    const Qt3DExtras::QCuboidGeometryPrivate *self) {
  return new QByteArray(self->generateIndexData());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QCuboidGeometryPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QCuboidGeometryPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QCuboidGeometryPrivate>());
}
