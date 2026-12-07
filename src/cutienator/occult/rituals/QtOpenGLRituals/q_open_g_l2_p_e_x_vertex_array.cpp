//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopengl2pexvertexarray_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand, rituals for functions the
//  generator leaves out: 1. Kept as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopengl2pexvertexarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopengl2pexvertexarray_p.h>
#include <QtGui/private/qbezier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/opengl/qopengl2pexvertexarray.cpp, line 51, as _ZN22QOpenGL2PEXVertexArray7addPathERK11QVectorPathfb
inline void QOpenGL2PEXVertexArray::addPath(const QVectorPath &path, GLfloat curveInverseScale, bool outline)
{
    const QPointF* const points = reinterpret_cast<const QPointF*>(path.points());
    const QPainterPath::ElementType* const elements = path.elements();

    if (boundingRectDirty) {
        minX = maxX = points[0].x();
        minY = maxY = points[0].y();
        boundingRectDirty = false;
    }

    if (!outline && !path.isConvex())
        addCentroid(path, 0);

    int lastMoveTo = vertexArray.size();
    vertexArray.add(points[0]); // The first element is always a moveTo

    do {
        if (!elements) {
//             qDebug("QVectorPath has no elements");
            // If the path has a null elements pointer, the elements implicitly
            // start with a moveTo (already added) and continue with lineTos:
            for (int i=1; i<path.elementCount(); ++i)
                lineToArray(points[i].x(), points[i].y());

            break;
        }
//         qDebug("QVectorPath has element types");

        for (int i=1; i<path.elementCount(); ++i) {
            switch (elements[i]) {
            case QPainterPath::MoveToElement:
                if (!outline)
                    addClosingLine(lastMoveTo);
//                qDebug("element[%d] is a MoveToElement", i);
                vertexArrayStops.add(vertexArray.size());
                if (!outline) {
                    if (!path.isConvex()) addCentroid(path, i);
                    lastMoveTo = vertexArray.size();
                }
                lineToArray(points[i].x(), points[i].y()); // Add the moveTo as a new vertex
                break;
            case QPainterPath::LineToElement:
//                qDebug("element[%d] is a LineToElement", i);
                lineToArray(points[i].x(), points[i].y());
                break;
            case QPainterPath::CurveToElement: {
                QBezier b = QBezier::fromPoints(*(((const QPointF *) points) + i - 1),
                                                points[i],
                                                points[i+1],
                                                points[i+2]);
                QRectF bounds = b.bounds();
                // threshold based on same algorithm as in qtriangulatingstroker.cpp
                int threshold = qMin<float>(64, qMax(bounds.width(), bounds.height()) * 3.14f / (curveInverseScale * 6));
                if (threshold < 3) threshold = 3;
                qreal one_over_threshold_minus_1 = qreal(1) / (threshold - 1);
                for (int t=0; t<threshold; ++t) {
                    QPointF pt = b.pointAt(t * one_over_threshold_minus_1);
                    lineToArray(pt.x(), pt.y());
                }
                i += 2;
                break; }
            default:
                break;
            }
        }
    } while (0);

    if (!outline)
        addClosingLine(lastMoveTo);
    vertexArrayStops.add(vertexArray.size());
}

//  from src/opengl/qopengl2pexvertexarray.cpp, line 11, as _ZN22QOpenGL2PEXVertexArray5clearEv
inline void QOpenGL2PEXVertexArray::clear()
{
    vertexArray.reset();
    vertexArrayStops.reset();
    boundingRectDirty = true;
}

//  from src/opengl/qopengl2pexvertexarray.cpp, line 19, as _ZNK22QOpenGL2PEXVertexArray12boundingRectEv
inline QOpenGLRect QOpenGL2PEXVertexArray::boundingRect() const
{
    if (boundingRectDirty)
        return QOpenGLRect(0.0, 0.0, 0.0, 0.0);
    else
        return QOpenGLRect(minX, minY, maxX, maxY);
}

