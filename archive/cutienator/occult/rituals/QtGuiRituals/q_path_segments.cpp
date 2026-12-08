//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qline.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#include <QtGui/private/qbezier_p.h>
#include <QtGui/private/qdatabuffer_p.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/qmath.h>
#include <algorithm>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qpathclipper.cpp, line 33, as local:qpathclipper.cpp:fuzzyIsNull
static inline bool fuzzyIsNull(qreal d)
{
    if (sizeof(qreal) == sizeof(double))
        return qAbs(d) <= 1e-12;
    else
        return qAbs(d) <= 1e-5f;
}

//  from src/gui/painting/qpathclipper.cpp, line 41, as local:qpathclipper.cpp:comparePoints
static inline bool comparePoints(const QPointF &a, const QPointF &b)
{
    return fuzzyIsNull(a.x() - b.x())
           && fuzzyIsNull(a.y() - b.y());
}

//  from src/gui/painting/qpathclipper.cpp, line 559, as local:qpathclipper.cpp:QKdPointTree
class QKdPointTree
{
public:
    enum Traversal {
        TraverseBoth,
        TraverseLeft,
        TraverseRight,
        TraverseNone
    };

    struct Node {
        int point;
        int id;

        Node *left;
        Node *right;
    };

    QKdPointTree(const QPathSegments &segments)
        : m_segments(&segments)
        , m_nodes(m_segments->points())
        , m_id(0)
    {
        m_nodes.resize(m_segments->points());

        for (int i = 0; i < m_nodes.size(); ++i) {
            m_nodes.at(i).point = i;
            m_nodes.at(i).id = -1;
        }

        m_rootNode = build(0, m_nodes.size());
    }

    int build(int begin, int end, int depth = 0);

    Node *rootNode()
    {
        return &m_nodes.at(m_rootNode);
    }

    inline int nextId()
    {
        return m_id++;
    }

private:
    const QPathSegments *m_segments;
    QDataBuffer<Node> m_nodes;

    int m_rootNode;
    int m_id;
};

//  from src/gui/painting/qpathclipper.cpp, line 627, as local:qpathclipper.cpp:component
static inline qreal component(const QPointF &point, unsigned int i)
{
    Q_ASSERT(i < 2);
    const qreal components[] = { point.x(), point.y() };
    return components[i];
}

//  from src/gui/painting/qpathclipper.cpp, line 634, as local:qpathclipper.cpp:QKdPointTree::build
inline int QKdPointTree::build(int begin, int end, int depth)
{
    Q_ASSERT(end > begin);

    const qreal pivot = component(m_segments->pointAt(m_nodes.at(begin).point), depth & 1);

    int first = begin + 1;
    int last = end - 1;

    while (first <= last) {
        const qreal value = component(m_segments->pointAt(m_nodes.at(first).point), depth & 1);

        if (value < pivot)
            ++first;
        else {
            qSwap(m_nodes.at(first), m_nodes.at(last));
            --last;
        }
    }

    if (last != begin)
        qSwap(m_nodes.at(last), m_nodes.at(begin));

    if (last > begin)
        m_nodes.at(last).left = &m_nodes.at(build(begin, last, depth + 1));
    else
        m_nodes.at(last).left = nullptr;

    if (last + 1 < end)
        m_nodes.at(last).right = &m_nodes.at(build(last + 1, end, depth + 1));
    else
        m_nodes.at(last).right = nullptr;

    return last;
}

//  from src/gui/painting/qpathclipper.cpp, line 670, as local:qpathclipper.cpp:QKdPointFinder
class QKdPointFinder
{
public:
    QKdPointFinder(int point, const QPathSegments &segments, QKdPointTree &tree)
        : m_result(-1)
        , m_segments(&segments)
        , m_tree(&tree)
    {
        pointComponents[0] = segments.pointAt(point).x();
        pointComponents[1] = segments.pointAt(point).y();
    }

