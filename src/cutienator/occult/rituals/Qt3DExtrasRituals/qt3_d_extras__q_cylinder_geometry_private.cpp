//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qcylindergeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/6.12.0/Qt3DExtras/private/qcylindergeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qcylindergeometry.h>
#include <Qt3DExtras/private/qcylindergeometry_p.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qattribute.h>
#include <QtGui/QVector3D>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 27, as local:qcylindergeometry.cpp:faceCount
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline int faceCount(int slices, int rings)
{
    return (slices * 2) * (rings - 1) // two tris per side, for each pair of adjacent rings
            + slices * 2; // two caps
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 33, as local:qcylindergeometry.cpp:vertexCount
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline int vertexCount(int slices, int rings)
{
    return (slices + 1) * rings + 2 * (slices + 1) + 2;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 38, as local:qcylindergeometry.cpp:createSidesVertices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createSidesVertices(float *&verticesPtr,
                         int rings,
                         int slices,
                         double radius,
                         double length)
{
    const float dY = length / static_cast<float>(rings - 1);
    const float dTheta = (M_PI * 2) / static_cast<float>(slices);

    for (int ring = 0; ring < rings; ++ring) {
        const float y = -length / 2.0f + static_cast<float>(ring) * dY;

        for (int slice = 0; slice <= slices; ++slice) {
            const float theta = static_cast<float>(slice) * dTheta;
            const float ct = qCos(theta);
            const float st = qSin(theta);

            *verticesPtr++ = radius * ct;
            *verticesPtr++ = y;
            *verticesPtr++ = radius * st;

            *verticesPtr++ = (y + length / 2.0) / length;
            *verticesPtr++ = theta / (M_PI * 2);

            QVector3D n(ct, 0.0f, st);
            n.normalize();
            *verticesPtr++ = n.x();
            *verticesPtr++ = n.y();
            *verticesPtr++ = n.z();
        }
    }
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 71, as local:qcylindergeometry.cpp:createSidesIndices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createSidesIndices(quint16 *&indicesPtr, int rings, int slices)
{
    for (int ring = 0; ring < rings - 1; ++ring) {
        const int ringIndexStart = ring * (slices + 1);
        const int nextRingIndexStart = (ring + 1) * (slices + 1);

        for (int slice = 0; slice < slices; ++slice) {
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

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 90, as local:qcylindergeometry.cpp:createDiscVertices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createDiscVertices(float *&verticesPtr,
                        int slices,
                        double radius,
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

    for (int slice = 0; slice <= slices; ++slice) {
        const float theta = static_cast<float>(slice) * dTheta;
        const float ct = qCos(theta);
        const float st = qSin(theta);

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

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 127, as local:qcylindergeometry.cpp:createDiscIndices
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline void createDiscIndices(quint16 *&indicesPtr,
                       int discCenterIndex,
                       int slices,
                       double yPosition)
{
    const double yNormal = (yPosition < 0.0f) ? -1.0f : 1.0f;

    for (int slice = 0; slice < slices; ++slice) {
        const int nextSlice = slice + 1;

        *indicesPtr++ = discCenterIndex;
        *indicesPtr++ = (discCenterIndex + 1 + nextSlice);
        *indicesPtr++ = (discCenterIndex + 1 + slice);

        if (yNormal < 0.0f)
            qSwap(*(indicesPtr -1), *(indicesPtr - 2));
    }
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/geometries/qcylindergeometry.cpp, line 148, as _ZN10Qt3DExtras24QCylinderGeometryPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QCylinderGeometryPrivate::QCylinderGeometryPrivate()
    : QGeometryPrivate()
    , m_rings(16)
    , m_slices(16)
    , m_radius(1.0f)
    , m_length(1.0f)
    , m_positionAttribute(nullptr)
    , m_normalAttribute(nullptr)
    , m_texCoordAttribute(nullptr)
    , m_indexAttribute(nullptr)
    , m_vertexBuffer(nullptr)
    , m_indexBuffer(nullptr)
{
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QCylinderGeometryPrivate that Python can take functions over in. Every Qt3DExtras::QCylinderGeometryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QCylinderGeometryPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QCylinderGeometryPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QCylinderGeometryPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QCylinderGeometryPrivate : public Qt3DExtras::QCylinderGeometryPrivate {
public:
  using Qt3DExtras::QCylinderGeometryPrivate::QCylinderGeometryPrivate;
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
      CuteQt3DExtras_QCylinderGeometryPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QCylinderGeometryPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryPrivate::setScene(scene);
  }

  //  void Qt3DCore::QGeometryPrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QCylinderGeometryPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QCylinderGeometryPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QCylinderGeometryPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QCylinderGeometryPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QCylinderGeometryPrivate::QCylinderGeometryPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QCylinderGeometryPrivate *ritual_ZN10Qt3DExtras24QCylinderGeometryPrivateC1Ev() {
  return new CuteQt3DExtras_QCylinderGeometryPrivate();
}

//  QCylinderGeometry *Qt3DExtras::QCylinderGeometryPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QCylinderGeometry *ritual_ZN10Qt3DExtras24QCylinderGeometryPrivate6q_funcEv(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->q_func();
}

//  const QCylinderGeometry *Qt3DExtras::QCylinderGeometryPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QCylinderGeometry *ritual_ZNK10Qt3DExtras24QCylinderGeometryPrivate6q_funcEv(
    const Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QCylinderGeometryPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QCylinderGeometryPrivate(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QCylinderGeometryPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int Qt3DExtras::QCylinderGeometryPrivate::m_rings
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras24QCylinderGeometryPrivate7m_rings(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_rings;
}

//  writes the data member int Qt3DExtras::QCylinderGeometryPrivate::m_rings
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate7m_rings(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    int value) {
  self->m_rings = value;
}

//  reads the data member int Qt3DExtras::QCylinderGeometryPrivate::m_slices
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras24QCylinderGeometryPrivate8m_slices(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_slices;
}

//  writes the data member int Qt3DExtras::QCylinderGeometryPrivate::m_slices
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate8m_slices(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    int value) {
  self->m_slices = value;
}

//  reads the data member float
//      Qt3DExtras::QCylinderGeometryPrivate::m_radius
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras24QCylinderGeometryPrivate8m_radius(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_radius;
}

//  writes the data member float
//      Qt3DExtras::QCylinderGeometryPrivate::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate8m_radius(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    float value) {
  self->m_radius = value;
}

//  reads the data member float
//      Qt3DExtras::QCylinderGeometryPrivate::m_length
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras24QCylinderGeometryPrivate8m_length(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_length;
}

//  writes the data member float
//      Qt3DExtras::QCylinderGeometryPrivate::m_length
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate8m_length(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    float value) {
  self->m_length = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras24QCylinderGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_positionAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_positionAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras24QCylinderGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_normalAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_normalAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras24QCylinderGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_texCoordAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_texCoordAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate19m_texCoordAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_texCoordAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras24QCylinderGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_indexAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QCylinderGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_indexAttribute = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCylinderGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras24QCylinderGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_vertexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCylinderGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_vertexBuffer = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCylinderGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras24QCylinderGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QCylinderGeometryPrivate *self) {
  return self->m_indexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QCylinderGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QCylinderGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QCylinderGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_indexBuffer = value;
}
