//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qoutlinemapper_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qoutlinemapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtGui/qpainterpath.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qoutlinemapper_p.h>
#include <QtGui/private/qbezier_p.h>
#include <QtCore/qmath.h>
#include <QtGui/private/qpainterpath_p.h>
#include <QtCore/qscopedvaluerollback.h>
#include <stdlib.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qoutlinemapper.cpp, line 16, as local:qoutlinemapper.cpp:qreal_to_fixed_26_6
#define qreal_to_fixed_26_6(f) (qRound(f * 64))

//  from src/gui/painting/qoutlinemapper.cpp, line 21, as local:qoutlinemapper.cpp:boundingRect
static const QRectF boundingRect(const QPointF *points, int pointCount)
{
    const QPointF *e = points;
    const QPointF *last = points + pointCount;
    qreal minx, maxx, miny, maxy;
    minx = maxx = e->x();
    miny = maxy = e->y();
    while (++e < last) {
        if (e->x() < minx)
            minx = e->x();
        else if (e->x() > maxx)
            maxx = e->x();
        if (e->y() < miny)
            miny = e->y();
        else if (e->y() > maxy)
            maxy = e->y();
    }
    return QRectF(QPointF(minx, miny), QPointF(maxx, maxy));
}

//  from src/gui/painting/qoutlinemapper.cpp, line 230, as _ZN14QOutlineMapper15convertElementsEPK7QPointFPKN12QPainterPath11ElementTypeEi
inline void QOutlineMapper::convertElements(const QPointF *elements,
                                       const QPainterPath::ElementType *types,
                                       int element_count)
{

    if (types) {
        // Translate into FT coords
        const QPointF *e = elements;
        for (int i=0; i<element_count; ++i) {
            switch (*types) {
            case QPainterPath::MoveToElement:
                {
                    QT_FT_Vector pt_fixed = { qreal_to_fixed_26_6(e->x()),
                                              qreal_to_fixed_26_6(e->y()) };
                    if (i != 0)
                        m_contours << m_points.size() - 1;
                    m_points << pt_fixed;
                    m_tags <<  QT_FT_CURVE_TAG_ON;
                }
                break;

            case QPainterPath::LineToElement:
                {
                    QT_FT_Vector pt_fixed = { qreal_to_fixed_26_6(e->x()),
                                              qreal_to_fixed_26_6(e->y()) };
                    m_points << pt_fixed;
                    m_tags << QT_FT_CURVE_TAG_ON;
                }
                break;

            case QPainterPath::CurveToElement:
                {
                    QT_FT_Vector cp1_fixed = { qreal_to_fixed_26_6(e->x()),
                                               qreal_to_fixed_26_6(e->y()) };
                    ++e;
                    QT_FT_Vector cp2_fixed = { qreal_to_fixed_26_6((e)->x()),
                                               qreal_to_fixed_26_6((e)->y()) };
                    ++e;
                    QT_FT_Vector ep_fixed = { qreal_to_fixed_26_6((e)->x()),
                                              qreal_to_fixed_26_6((e)->y()) };

                    m_points << cp1_fixed << cp2_fixed << ep_fixed;
                    m_tags << QT_FT_CURVE_TAG_CUBIC
                           << QT_FT_CURVE_TAG_CUBIC
                           << QT_FT_CURVE_TAG_ON;

                    types += 2;
                    i += 2;
                }
                break;
            default:
                break;
            }
            ++types;
            ++e;
        }
    } else {
        // Plain polygon...
        const QPointF *last = elements + element_count;
        const QPointF *e = elements;
        while (e < last) {
            QT_FT_Vector pt_fixed = { qreal_to_fixed_26_6(e->x()),
                                      qreal_to_fixed_26_6(e->y()) };
            m_points << pt_fixed;
            m_tags << QT_FT_CURVE_TAG_ON;
            ++e;
        }
    }

    // close the very last subpath
    m_contours << m_points.size() - 1;

    m_outline.n_contours = m_contours.size();
    m_outline.n_points = m_points.size();

    m_outline.points = m_points.data();
    m_outline.tags = m_tags.data();
    m_outline.contours = m_contours.data();

#ifdef QT_DEBUG_CONVERT
    printf("QOutlineMapper::endOutline\n");

    printf(" - contours: %d\n", m_outline.n_contours);
    for (int i=0; i<m_outline.n_contours; ++i) {
        printf("   - %d\n", m_outline.contours[i]);
    }

    printf(" - points: %d\n", m_outline.n_points);
    for (int i=0; i<m_outline.n_points; ++i) {
        printf("   - %d -- %.2f, %.2f, (%d, %d)\n", i,
               (double) (m_outline.points[i].x / 64.0),
               (double) (m_outline.points[i].y / 64.0),
               (int) m_outline.points[i].x, (int) m_outline.points[i].y);
    }
#endif
}