//  from src/opengl/qopengl2pexvertexarray.cpp, line 124, as _ZN22QOpenGL2PEXVertexArray11lineToArrayEff
inline void QOpenGL2PEXVertexArray::lineToArray(const GLfloat x, const GLfloat y)
{
    vertexArray.add(QOpenGLPoint(x, y));

    if (x > maxX)
        maxX = x;
    else if (x < minX)
        minX = x;
    if (y > maxY)
        maxY = y;
    else if (y < minY)
        minY = y;
}

//  from src/opengl/qopengl2pexvertexarray.cpp, line 27, as _ZN22QOpenGL2PEXVertexArray14addClosingLineEi
inline void QOpenGL2PEXVertexArray::addClosingLine(int index)
{
    QPointF point(vertexArray.at(index));
    if (point != QPointF(vertexArray.last()))
        vertexArray.add(point);
}

//  from src/opengl/qopengl2pexvertexarray.cpp, line 34, as _ZN22QOpenGL2PEXVertexArray11addCentroidERK11QVectorPathi
inline void QOpenGL2PEXVertexArray::addCentroid(const QVectorPath &path, int subPathIndex)
{
    const QPointF *const points = reinterpret_cast<const QPointF *>(path.points());
    const QPainterPath::ElementType *const elements = path.elements();

    QPointF sum = points[subPathIndex];
    int count = 1;

    for (int i = subPathIndex + 1; i < path.elementCount() && (!elements || elements[i] != QPainterPath::MoveToElement); ++i) {
        sum += points[i];
        ++count;
    }

    const QPointF centroid = sum / qreal(count);
    vertexArray.add(centroid);
}
//  -----------------------------------------------------------------------

//  QOpenGL2PEXVertexArray::QOpenGL2PEXVertexArray()
extern "C" Q_DECL_EXPORT
QOpenGL2PEXVertexArray *ritual_ZN22QOpenGL2PEXVertexArrayC1Ev() {
  return new QOpenGL2PEXVertexArray();
}

//  void QOpenGL2PEXVertexArray::addRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray7addRectERK6QRectF(
    QOpenGL2PEXVertexArray *self,
    const QRectF *rect) {
  self->addRect(*rect);
}

//  void QOpenGL2PEXVertexArray::addQuad(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray7addQuadERK6QRectF(
    QOpenGL2PEXVertexArray *self,
    const QRectF *rect) {
  self->addQuad(*rect);
}

//  void QOpenGL2PEXVertexArray::addVertex(const GLfloat x, const GLfloat y)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray9addVertexEff(
    QOpenGL2PEXVertexArray *self,
    GLfloat x,
    GLfloat y) {
  self->addVertex(x, y);
}

//  void QOpenGL2PEXVertexArray::addPath(const QVectorPath &path, GLfloat
//      curveInverseScale, bool outline)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray7addPathERK11QVectorPathfb(
    QOpenGL2PEXVertexArray *self,
    const QVectorPath *path,
    GLfloat curveInverseScale,
    bool outline) {
  self->addPath(*path, curveInverseScale, outline);
}

//  void QOpenGL2PEXVertexArray::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray5clearEv(
    QOpenGL2PEXVertexArray *self) {
  self->clear();
}

//  QOpenGLPoint *QOpenGL2PEXVertexArray::data()
extern "C" Q_DECL_EXPORT
QOpenGLPoint *ritual_ZN22QOpenGL2PEXVertexArray4dataEv(
    QOpenGL2PEXVertexArray *self) {
  return self->data();
}

//  int QOpenGL2PEXVertexArray::stopCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QOpenGL2PEXVertexArray9stopCountEv(
    const QOpenGL2PEXVertexArray *self) {
  return self->stopCount();
}

