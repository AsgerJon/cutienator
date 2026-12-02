//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qextrudedtextgeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/6.12.0/Qt3DExtras/private/qextrudedtextgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qextrudedtextgeometry.h>
#include <Qt3DExtras/private/qextrudedtextgeometry_p.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qattribute.h>
#include <QtGui/private/qtriangulator_p.h>
#include <QtCore/qmath.h>
#include <QtGui/QVector3D>
#include <QtGui/QTextLayout>
#include <QtCore/QTime>
#include <QtGui/QPainterPath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/3dtext/qextrudedtextgeometry.cpp, line 23, as local:qextrudedtextgeometry.cpp:IndexType
namespace Qt3DExtras {
namespace {
using IndexType = unsigned int;
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/3dtext/qextrudedtextgeometry.cpp, line 25, as local:qextrudedtextgeometry.cpp:TriangulationData
namespace Qt3DExtras {
namespace {
struct TriangulationData {
    struct Outline {
        int begin;
        int end;
    };

    std::vector<QVector3D> vertices;
    std::vector<IndexType> indices;
    std::vector<Outline> outlines;
    std::vector<IndexType> outlineIndices;
    bool inverted;
};
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/3dtext/qextrudedtextgeometry.cpp, line 116, as _ZN10Qt3DExtras28QExtrudedTextGeometryPrivate4initEv
namespace Qt3DExtras {
inline void QExtrudedTextGeometryPrivate::init()
{
    Q_Q(QExtrudedTextGeometry);
    m_positionAttribute = new Qt3DCore::QAttribute(q);
    m_normalAttribute = new Qt3DCore::QAttribute(q);
    m_indexAttribute = new Qt3DCore::QAttribute(q);
    m_vertexBuffer = new Qt3DCore::QBuffer(q);
    m_indexBuffer = new Qt3DCore::QBuffer(q);

    const quint32 elementSize = 3 + 3;
    const quint32 stride = elementSize * sizeof(float);

    m_positionAttribute->setName(Qt3DCore::QAttribute::defaultPositionAttributeName());
    m_positionAttribute->setVertexBaseType(Qt3DCore::QAttribute::Float);
    m_positionAttribute->setVertexSize(3);
    m_positionAttribute->setAttributeType(Qt3DCore::QAttribute::VertexAttribute);
    m_positionAttribute->setBuffer(m_vertexBuffer);
    m_positionAttribute->setByteStride(stride);
    m_positionAttribute->setByteOffset(0);
    m_positionAttribute->setCount(0);

    m_normalAttribute->setName(Qt3DCore::QAttribute::defaultNormalAttributeName());
    m_normalAttribute->setVertexBaseType(Qt3DCore::QAttribute::Float);
    m_normalAttribute->setVertexSize(3);
    m_normalAttribute->setAttributeType(Qt3DCore::QAttribute::VertexAttribute);
    m_normalAttribute->setBuffer(m_vertexBuffer);
    m_normalAttribute->setByteStride(stride);
    m_normalAttribute->setByteOffset(3 * sizeof(float));
    m_normalAttribute->setCount(0);

    m_indexAttribute->setAttributeType(Qt3DCore::QAttribute::IndexAttribute);
    m_indexAttribute->setVertexBaseType(Qt3DCore::QAttribute::UnsignedInt);
    m_indexAttribute->setBuffer(m_indexBuffer);
    m_indexAttribute->setCount(0);

    q->addAttribute(m_positionAttribute);
    q->addAttribute(m_normalAttribute);
    q->addAttribute(m_indexAttribute);

    update();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/3dtext/qextrudedtextgeometry.cpp, line 38, as local:qextrudedtextgeometry.cpp:triangulate
namespace Qt3DExtras {
namespace {
inline TriangulationData triangulate(const QString &text, const QFont &font)
{
    TriangulationData result;
    int beginOutline = 0;

    // Initialize path with text and extract polygons
    QPainterPath path;
    path.setFillRule(Qt::WindingFill);
    path.addText(0, 0, font, text);
    QList<QPolygonF> polygons = path.toSubpathPolygons(QTransform().scale(1., -1.));

    // maybe glyph has no geometry
    if (polygons.empty())
        return result;

    const size_t prevNumIndices = result.indices.size();

    // Reset path and add previously extracted polygons (which where spatially transformed)
    path = QPainterPath();
    path.setFillRule(Qt::WindingFill);
    for (QPolygonF &p : polygons)
        path.addPolygon(p);

    // Extract polylines out of the path, this allows us to retrieve indices for each glyph outline
    QPolylineSet polylines = qPolyline(path);
    std::vector<IndexType> tmpIndices;
    tmpIndices.resize(size_t(polylines.indices.size()));
    memcpy(tmpIndices.data(), polylines.indices.data(), size_t(polylines.indices.size()) * sizeof(IndexType));

    int lastIndex = 0;
    for (const IndexType idx : tmpIndices) {
        if (idx == std::numeric_limits<IndexType>::max()) {
            const int endOutline = lastIndex;
            result.outlines.push_back({beginOutline, endOutline});
            beginOutline = endOutline;
        } else {
            result.outlineIndices.push_back(idx);
            ++lastIndex;
        }
    }

    // Triangulate path
    const QTriangleSet triangles = qTriangulate(path);

    // Append new indices to result.indices buffer
    result.indices.resize(result.indices.size() + size_t(triangles.indices.size()));
    memcpy(&result.indices[prevNumIndices], triangles.indices.data(), size_t(triangles.indices.size()) * sizeof(IndexType));
    for (size_t i = prevNumIndices, m = result.indices.size(); i < m; ++i)
        result.indices[i] += IndexType(result.vertices.size());

    // Append new triangles to result.vertices
    result.vertices.reserve(size_t(triangles.vertices.size()) / 2);
    for (qsizetype i = 0, m = triangles.vertices.size(); i < m; i += 2)
        result.vertices.push_back(QVector3D(triangles.vertices[i] / font.pointSizeF(), triangles.vertices[i + 1] / font.pointSizeF(), 0.0f));

    return result;
}
}  // namespace
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QExtrudedTextGeometryPrivate that Python can take functions over in. Every Qt3DExtras::QExtrudedTextGeometryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QExtrudedTextGeometryPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DExtras_QExtrudedTextGeometryPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QExtrudedTextGeometryPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QExtrudedTextGeometryPrivate : public Qt3DExtras::QExtrudedTextGeometryPrivate {
public:
  using Qt3DExtras::QExtrudedTextGeometryPrivate::QExtrudedTextGeometryPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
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

  //  void Qt3DExtras::QExtrudedTextGeometryPrivate::update()
  void update() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QExtrudedTextGeometryPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QExtrudedTextGeometryPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DExtras::QExtrudedTextGeometryPrivate::update();
  }

  //  void Qt3DCore::QGeometryPrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QExtrudedTextGeometryPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QExtrudedTextGeometryPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryPrivate::setScene(scene);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DExtras_QExtrudedTextGeometryPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QExtrudedTextGeometryPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  void Qt3DExtras::QExtrudedTextGeometryPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras28QExtrudedTextGeometryPrivate4initEv(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QExtrudedTextGeometryPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras28QExtrudedTextGeometryPrivate6updateEv(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  self->update();
}

//  QExtrudedTextGeometry *Qt3DExtras::QExtrudedTextGeometryPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QExtrudedTextGeometry *ritual_ZN10Qt3DExtras28QExtrudedTextGeometryPrivate6q_funcEv(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->q_func();
}

//  const QExtrudedTextGeometry
//      *Qt3DExtras::QExtrudedTextGeometryPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QExtrudedTextGeometry *ritual_ZNK10Qt3DExtras28QExtrudedTextGeometryPrivate6q_funcEv(
    const Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QExtrudedTextGeometryPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QExtrudedTextGeometryPrivate(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QExtrudedTextGeometryPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qfont.h>

//  reads the data member QString
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_text(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return new QString(self->m_text);
}

//  writes the data member QString
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_text(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QFont
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_font(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return &self->m_font;
}

//  writes the data member QFont
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_font(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member float
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_depth
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate7m_depth(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_depth;
}

//  writes the data member float
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_depth
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate7m_depth(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    float value) {
  self->m_depth = value;
}

//  reads the data member float
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_edgeSplitAngle
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_edgeSplitAngle(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_edgeSplitAngle;
}

//  writes the data member float
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_edgeSplitAngle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_edgeSplitAngle(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    float value) {
  self->m_edgeSplitAngle = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_positionAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_positionAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate19m_positionAttribute(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_positionAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_normalAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_normalAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate17m_normalAttribute(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_normalAttribute = value;
}

//  reads the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_indexAttribute;
}

//  writes the data member Qt3DCore::QAttribute *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_indexAttribute(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    Qt3DCore::QAttribute *value) {
  self->m_indexAttribute = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_vertexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate14m_vertexBuffer(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_vertexBuffer = value;
}

//  reads the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self) {
  return self->m_indexBuffer;
}

//  writes the data member Qt3DCore::QBuffer *
//      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate13m_indexBuffer(
    Qt3DExtras::QExtrudedTextGeometryPrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_indexBuffer = value;
}