//  from src/gui/painting/qoutlinemapper.cpp, line 41, as _ZN14QOutlineMapper11setClipRectE5QRect
inline void QOutlineMapper::setClipRect(QRect clipRect)
{
    auto limitCoords = [](QRect r) {
        const QRect limitRect(QPoint(-QT_RASTER_COORD_LIMIT, -QT_RASTER_COORD_LIMIT),
                              QPoint(QT_RASTER_COORD_LIMIT, QT_RASTER_COORD_LIMIT));
        r &= limitRect;
        r.setWidth(qMin(r.width(), QT_RASTER_COORD_LIMIT));
        r.setHeight(qMin(r.height(), QT_RASTER_COORD_LIMIT));
        return r;
    };

    if (clipRect != m_clip_rect) {
        m_clip_rect = limitCoords(clipRect);
        const int mw = 1 << 10; // margin width. No need to trigger clipping for slight overshooting
        m_clip_trigger_rect = QRectF(limitCoords(m_clip_rect.adjusted(-mw, -mw, mw, mw)));
    }
}

//  from src/gui/painting/qoutlinemapper.cpp, line 178, as _ZN14QOutlineMapper10endOutlineEv
inline void QOutlineMapper::endOutline()
{
    closeSubpath();

    if (m_elements.isEmpty()) {
        memset(&m_outline, 0, sizeof(m_outline));
        return;
    }

    QPointF *elements = m_elements.data();

    // Transform the outline
    if (m_transform.isIdentity()) {
        // Nothing to do
    } else if (m_transform.type() < QTransform::TxProject) {
        for (int i = 0; i < m_elements.size(); ++i)
            elements[i] = m_transform.map(elements[i]);
    } else {
        const QVectorPath vp((qreal *)elements, m_elements.size(),
                             m_element_types.size() ? m_element_types.data() : nullptr);
        QPainterPath path = vp.convertToPainterPath();
        path = m_transform.map(path);
        if (!(m_outline.flags & QT_FT_OUTLINE_EVEN_ODD_FILL))
            path.setFillRule(Qt::WindingFill);
        if (path.isEmpty()) {
            m_valid = false;
        } else {
            QTransform oldTransform = m_transform;
            m_transform.reset();
            convertPath(path);
            m_transform = oldTransform;
        }
        return;
    }

    controlPointRect = boundingRect(elements, m_elements.size());

#ifdef QT_DEBUG_CONVERT
    printf(" - control point rect (%.2f, %.2f) %.2f x %.2f, clip=(%d,%d, %dx%d)\n",
           controlPointRect.x(), controlPointRect.y(),
           controlPointRect.width(), controlPointRect.height(),
           m_clip_rect.x(), m_clip_rect.y(), m_clip_rect.width(), m_clip_rect.height());
#endif

    // Avoid rasterizing outside cliprect: faster, and ensures coords < QT_RASTER_COORD_LIMIT
    if (!m_in_clip_elements && !m_clip_trigger_rect.contains(controlPointRect)) {
        clipElements(elements, elementTypes(), m_elements.size());
    } else {
        convertElements(elements, elementTypes(), m_elements.size());
    }
}

