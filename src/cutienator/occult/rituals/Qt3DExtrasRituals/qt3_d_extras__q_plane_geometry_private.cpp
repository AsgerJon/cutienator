//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qplanegeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qplanegeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qplanegeometry.h>
#include <Qt3DExtras/private/qplanegeometry_p.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qbuffer.h>
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/geometries/qplanegeometry.cpp, line 21, as local:qplanegeometry.cpp:createPlaneVertexData
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline QByteArray createPlaneVertexData(float w, float h, const QSize &resolution, bool mirrored)
{
    Q_ASSERT(w > 0.0f);
    Q_ASSERT(h > 0.0f);
    Q_ASSERT(resolution.width() >= 2);
    Q_ASSERT(resolution.height() >= 2);

    const int nVerts = resolution.width() * resolution.height();

    // Populate a buffer with the interleaved per-vertex data with
    // vec3 pos, vec2 texCoord, vec3 normal, vec4 tangent
    const quint32 elementSize = 3 + 2 + 3 + 4;
    const quint32 stride = elementSize * sizeof(float);
    QByteArray bufferBytes;
    bufferBytes.resize(stride * nVerts);
    float* fptr = reinterpret_cast<float*>(bufferBytes.data());

    const float x0 = -w / 2.0f;
    const float z0 = -h / 2.0f;
    const float dx = w / (resolution.width() - 1);
    const float dz = h / (resolution.height() - 1);
    const float du = 1.0 / (resolution.width() - 1);
    const float dv = 1.0 / (resolution.height() - 1);

    // Iterate over z
    for (int j = 0; j < resolution.height(); ++j) {
        const float z = z0 + static_cast<float>(j) * dz;
        const float v = static_cast<float>(j) * dv;

        // Iterate over x
        for (int i = 0; i < resolution.width(); ++i) {
            const float x = x0 + static_cast<float>(i) * dx;
            const float u = static_cast<float>(i) * du;

            // position
            *fptr++ = x;
            *fptr++ = 0.0;
            *fptr++ = z;

            // texture coordinates
            *fptr++ = u;
            *fptr++ = mirrored ? 1.0f - v : v;

            // normal
            *fptr++ = 0.0f;
            *fptr++ = 1.0f;
            *fptr++ = 0.0f;

            // tangent
            *fptr++ = 1.0f;
            *fptr++ = 0.0f;
            *fptr++ = 0.0f;
            *fptr++ = 1.0f;
        }
    }

    return bufferBytes;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qplanegeometry.cpp, line 80, as local:qplanegeometry.cpp:createPlaneIndexData
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline QByteArray createPlaneIndexData(const QSize &resolution)
{
    // Create the index data. 2 triangles per rectangular face
    const int faces = 2 * (resolution.width() - 1) * (resolution.height() - 1);
    const qsizetype indices = 3 * faces;
    Q_ASSERT(indices < std::numeric_limits<quint16>::max());
    QByteArray indexBytes;
    indexBytes.resize(indices * sizeof(quint16));
    quint16* indexPtr = reinterpret_cast<quint16*>(indexBytes.data());

    // Iterate over z
    for (int j = 0; j < resolution.height() - 1; ++j) {
        const int rowStartIndex = j * resolution.width();
        const int nextRowStartIndex = (j + 1) * resolution.width();

        // Iterate over x
        for (int i = 0; i < resolution.width() - 1; ++i) {
            // Split quad into two triangles
            *indexPtr++ = rowStartIndex + i;
            *indexPtr++ = nextRowStartIndex + i;
            *indexPtr++ = rowStartIndex + i + 1;

            *indexPtr++ = nextRowStartIndex + i;
            *indexPtr++ = nextRowStartIndex + i + 1;
            *indexPtr++ = rowStartIndex + i + 1;
        }
    }

    return indexBytes;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qplanegeometry.cpp, line 389, as _ZN10Qt3DExtras21QPlaneGeometryPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QPlaneGeometryPrivate::QPlaneGeometryPrivate()
    : QGeometryPrivate()
    , m_width(1.0f)
    , m_height(1.0f)
    , m_meshResolution(QSize(2, 2))
    , m_mirrored(false)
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

//  from ../qt3d/src/extras/geometries/qplanegeometry.cpp, line 405, as _ZN10Qt3DExtras21QPlaneGeometryPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QPlaneGeometryPrivate::init()
{
    Q_Q(QPlaneGeometry);
    m_positionAttribute = new QAttribute(q);
    m_normalAttribute = new QAttribute(q);
    m_texCoordAttribute = new QAttribute(q);
    m_tangentAttribute = new QAttribute(q);
    m_indexAttribute = new QAttribute(q);
    m_vertexBuffer = new Qt3DCore::QBuffer(q);
    m_indexBuffer = new Qt3DCore::QBuffer(q);

    const int nVerts = m_meshResolution.width() * m_meshResolution.height();
    const int stride = (3 + 2 + 3 + 4) * sizeof(float);
    const int faces = 2 * (m_meshResolution.width() - 1) * (m_meshResolution.height() - 1);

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

    // Each primitive has 3 vertives
    m_indexAttribute->setCount(faces * 3);

    m_vertexBuffer->setData(generateVertexData());
    m_indexBuffer->setData(generateIndexData());

    q->addAttribute(m_positionAttribute);
    q->addAttribute(m_texCoordAttribute);
    q->addAttribute(m_normalAttribute);
    q->addAttribute(m_tangentAttribute);
    q->addAttribute(m_indexAttribute);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qplanegeometry.cpp, line 472, as _ZNK10Qt3DExtras21QPlaneGeometryPrivate18generateVertexDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QPlaneGeometryPrivate::generateVertexData() const
{
    return createPlaneVertexData(m_width, m_height, m_meshResolution, m_mirrored);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qplanegeometry.cpp, line 477, as _ZNK10Qt3DExtras21QPlaneGeometryPrivate17generateIndexDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QPlaneGeometryPrivate::generateIndexData() const
{
    return createPlaneIndexData(m_meshResolution);
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QPlaneGeometryPrivate that Python can take functions over in. Every Qt3DExtras::QPlaneGeometryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QPlaneGeometryPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QPlaneGeometryPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QPlaneGeometryPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QPlaneGeometryPrivate : public Qt3DExtras::QPlaneGeometryPrivate {
public:
  using Qt3DExtras::QPlaneGeometryPrivate::QPlaneGeometryPrivate;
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
      CuteQt3DExtras_QPlaneGeometryPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QPlaneGeometryPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryPrivate::setScene(scene);
  }

  //  void Qt3DCore::QGeometryPrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QPlaneGeometryPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QPlaneGeometryPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QPlaneGeometryPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QPlaneGeometryPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QPlaneGeometryPrivate::QPlaneGeometryPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QPlaneGeometryPrivate *ritual_ZN10Qt3DExtras21QPlaneGeometryPrivateC1Ev() {
  return new CuteQt3DExtras_QPlaneGeometryPrivate();
}

//  void Qt3DExtras::QPlaneGeometryPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QPlaneGeometryPrivate4initEv(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  self->init();
}

//  QPlaneGeometry *Qt3DExtras::QPlaneGeometryPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QPlaneGeometry *ritual_ZN10Qt3DExtras21QPlaneGeometryPrivate6q_funcEv(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->q_func();
}

//  const QPlaneGeometry *Qt3DExtras::QPlaneGeometryPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QPlaneGeometry *ritual_ZNK10Qt3DExtras21QPlaneGeometryPrivate6q_funcEv(
    const Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->q_func();
}

//  QByteArray Qt3DExtras::QPlaneGeometryPrivate::generateVertexData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DExtras21QPlaneGeometryPrivate18generateVertexDataEv(
    const Qt3DExtras::QPlaneGeometryPrivate *self) {
  return new QByteArray(self->generateVertexData());
}

