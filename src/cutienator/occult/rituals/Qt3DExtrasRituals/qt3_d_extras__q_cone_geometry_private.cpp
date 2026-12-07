//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qconegeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qconegeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qconegeometry.h>
#include <Qt3DExtras/private/qconegeometry_p.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qbuffer.h>
#include <QtGui/QVector3D>
#include <cmath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 41, as local:qconegeometry.cpp:faceCount
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline int faceCount(int slices, int rings, int capCount)
{
    return (slices * 2) * (rings - 1) + slices * capCount;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 46, as local:qconegeometry.cpp:vertexCount
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline int vertexCount(int slices, int rings, int capCount)
{
    return (slices + 1) * rings + capCount * (slices + 2);
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 51, as local:qconegeometry.cpp:createSidesVertices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createSidesVertices(float *&verticesPtr,
                         int rings,
                         int slices,
                         double topRadius,
                         double bottomRadius,
                         double length)
{
    const float dY = length / static_cast<float>(rings - 1);
    const float dTheta = (M_PI * 2) / static_cast<float>(slices);

    for (int ring = 0; ring < rings; ++ring) {
        const float y = -length / 2.0f + static_cast<float>(ring) * dY;

        const float t = (y + length / 2) / length;
        const float radius = (bottomRadius * (1 - t)) + (t * topRadius);

        for (int slice = 0; slice <= slices; ++slice) {
            const float theta = static_cast<float>(slice) * dTheta;
            const float ta = std::tan((M_PI/2) - std::atan(length / (bottomRadius - topRadius)));
            const float ct = std::cos(theta);
            const float st = std::sin(theta);

            *verticesPtr++ = radius * ct;
            *verticesPtr++ = y;
            *verticesPtr++ = radius * st;

            *verticesPtr++ = (y + length / 2.0) / length;
            *verticesPtr++ = theta / (M_PI * 2);

            QVector3D n(ct, ta, st);
            n.normalize();
            *verticesPtr++ = n.x();
            *verticesPtr++ = n.y();
            *verticesPtr++ = n.z();
        }
    }
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 89, as local:qconegeometry.cpp:createSidesIndices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createSidesIndices(quint16 *&indicesPtr, int rings, int slices)
{
    for (int ring = 0; ring < rings-1; ++ring) {
        const int ringIndexStart = ring * (slices + 1);
        const int nextRingIndexStart = (ring + 1) * (slices + 1);

        for (int slice = 0; slice <= slices; ++slice) {
            if (slice == slices)
                continue;

            const int nextSlice = slice + 1;

            *indicesPtr++ = (ringIndexStart + slice);
            *indicesPtr++ = (nextRingIndexStart + slice);
            *indicesPtr++ = (ringIndexStart + nextSlice);
            *indicesPtr++ = (ringIndexStart + nextSlice);
            *indicesPtr++ = (nextRingIndexStart + slice);
            *indicesPtr++ = (nextRingIndexStart + nextSlice);
        }
    }
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 111, as local:qconegeometry.cpp:createDiscVertices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createDiscVertices(float *&verticesPtr,
                        int slices,
                        double topRadius,
                        double bottomRadius,
                        double length,
                        double yPosition)
{
    const float dTheta = (M_PI * 2) / static_cast<float>(slices);
    const double yNormal = (yPosition < 0.0f) ? -1.0f : 1.0f;

    *verticesPtr++ = 0.0f;
    *verticesPtr++ = yPosition;
    *verticesPtr++ = 0.0f;

    *verticesPtr++ = 1.0f;
    *verticesPtr++ = 0.0f;

    *verticesPtr++ = 0.0f;
    *verticesPtr++ = yNormal;
    *verticesPtr++ = 0.0f;


    for (int slice = 0; slice <= slices; ++slice)
    {
        const float theta = static_cast<float>(slice) * dTheta;
        const float ct = std::cos(theta);
        const float st = std::sin(theta);

        const float t = (yPosition + length / 2) / length;
        const float radius = (bottomRadius * (1 - t)) + (t * topRadius);

        *verticesPtr++ = radius * ct;
        *verticesPtr++ = yPosition;
        *verticesPtr++ = radius * st;

        *verticesPtr++ = 1.0f;
        *verticesPtr++ = theta / (M_PI * 2);

        *verticesPtr++ = 0.0f;
        *verticesPtr++ = yNormal;
        *verticesPtr++ = 0.0f;
    }
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 155, as local:qconegeometry.cpp:createDiscIndices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createDiscIndices(quint16 *&indicesPtr,
                       int discCenterIndex,
                       int slices,
                       bool isTopCap)
{
    if ( !isTopCap ) {
        for ( int i = slices - 1 ; i >= 0 ; --i )
        {
            if ( i != 0 ) {
                *indicesPtr++ = discCenterIndex;
                *indicesPtr++ = discCenterIndex + i + 1;
                *indicesPtr++ = discCenterIndex + i;
            } else {
                *indicesPtr++ = discCenterIndex;
                *indicesPtr++ = discCenterIndex + i + 1;
                *indicesPtr++ = discCenterIndex + slices;
            }
        }
    } else {
        for ( int i = 0 ; i < slices; ++i )
        {
            if ( i != slices - 1 ) {
                *indicesPtr++ = discCenterIndex;
                *indicesPtr++ = discCenterIndex + i + 1;
                *indicesPtr++ = discCenterIndex + i + 2;
            } else {
                *indicesPtr++ = discCenterIndex;
                *indicesPtr++ = discCenterIndex + i + 1;
                *indicesPtr++ = discCenterIndex + 1;
            }
        }
    }
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 191, as _ZN10Qt3DExtras20QConeGeometryPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QConeGeometryPrivate::QConeGeometryPrivate()
    : QGeometryPrivate()
    , m_hasTopEndcap(true)
    , m_hasBottomEndcap(true)
    , m_rings(16)
    , m_slices(16)
    , m_topRadius(0.0f)
    , m_bottomRadius(1.0f)
    , m_length(1.0f)
    , m_positionAttribute(nullptr)
    , m_normalAttribute(nullptr)
    , m_texCoordAttribute(nullptr)
    , m_indexAttribute(nullptr)
    , m_positionBuffer(nullptr)
    , m_vertexBuffer(nullptr)
    , m_indexBuffer(nullptr)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 210, as _ZN10Qt3DExtras20QConeGeometryPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QConeGeometryPrivate::init()
{
    Q_Q(QConeGeometry);
    m_positionAttribute = new QAttribute(q);
    m_normalAttribute = new QAttribute(q);
    m_texCoordAttribute = new QAttribute(q);
    m_indexAttribute = new QAttribute(q);
    m_vertexBuffer = new Qt3DCore::QBuffer(q);
    m_indexBuffer = new Qt3DCore::QBuffer(q);

    // vec3 pos, vec2 tex, vec3 normal
    const quint32 elementSize = 3 + 2 + 3;
    const quint32 stride = elementSize * sizeof(float);
    const int faces = faceCount(m_slices, m_rings, (m_hasTopEndcap + m_hasBottomEndcap));
    const int nVerts = vertexCount(m_slices, m_rings, (m_hasTopEndcap + m_hasBottomEndcap));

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

    m_indexAttribute->setAttributeType(QAttribute::IndexAttribute);
    m_indexAttribute->setVertexBaseType(QAttribute::UnsignedShort);
    m_indexAttribute->setBuffer(m_indexBuffer);

    m_indexAttribute->setCount(faces * 3);

    m_vertexBuffer->setData(generateVertexData());
    m_indexBuffer->setData(generateIndexData());

    q->addAttribute(m_positionAttribute);
    q->addAttribute(m_texCoordAttribute);
    q->addAttribute(m_normalAttribute);
    q->addAttribute(m_indexAttribute);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 267, as _ZNK10Qt3DExtras20QConeGeometryPrivate18generateVertexDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QConeGeometryPrivate::generateVertexData() const
{
    const int verticesCount =
        vertexCount(m_slices, m_rings, (m_hasTopEndcap + m_hasBottomEndcap));

    // vec3 pos, vec2 texCoord, vec3 normal
    const quint32 vertexSize = (3 + 2 + 3) * sizeof(float);

    QByteArray verticesData;
    verticesData.resize(vertexSize * verticesCount);
    float *verticesPtr = reinterpret_cast<float*>(verticesData.data());

    createSidesVertices(verticesPtr, m_rings, m_slices, m_topRadius, m_bottomRadius, m_length);
    if ( m_hasTopEndcap )
        createDiscVertices(verticesPtr, m_slices, m_topRadius, m_bottomRadius, m_length, m_length * 0.5f);
    if ( m_hasBottomEndcap )
        createDiscVertices(verticesPtr, m_slices, m_topRadius, m_bottomRadius, m_length, -m_length * 0.5f);

    return verticesData;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qconegeometry.cpp, line 288, as _ZNK10Qt3DExtras20QConeGeometryPrivate17generateIndexDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QConeGeometryPrivate::generateIndexData() const
{
    const int facesCount = faceCount(m_slices, m_rings, (m_hasTopEndcap + m_hasBottomEndcap));

    const int indicesCount = facesCount * 3;
    const int indexSize = sizeof(quint16);
    Q_ASSERT(indicesCount < 65536);

    QByteArray indicesBytes;
    indicesBytes.resize(indicesCount * indexSize);
    quint16 *indicesPtr = reinterpret_cast<quint16*>(indicesBytes.data());

    createSidesIndices(indicesPtr, m_rings, m_slices);
    if ( m_hasTopEndcap )
        createDiscIndices(indicesPtr, m_rings * (m_slices + 1) + m_slices + 2, m_slices, true);
    if ( m_hasBottomEndcap )
        createDiscIndices(indicesPtr, m_rings * (m_slices + 1), m_slices, false);

    return indicesBytes;
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QConeGeometryPrivate that Python can take functions over in. Every Qt3DExtras::QConeGeometryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QConeGeometryPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QConeGeometryPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QConeGeometryPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QConeGeometryPrivate : public Qt3DExtras::QConeGeometryPrivate {
public:
  using Qt3DExtras::QConeGeometryPrivate::QConeGeometryPrivate;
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
      CuteQt3DExtras_QConeGeometryPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QConeGeometryPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryPrivate::setScene(scene);
  }

  //  void Qt3DCore::QGeometryPrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QConeGeometryPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QConeGeometryPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QConeGeometryPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QConeGeometryPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QConeGeometryPrivate::QConeGeometryPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QConeGeometryPrivate *ritual_ZN10Qt3DExtras20QConeGeometryPrivateC1Ev() {
  return new CuteQt3DExtras_QConeGeometryPrivate();
}

//  QConeGeometry *Qt3DExtras::QConeGeometryPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QConeGeometry *ritual_ZN10Qt3DExtras20QConeGeometryPrivate6q_funcEv(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->q_func();
}

//  const QConeGeometry *Qt3DExtras::QConeGeometryPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QConeGeometry *ritual_ZNK10Qt3DExtras20QConeGeometryPrivate6q_funcEv(
    const Qt3DExtras::QConeGeometryPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QConeGeometryPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QConeGeometryPrivate(
    Qt3DExtras::QConeGeometryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QConeGeometryPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      Qt3DExtras::QConeGeometryPrivate::m_hasTopEndcap
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras20QConeGeometryPrivate14m_hasTopEndcap(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_hasTopEndcap;
}

//  writes the data member bool
//      Qt3DExtras::QConeGeometryPrivate::m_hasTopEndcap
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate14m_hasTopEndcap(
    Qt3DExtras::QConeGeometryPrivate *self,
    bool value) {
  self->m_hasTopEndcap = value;
}

//  reads the data member bool
//      Qt3DExtras::QConeGeometryPrivate::m_hasBottomEndcap
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras20QConeGeometryPrivate17m_hasBottomEndcap(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_hasBottomEndcap;
}

//  writes the data member bool
//      Qt3DExtras::QConeGeometryPrivate::m_hasBottomEndcap
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate17m_hasBottomEndcap(
    Qt3DExtras::QConeGeometryPrivate *self,
    bool value) {
  self->m_hasBottomEndcap = value;
}

//  reads the data member int Qt3DExtras::QConeGeometryPrivate::m_rings
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras20QConeGeometryPrivate7m_rings(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_rings;
}

//  writes the data member int Qt3DExtras::QConeGeometryPrivate::m_rings
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate7m_rings(
    Qt3DExtras::QConeGeometryPrivate *self,
    int value) {
  self->m_rings = value;
}

//  reads the data member int Qt3DExtras::QConeGeometryPrivate::m_slices
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras20QConeGeometryPrivate8m_slices(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_slices;
}

//  writes the data member int Qt3DExtras::QConeGeometryPrivate::m_slices
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate8m_slices(
    Qt3DExtras::QConeGeometryPrivate *self,
    int value) {
  self->m_slices = value;
}

//  reads the data member float Qt3DExtras::QConeGeometryPrivate::m_topRadius
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras20QConeGeometryPrivate11m_topRadius(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_topRadius;
}

//  writes the data member float
//      Qt3DExtras::QConeGeometryPrivate::m_topRadius
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate11m_topRadius(
    Qt3DExtras::QConeGeometryPrivate *self,
    float value) {
  self->m_topRadius = value;
}

//  reads the data member float
//      Qt3DExtras::QConeGeometryPrivate::m_bottomRadius
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras20QConeGeometryPrivate14m_bottomRadius(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_bottomRadius;
}

//  writes the data member float
//      Qt3DExtras::QConeGeometryPrivate::m_bottomRadius
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate14m_bottomRadius(
    Qt3DExtras::QConeGeometryPrivate *self,
    float value) {
  self->m_bottomRadius = value;
}

//  reads the data member float Qt3DExtras::QConeGeometryPrivate::m_length
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras20QConeGeometryPrivate8m_length(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_length;
}

//  writes the data member float Qt3DExtras::QConeGeometryPrivate::m_length
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate8m_length(
    Qt3DExtras::QConeGeometryPrivate *self,
    float value) {
  self->m_length = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras20QConeGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_positionAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_positionAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras20QConeGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_normalAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_normalAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras20QConeGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_texCoordAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_texCoordAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras20QConeGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_indexAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QConeGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_indexAttribute = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QConeGeometryPrivate::m_positionBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras20QConeGeometryPrivate16m_positionBuffer(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_positionBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QConeGeometryPrivate::m_positionBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate16m_positionBuffer(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_positionBuffer = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QConeGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras20QConeGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_vertexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QConeGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_vertexBuffer = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QConeGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras20QConeGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QConeGeometryPrivate *self) {
  return self->m_indexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QConeGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QConeGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QConeGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_indexBuffer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>

//  void Qt3DExtras::QConeGeometryPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QConeGeometryPrivate4initEv(
    Qt3DExtras::QConeGeometryPrivate *self) {
  self->init();
}

//  QByteArray Qt3DExtras::QConeGeometryPrivate::generateVertexData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DExtras20QConeGeometryPrivate18generateVertexDataEv(
    const Qt3DExtras::QConeGeometryPrivate *self) {
  return new QByteArray(self->generateVertexData());
}

//  QByteArray Qt3DExtras::QConeGeometryPrivate::generateIndexData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DExtras20QConeGeometryPrivate17generateIndexDataEv(
    const Qt3DExtras::QConeGeometryPrivate *self) {
  return new QByteArray(self->generateIndexData());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QConeGeometryPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QConeGeometryPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QConeGeometryPrivate>());
}