    inline QKdPointTree::Traversal operator()(QKdPointTree::Node &node, int depth)
    {
        if (m_result != -1)
            return QKdPointTree::TraverseNone;

        const QPointF &nodePoint = m_segments->pointAt(node.point);

        const qreal pivotComponents[] = { nodePoint.x(), nodePoint.y() };

        const qreal pivot = pivotComponents[depth & 1];
        const qreal value = pointComponents[depth & 1];

        if (fuzzyIsNull(pivot - value)) {
            const qreal pivot2 = pivotComponents[(depth + 1) & 1];
            const qreal value2 = pointComponents[(depth + 1) & 1];

            if (fuzzyIsNull(pivot2 - value2)) {
                if (node.id < 0)
                    node.id = m_tree->nextId();

                m_result = node.id;
                return QKdPointTree::TraverseNone;
            } else
                return QKdPointTree::TraverseBoth;
        } else if (value < pivot) {
            return QKdPointTree::TraverseLeft;
        } else {
            return QKdPointTree::TraverseRight;
        }
    }

    int result() const
    {
        return m_result;
    }

private:
    qreal pointComponents[2];
    int m_result;
    const QPathSegments *m_segments;
    QKdPointTree *m_tree;
};

//  from src/gui/painting/qpathclipper.cpp, line 856, as local:qpathclipper.cpp:isLine
static bool isLine(const QBezier &bezier)
{
    const bool equal_1_2 = comparePoints(bezier.pt1(), bezier.pt2());
    const bool equal_2_3 = comparePoints(bezier.pt2(), bezier.pt3());
    const bool equal_3_4 = comparePoints(bezier.pt3(), bezier.pt4());

    // point?
    if (equal_1_2 && equal_2_3 && equal_3_4)
        return true;

    if (comparePoints(bezier.pt1(), bezier.pt4()))
        return equal_1_2 || equal_3_4;

    return (equal_1_2 && equal_3_4) || (equal_1_2 && equal_2_3) || (equal_2_3 && equal_3_4);
}

//  from src/gui/painting/qpathclipper.cpp, line 872, as _ZN13QPathSegments7setPathERK12QPainterPath
inline void QPathSegments::setPath(const QPainterPath &path)
{
    m_points.reset();
    m_intersections.reset();
    m_segments.reset();

    m_pathId = 0;

    addPath(path);
}

//  from src/gui/painting/qpathclipper.cpp, line 883, as _ZN13QPathSegments7addPathERK12QPainterPath
inline void QPathSegments::addPath(const QPainterPath &path)
{
    int firstSegment = m_segments.size();

    bool hasMoveTo = false;
    int lastMoveTo = 0;
    int last = 0;
    for (int i = 0; i < path.elementCount(); ++i) {
        int current = m_points.size();

        QPointF currentPoint;
        if (path.elementAt(i).type == QPainterPath::CurveToElement)
            currentPoint = path.elementAt(i+2);
        else
            currentPoint = path.elementAt(i);

        if (i > 0 && comparePoints(m_points.at(lastMoveTo), currentPoint))
            current = lastMoveTo;
        else
            m_points << currentPoint;

        switch (path.elementAt(i).type) {
        case QPainterPath::MoveToElement:
            if (hasMoveTo && last != lastMoveTo && !comparePoints(m_points.at(last), m_points.at(lastMoveTo)))
                m_segments << Segment(m_pathId, last, lastMoveTo);
            hasMoveTo = true;
            last = lastMoveTo = current;
            break;
        case QPainterPath::LineToElement:
            m_segments << Segment(m_pathId, last, current);
            last = current;
            break;
        case QPainterPath::CurveToElement:
            {
                QBezier bezier = QBezier::fromPoints(m_points.at(last), path.elementAt(i), path.elementAt(i+1), path.elementAt(i+2));
                if (isLine(bezier)) {
                    m_segments << Segment(m_pathId, last, current);
                } else {
                    QRectF bounds = bezier.bounds();

                    // threshold based on similar algorithm as in qtriangulatingstroker.cpp
                    int threshold = qMin<float>(64, qMax(bounds.width(), bounds.height()) * (2 * qreal(3.14) / 6));

                    if (threshold < 3) threshold = 3;
                    qreal one_over_threshold_minus_1 = qreal(1) / (threshold - 1);

                    for (int t = 1; t < threshold - 1; ++t) {
                        currentPoint = bezier.pointAt(t * one_over_threshold_minus_1);

                        int index = m_points.size();
                        m_segments << Segment(m_pathId, last, index);
                        last = index;

                        m_points << currentPoint;
                    }

                    m_segments << Segment(m_pathId, last, current);
                }
            }
            last = current;
            i += 2;
            break;
        default:
            Q_ASSERT(false);
            break;
        }
    }

    if (hasMoveTo && last != lastMoveTo && !comparePoints(m_points.at(last), m_points.at(lastMoveTo)))
        m_segments << Segment(m_pathId, last, lastMoveTo);

    for (int i = firstSegment; i < m_segments.size(); ++i) {
        const QLineF line = lineAt(i);

        qreal x1 = line.p1().x();
        qreal y1 = line.p1().y();
        qreal x2 = line.p2().x();
        qreal y2 = line.p2().y();

        if (x2 < x1)
            qSwap(x1, x2);
        if (y2 < y1)
            qSwap(y1, y2);

        m_segments.at(i).bounds = QRectF(x1, y1, x2 - x1, y2 - y1);
    }

    ++m_pathId;
}
//  -----------------------------------------------------------------------