//  QByteArray Qt3DExtras::QPlaneGeometryPrivate::generateIndexData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DExtras21QPlaneGeometryPrivate17generateIndexDataEv(
    const Qt3DExtras::QPlaneGeometryPrivate *self) {
  return new QByteArray(self->generateIndexData());
}

//  a Python function taken by a CuteQt3DExtras_QPlaneGeometryPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QPlaneGeometryPrivate(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QPlaneGeometryPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  reads the data member float Qt3DExtras::QPlaneGeometryPrivate::m_width
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras21QPlaneGeometryPrivate7m_width(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_width;
}

//  writes the data member float Qt3DExtras::QPlaneGeometryPrivate::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate7m_width(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    float value) {
  self->m_width = value;
}

//  reads the data member float Qt3DExtras::QPlaneGeometryPrivate::m_height
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras21QPlaneGeometryPrivate8m_height(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_height;
}

//  writes the data member float Qt3DExtras::QPlaneGeometryPrivate::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate8m_height(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    float value) {
  self->m_height = value;
}

//  reads the data member QSize
//      Qt3DExtras::QPlaneGeometryPrivate::m_meshResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate16m_meshResolution(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return &self->m_meshResolution;
}

//  writes the data member QSize
//      Qt3DExtras::QPlaneGeometryPrivate::m_meshResolution
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate16m_meshResolution(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    const QSize *value) {
  self->m_meshResolution = *value;
}

//  reads the data member bool Qt3DExtras::QPlaneGeometryPrivate::m_mirrored
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras21QPlaneGeometryPrivate10m_mirrored(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_mirrored;
}

//  writes the data member bool Qt3DExtras::QPlaneGeometryPrivate::m_mirrored
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate10m_mirrored(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    bool value) {
  self->m_mirrored = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_positionAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_positionAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_normalAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_normalAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_texCoordAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_texCoordAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_tangentAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate18m_tangentAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_tangentAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_tangentAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate18m_tangentAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_tangentAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_indexAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QPlaneGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_indexAttribute = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QPlaneGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_vertexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QPlaneGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_vertexBuffer = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QPlaneGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras21QPlaneGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QPlaneGeometryPrivate *self) {
  return self->m_indexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QPlaneGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QPlaneGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QPlaneGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_indexBuffer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QPlaneGeometryPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QPlaneGeometryPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QPlaneGeometryPrivate>());
}