//  QOpenGLRect QOpenGL2PEXVertexArray::boundingRect() const
extern "C" Q_DECL_EXPORT
QOpenGLRect *ritual_ZNK22QOpenGL2PEXVertexArray12boundingRectEv(
    const QOpenGL2PEXVertexArray *self) {
  return new QOpenGLRect(self->boundingRect());
}

//  int QOpenGL2PEXVertexArray::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QOpenGL2PEXVertexArray11vertexCountEv(
    const QOpenGL2PEXVertexArray *self) {
  return self->vertexCount();
}

//  void QOpenGL2PEXVertexArray::lineToArray(const GLfloat x, const GLfloat
//      y)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray11lineToArrayEff(
    QOpenGL2PEXVertexArray *self,
    GLfloat x,
    GLfloat y) {
  self->lineToArray(x, y);
}

//  void QOpenGL2PEXVertexArray::addClosingLine(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray14addClosingLineEi(
    QOpenGL2PEXVertexArray *self,
    int index) {
  self->addClosingLine(index);
}

//  void QOpenGL2PEXVertexArray::addCentroid(const QVectorPath &path, int
//      subPathIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGL2PEXVertexArray11addCentroidERK11QVectorPathi(
    QOpenGL2PEXVertexArray *self,
    const QVectorPath *path,
    int subPathIndex) {
  self->addCentroid(*path, subPathIndex);
}

//  int *QOpenGL2PEXVertexArray::stops() const
extern "C" Q_DECL_EXPORT
int *ritual_ZNK22QOpenGL2PEXVertexArray5stopsEv(
    const QOpenGL2PEXVertexArray *self) {
  return self->stops();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member GLfloat QOpenGL2PEXVertexArray::maxX
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_22QOpenGL2PEXVertexArray4maxX(
    QOpenGL2PEXVertexArray *self) {
  return self->maxX;
}

//  writes the data member GLfloat QOpenGL2PEXVertexArray::maxX
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpenGL2PEXVertexArray4maxX(
    QOpenGL2PEXVertexArray *self,
    GLfloat value) {
  self->maxX = value;
}

//  reads the data member GLfloat QOpenGL2PEXVertexArray::maxY
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_22QOpenGL2PEXVertexArray4maxY(
    QOpenGL2PEXVertexArray *self) {
  return self->maxY;
}

//  writes the data member GLfloat QOpenGL2PEXVertexArray::maxY
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpenGL2PEXVertexArray4maxY(
    QOpenGL2PEXVertexArray *self,
    GLfloat value) {
  self->maxY = value;
}

//  reads the data member GLfloat QOpenGL2PEXVertexArray::minX
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_22QOpenGL2PEXVertexArray4minX(
    QOpenGL2PEXVertexArray *self) {
  return self->minX;
}

//  writes the data member GLfloat QOpenGL2PEXVertexArray::minX
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpenGL2PEXVertexArray4minX(
    QOpenGL2PEXVertexArray *self,
    GLfloat value) {
  self->minX = value;
}

//  reads the data member GLfloat QOpenGL2PEXVertexArray::minY
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_22QOpenGL2PEXVertexArray4minY(
    QOpenGL2PEXVertexArray *self) {
  return self->minY;
}

//  writes the data member GLfloat QOpenGL2PEXVertexArray::minY
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpenGL2PEXVertexArray4minY(
    QOpenGL2PEXVertexArray *self,
    GLfloat value) {
  self->minY = value;
}

//  reads the data member bool QOpenGL2PEXVertexArray::boundingRectDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_22QOpenGL2PEXVertexArray17boundingRectDirty(
    QOpenGL2PEXVertexArray *self) {
  return self->boundingRectDirty;
}

//  writes the data member bool QOpenGL2PEXVertexArray::boundingRectDirty
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpenGL2PEXVertexArray17boundingRectDirty(
    QOpenGL2PEXVertexArray *self,
    bool value) {
  self->boundingRectDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGL2PEXVertexArray, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGL2PEXVertexArray() {
  return new QMetaType(QMetaType::fromType<QOpenGL2PEXVertexArray>());
}