//  from src/gui/painting/qoutlinemapper.cpp, line 327, as _ZN14QOutlineMapper12clipElementsEPK7QPointFPKN12QPainterPath11ElementTypeEi
inline void QOutlineMapper::clipElements(const QPointF *elements,
                                    const QPainterPath::ElementType *types,
                                    int element_count)
{
    // We could save a bit of time by actually implementing them fully
    // instead of going through convenience functionality, but since
    // this part of code hardly every used, it shouldn't matter.

    QScopedValueRollback<bool> in_clip_elements(m_in_clip_elements, true);

    QPainterPath path;

    if (!(m_outline.flags & QT_FT_OUTLINE_EVEN_ODD_FILL))
        path.setFillRule(Qt::WindingFill);

    if (types) {
        for (int i=0; i<element_count; ++i) {
            switch (types[i]) {
            case QPainterPath::MoveToElement:
                path.moveTo(elements[i]);
                break;

            case QPainterPath::LineToElement:
                path.lineTo(elements[i]);
                break;

            case QPainterPath::CurveToElement:
                path.cubicTo(elements[i], elements[i+1], elements[i+2]);
                i += 2;
                break;
            default:
                break;
            }
        }
    } else {
        path.moveTo(elements[0]);
        for (int i=1; i<element_count; ++i)
            path.lineTo(elements[i]);
    }

    QPainterPath clipPath;
    clipPath.addRect(m_clip_rect);
    QPainterPath clippedPath = path.intersected(clipPath);
    if (clippedPath.isEmpty()) {
        m_valid = false;
    } else {
        QTransform oldTransform = m_transform;
        m_transform.reset();
        convertPath(clippedPath);
        m_transform = oldTransform;
    }
}

//  from src/gui/painting/qoutlinemapper.cpp, line 59, as _ZN14QOutlineMapper7curveToERK7QPointFS2_S2_
inline void QOutlineMapper::curveTo(const QPointF &cp1, const QPointF &cp2, const QPointF &ep) {
#ifdef QT_DEBUG_CONVERT
    printf("QOutlineMapper::curveTo() (%f, %f)\n", ep.x(), ep.y());
#endif

    if (!m_elements.size())
        return;
    QBezier bezier = QBezier::fromPoints(m_elements.last(), cp1, cp2, ep);

    bool outsideClip = false;
    // Test one point first before doing a full intersection test.
    if (!QRectF(m_clip_rect).contains(m_transform.map(ep))) {
        QRectF potentialCurveArea = m_transform.mapRect(bezier.bounds());
        outsideClip = !potentialCurveArea.intersects(m_clip_rect);
    }
    if (outsideClip) {
        // The curve is entirely outside the clip rect, so just
        // approximate it with a line that closes the path.
        lineTo(ep);
    } else {
        bezier.addToPolygon(m_elements, m_curve_threshold);
        m_element_types.reserve(m_elements.size());
        for (int i = m_elements.size() - m_element_types.size(); i; --i)
            m_element_types << QPainterPath::LineToElement;
    }
    Q_ASSERT(m_elements.size() == m_element_types.size());
}

//  from src/gui/painting/qoutlinemapper.cpp, line 88, as _ZN14QOutlineMapper11convertPathERK12QPainterPath
inline QT_FT_Outline *QOutlineMapper::convertPath(const QPainterPath &path)
{
    Q_ASSERT(!path.isEmpty());
    int elmCount = path.elementCount();
#ifdef QT_DEBUG_CONVERT
    printf("QOutlineMapper::convertPath(), size=%d\n", elmCount);
#endif
    beginOutline(path.fillRule());

    for (int index=0; index<elmCount; ++index) {
        const QPainterPath::Element &elm = path.elementAt(index);

        switch (elm.type) {

        case QPainterPath::MoveToElement:
            if (index == elmCount - 1)
                continue;
            moveTo(elm);
            break;

        case QPainterPath::LineToElement:
            lineTo(elm);
            break;

        case QPainterPath::CurveToElement:
            curveTo(elm, path.elementAt(index + 1), path.elementAt(index + 2));
            index += 2;
            break;

        default:
            break; // This will never hit..
        }
    }

    endOutline();
    return outline();
}