//  QPathSegments::QPathSegments(int reserve)
extern "C" Q_DECL_EXPORT
QPathSegments *ritual_ZN13QPathSegmentsC1Ei(int reserve) {
  return new QPathSegments(reserve);
}

//  int QPathSegments::intersections() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QPathSegments13intersectionsEv(const QPathSegments *self) {
  return self->intersections();
}

//  int QPathSegments::segments() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QPathSegments8segmentsEv(const QPathSegments *self) {
  return self->segments();
}

//  int QPathSegments::points() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QPathSegments6pointsEv(const QPathSegments *self) {
  return self->points();
}

//  const Segment &QPathSegments::segmentAt(int index) const
extern "C" Q_DECL_EXPORT
QPathSegments::Segment *ritual_ZNK13QPathSegments9segmentAtEi(
    const QPathSegments *self,
    int index) {
  return new QPathSegments::Segment(self->segmentAt(index));
}

//  const QLineF QPathSegments::lineAt(int index) const
extern "C" Q_DECL_EXPORT
QLineF *ritual_ZNK13QPathSegments6lineAtEi(
    const QPathSegments *self,
    int index) {
  return new QLineF(self->lineAt(index));
}

//  const QRectF &QPathSegments::elementBounds(int index) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QPathSegments13elementBoundsEi(
    const QPathSegments *self,
    int index) {
  return new QRectF(self->elementBounds(index));
}

//  int QPathSegments::pathId(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QPathSegments6pathIdEi(
    const QPathSegments *self,
    int index) {
  return self->pathId(index);
}

//  const QPointF &QPathSegments::pointAt(int vertex) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QPathSegments7pointAtEi(
    const QPathSegments *self,
    int vertex) {
  return new QPointF(self->pointAt(vertex));
}

//  int QPathSegments::addPoint(const QPointF &point)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QPathSegments8addPointERK7QPointF(
    QPathSegments *self,
    const QPointF *point) {
  return self->addPoint(*point);
}

//  const Intersection *QPathSegments::intersectionAt(int index) const
extern "C" Q_DECL_EXPORT
const QPathSegments::Intersection *ritual_ZNK13QPathSegments14intersectionAtEi(
    const QPathSegments *self,
    int index) {
  return self->intersectionAt(index);
}

//  void QPathSegments::addIntersection(int index, const Intersection
//      &intersection)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPathSegments15addIntersectionEiRKNS_12IntersectionE(
    QPathSegments *self,
    int index,
    const QPathSegments::Intersection *intersection) {
  self->addIntersection(index, *intersection);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QPathSegments::m_pathId
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments8m_pathId(QPathSegments *self) {
  return self->m_pathId;
}

//  writes the data member int QPathSegments::m_pathId
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments8m_pathId(QPathSegments *self, int value) {
  self->m_pathId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qpainterpath.h>

//  void QPathSegments::setPath(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPathSegments7setPathERK12QPainterPath(
    QPathSegments *self,
    const QPainterPath *path) {
  self->setPath(*path);
}

//  void QPathSegments::addPath(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPathSegments7addPathERK12QPainterPath(
    QPathSegments *self,
    const QPainterPath *path) {
  self->addPath(*path);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPathSegments, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPathSegments() {
  return new QMetaType(QMetaType::fromType<QPathSegments>());
}