//  from src/gui/painting/qoutlinemapper.cpp, line 126, as _ZN14QOutlineMapper11convertPathERK11QVectorPath
inline QT_FT_Outline *QOutlineMapper::convertPath(const QVectorPath &path)
{
    int count = path.elementCount();

#ifdef QT_DEBUG_CONVERT
    printf("QOutlineMapper::convertPath(VP), size=%d\n", count);
#endif
    beginOutline(path.hasWindingFill() ? Qt::WindingFill : Qt::OddEvenFill);

    if (path.elements()) {
        // TODO: if we do closing of subpaths in convertElements instead we
        // could avoid this loop
        const QPainterPath::ElementType *elements = path.elements();
        const QPointF *points = reinterpret_cast<const QPointF *>(path.points());

        for (int index = 0; index < count; ++index) {
            switch (elements[index]) {
                case QPainterPath::MoveToElement:
                    if (index == count - 1)
                        continue;
                    moveTo(points[index]);
                    break;

                case QPainterPath::LineToElement:
                    lineTo(points[index]);
                    break;

                case QPainterPath::CurveToElement:
                    curveTo(points[index], points[index+1], points[index+2]);
                    index += 2;
                    break;

                default:
                    break; // This will never hit..
            }
        }

    } else {
        // ### We can kill this copying and just use the buffer straight...

        m_elements.resize(count);
        if (count)
            memcpy(static_cast<void *>(m_elements.data()), static_cast<const void *>(path.points()), count* sizeof(QPointF));

        m_element_types.resize(0);
    }

    endOutline();
    return outline();
}
//  -----------------------------------------------------------------------

//  QOutlineMapper::QOutlineMapper()
extern "C" Q_DECL_EXPORT
QOutlineMapper *ritual_ZN14QOutlineMapperC1Ev() {
  return new QOutlineMapper();
}

//  void QOutlineMapper::setMatrix(const QTransform &m)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper9setMatrixERK10QTransform(
    QOutlineMapper *self,
    const QTransform *m) {
  self->setMatrix(*m);
}

//  void QOutlineMapper::setClipRect(QRect clipRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper11setClipRectE5QRect(
    QOutlineMapper *self,
    const QRect *clipRect) {
  self->setClipRect(*clipRect);
}

//  void QOutlineMapper::beginOutline(Qt::FillRule fillRule)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper12beginOutlineEN2Qt8FillRuleE(
    QOutlineMapper *self,
    Qt::FillRule fillRule) {
  self->beginOutline(fillRule);
}

//  void QOutlineMapper::endOutline()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper10endOutlineEv(QOutlineMapper *self) {
  self->endOutline();
}

//  void QOutlineMapper::clipElements(const QPointF *points, const
//      QPainterPath::ElementType *types, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper12clipElementsEPK7QPointFPKN12QPainterPath11ElementTypeEi(
    QOutlineMapper *self,
    const QPointF *points,
    const QPainterPath::ElementType *types,
    int count) {
  self->clipElements(points, types, count);
}

//  void QOutlineMapper::moveTo(const QPointF &pt)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper6moveToERK7QPointF(
    QOutlineMapper *self,
    const QPointF *pt) {
  self->moveTo(*pt);
}

//  void QOutlineMapper::lineTo(const QPointF &pt)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper6lineToERK7QPointF(
    QOutlineMapper *self,
    const QPointF *pt) {
  self->lineTo(*pt);
}

//  void QOutlineMapper::curveTo(const QPointF &cp1, const QPointF &cp2,
//      const QPointF &ep)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper7curveToERK7QPointFS2_S2_(
    QOutlineMapper *self,
    const QPointF *cp1,
    const QPointF *cp2,
    const QPointF *ep) {
  self->curveTo(*cp1, *cp2, *ep);
}

//  void QOutlineMapper::closeSubpath()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper12closeSubpathEv(QOutlineMapper *self) {
  self->closeSubpath();
}

//  QT_FT_Outline *QOutlineMapper::outline()
extern "C" Q_DECL_EXPORT
QT_FT_Outline *ritual_ZN14QOutlineMapper7outlineEv(QOutlineMapper *self) {
  return self->outline();
}

//  QT_FT_Outline *QOutlineMapper::convertPath(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
QT_FT_Outline *ritual_ZN14QOutlineMapper11convertPathERK12QPainterPath(
    QOutlineMapper *self,
    const QPainterPath *path) {
  return self->convertPath(*path);
}

//  QT_FT_Outline *QOutlineMapper::convertPath(const QVectorPath &path)
extern "C" Q_DECL_EXPORT
QT_FT_Outline *ritual_ZN14QOutlineMapper11convertPathERK11QVectorPath(
    QOutlineMapper *self,
    const QVectorPath *path) {
  return self->convertPath(*path);
}

//  QPainterPath::ElementType *QOutlineMapper::elementTypes() const
extern "C" Q_DECL_EXPORT
QPainterPath::ElementType *ritual_ZNK14QOutlineMapper12elementTypesEv(
    const QOutlineMapper *self) {
  return self->elementTypes();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRect QOutlineMapper::m_clip_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QOutlineMapper11m_clip_rect(QOutlineMapper *self) {
  return &self->m_clip_rect;
}

//  writes the data member QRect QOutlineMapper::m_clip_rect
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper11m_clip_rect(
    QOutlineMapper *self,
    const QRect *value) {
  self->m_clip_rect = *value;
}

//  reads the data member QRectF QOutlineMapper::m_clip_trigger_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_14QOutlineMapper19m_clip_trigger_rect(
    QOutlineMapper *self) {
  return &self->m_clip_trigger_rect;
}

//  writes the data member QRectF QOutlineMapper::m_clip_trigger_rect
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper19m_clip_trigger_rect(
    QOutlineMapper *self,
    const QRectF *value) {
  self->m_clip_trigger_rect = *value;
}

//  reads the data member QRectF QOutlineMapper::controlPointRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_14QOutlineMapper16controlPointRect(QOutlineMapper *self) {
  return &self->controlPointRect;
}

//  writes the data member QRectF QOutlineMapper::controlPointRect
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper16controlPointRect(
    QOutlineMapper *self,
    const QRectF *value) {
  self->controlPointRect = *value;
}

//  reads the data member int QOutlineMapper::m_subpath_start
extern "C" Q_DECL_EXPORT
int ritual_get_14QOutlineMapper15m_subpath_start(QOutlineMapper *self) {
  return self->m_subpath_start;
}

//  writes the data member int QOutlineMapper::m_subpath_start
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper15m_subpath_start(
    QOutlineMapper *self,
    int value) {
  self->m_subpath_start = value;
}

//  reads the data member QTransform QOutlineMapper::m_transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_14QOutlineMapper11m_transform(QOutlineMapper *self) {
  return &self->m_transform;
}

//  writes the data member QTransform QOutlineMapper::m_transform
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper11m_transform(
    QOutlineMapper *self,
    const QTransform *value) {
  self->m_transform = *value;
}

//  reads the data member qreal QOutlineMapper::m_curve_threshold
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QOutlineMapper17m_curve_threshold(QOutlineMapper *self) {
  return self->m_curve_threshold;
}

//  writes the data member qreal QOutlineMapper::m_curve_threshold
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper17m_curve_threshold(
    QOutlineMapper *self,
    qreal value) {
  self->m_curve_threshold = value;
}

//  reads the data member bool QOutlineMapper::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_14QOutlineMapper7m_valid(QOutlineMapper *self) {
  return self->m_valid;
}

//  writes the data member bool QOutlineMapper::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper7m_valid(QOutlineMapper *self, bool value) {
  self->m_valid = value;
}

//  reads the data member bool QOutlineMapper::m_in_clip_elements
extern "C" Q_DECL_EXPORT
bool ritual_get_14QOutlineMapper18m_in_clip_elements(QOutlineMapper *self) {
  return self->m_in_clip_elements;
}

//  writes the data member bool QOutlineMapper::m_in_clip_elements
extern "C" Q_DECL_EXPORT
void ritual_set_14QOutlineMapper18m_in_clip_elements(
    QOutlineMapper *self,
    bool value) {
  self->m_in_clip_elements = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QOutlineMapper::convertElements(const QPointF *points, const
//      QPainterPath::ElementType *types, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOutlineMapper15convertElementsEPK7QPointFPKN12QPainterPath11ElementTypeEi(
    QOutlineMapper *self,
    const QPointF *points,
    const QPainterPath::ElementType *types,
    int count) {
  self->convertElements(points, types, count);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOutlineMapper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOutlineMapper() {
  return new QMetaType(QMetaType::fromType<QOutlineMapper>());
}
