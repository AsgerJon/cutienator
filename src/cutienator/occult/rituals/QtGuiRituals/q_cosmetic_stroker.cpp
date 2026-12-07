//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcosmeticstroker_p.h, Qt 6.12.0. Changes made
//  here are lost.
//  Edited by hand on 2026-12-05: the copied FDot16FixedDiv was wrapped
//  in Q_PROCESSOR_X86_64, which Qt's source does not do, so macOS on Apple
//  silicon lacked it and refused the copied calculateLastPoint and drawPath
//  (rituals ritual_ZN16QCosmeticStroker18calculateLastPointEdddd and
//  ritual_ZN16QCosmeticStroker8drawPathERK11QVectorPath). The wrapper is
//  gone, and FDot16 has Qt's own 32-bit branch again.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcosmeticstroker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcosmeticstroker_p.h>
#include <QtGui/private/qpainterpath_p.h>
#include <QtGui/private/qrgba64_p.h>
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

//  from src/gui/painting/qcosmeticstroker.cpp, line 27, as local:qcosmeticstroker.cpp:FDot16
#if Q_PROCESSOR_WORDSIZE == 8
typedef qint64 FDot16;
#else
typedef int FDot16;
#endif  // Q_PROCESSOR_WORDSIZE == 8

//  from src/gui/painting/qcosmeticstroker.cpp, line 32, as local:qcosmeticstroker.cpp:toF26Dot6
#define toF26Dot6(x) static_cast<int>((x) * 64.)

//  from src/gui/painting/qcosmeticstroker.cpp, line 119, as local:qcosmeticstroker.cpp:drawPixel
inline void drawPixel(QCosmeticStroker *stroker, int x, int y, int coverage)
{
    const QRect &cl = stroker->clip;
    if (x < cl.x() || x > cl.right() || y < cl.y() || y > cl.bottom())
        return;

    if (stroker->current_span > 0) {
        const int lastx = stroker->spans[stroker->current_span-1].x + stroker->spans[stroker->current_span-1].len ;
        const int lasty = stroker->spans[stroker->current_span-1].y;

        if (stroker->current_span == QCosmeticStroker::NSPANS || y < lasty || (y == lasty && x < lastx)) {
            stroker->blend(stroker->current_span, stroker->spans, &stroker->state->penData);
            stroker->current_span = 0;
        }
    }

    stroker->spans[stroker->current_span].x = x;
    stroker->spans[stroker->current_span].len = 1;
    stroker->spans[stroker->current_span].y = y;
    stroker->spans[stroker->current_span].coverage = coverage*stroker->opacity >> 8;
    ++stroker->current_span;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 163, as local:qcosmeticstroker.cpp:FastDraw
enum StrokeSelection {
    Aliased = 0,
    AntiAliased = 1,
    Solid = 0,
    Dashed = 2,
    RegularDraw = 0,
    FastDraw = 4
};

//  from src/gui/painting/qcosmeticstroker.cpp, line 477, as local:qcosmeticstroker.cpp:subPath
static inline const QPainterPath::ElementType *subPath(const QPainterPath::ElementType *t, const QPainterPath::ElementType *end,
                                                 const qreal *points, bool *closed)
{
    const QPainterPath::ElementType *start = t;
    ++t;

    // find out if the subpath is closed
    while (t < end) {
        if (*t == QPainterPath::MoveToElement)
            break;
        ++t;
    }

    int offset = t - start - 1;
//    qDebug() << "subpath" << offset << points[0] << points[1] << points[2*offset] << points[2*offset+1];
    *closed = (points[0] == points[2*offset] && points[1] == points[2*offset + 1]);

    return t;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 640, as local:qcosmeticstroker.cpp:splitCubic
static void splitCubic(QCosmeticStroker::PointF *points)
{
    const qreal half = .5;
    qreal  a, b, c, d;

    points[6].x = points[3].x;
    c = points[1].x;
    d = points[2].x;
    points[1].x = a = ( points[0].x + c ) * half;
    points[5].x = b = ( points[3].x + d ) * half;
    c = ( c + d ) * half;
    points[2].x = a = ( a + c ) * half;
    points[4].x = b = ( b + c ) * half;
    points[3].x = ( a + b ) * half;

    points[6].y = points[3].y;
    c = points[1].y;
    d = points[2].y;
    points[1].y = a = ( points[0].y + c ) * half;
    points[5].y = b = ( points[3].y + d ) * half;
    c = ( c + d ) * half;
    points[2].y = a = ( a + c ) * half;
    points[4].y = b = ( b + c ) * half;
    points[3].y = ( a + b ) * half;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 363, as _ZN16QCosmeticStroker10drawPointsEPK6QPointi
inline void QCosmeticStroker::drawPoints(const QPoint *points, int num)
{
    const QPoint *end = points + num;
    while (points < end) {
        QPointF p = QPointF(*points) * state->matrix;
        drawPixel(this, std::floor(p.x()), std::floor(p.y()), 255);
        ++points;
    }

    blend(current_span, spans, &state->penData);
    current_span = 0;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 619, as _ZN16QCosmeticStroker11renderCubicERK7QPointFS2_S2_S2_i
inline void QCosmeticStroker::renderCubic(const QPointF &p1, const QPointF &p2, const QPointF &p3, const QPointF &p4, int caps)
{
//    qDebug() << ">>>> renderCubic" << p1 << p2 << p3 << p4 << capString(caps);
    const int maxSubDivisions = 6;
    PointF points[3*maxSubDivisions + 4];

    points[3].x = p1.x();
    points[3].y = p1.y();
    points[2].x = p2.x();
    points[2].y = p2.y();
    points[1].x = p3.x();
    points[1].y = p3.y();
    points[0].x = p4.x();
    points[0].y = p4.y();

    PointF *p = points;
    int level = maxSubDivisions;

    renderCubicSubdivision(p, level, caps);
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 666, as _ZN16QCosmeticStroker22renderCubicSubdivisionEPNS_6PointFEii
inline void QCosmeticStroker::renderCubicSubdivision(QCosmeticStroker::PointF *points, int level, int caps)
{
    if (level) {
        qreal dx = points[3].x - points[0].x;
        qreal dy = points[3].y - points[0].y;
        qreal len = static_cast<qreal>(.25) * (qAbs(dx) + qAbs(dy));

        if (qAbs(dx * (points[0].y - points[2].y) - dy * (points[0].x - points[2].x)) >= len ||
            qAbs(dx * (points[0].y - points[1].y) - dy * (points[0].x - points[1].x)) >= len) {
            splitCubic(points);

            --level;
            renderCubicSubdivision(points + 3, level, caps & CapBegin);
            renderCubicSubdivision(points, level, caps & CapEnd);
            return;
        }
    }

    stroke(this, points[3].x, points[3].y, points[0].x, points[0].y, caps);
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 287, as _ZN16QCosmeticStroker8clipLineERdS0_S0_S0_
inline bool QCosmeticStroker::clipLine(qreal &x1, qreal &y1, qreal &x2, qreal &y2)
{
    if (!qIsFinite(x1) || !qIsFinite(y1) || !qIsFinite(x2) || !qIsFinite(y2))
        return true;
    // basic/rough clipping is done in floating point coordinates to avoid
    // integer overflow problems.
    if (x1 < xmin) {
        if (x2 <= xmin)
            goto clipped;
        y1 += (y2 - y1)/(x2 - x1) * (xmin - x1);
        x1 = xmin;
    } else if (x1 > xmax) {
        if (x2 >= xmax)
            goto clipped;
        y1 += (y2 - y1)/(x2 - x1) * (xmax - x1);
        x1 = xmax;
    }
    if (x2 < xmin) {
        lastPixel.x = INT_MIN;
        y2 += (y2 - y1)/(x2 - x1) * (xmin - x2);
        x2 = xmin;
    } else if (x2 > xmax) {
        lastPixel.x = INT_MIN;
        y2 += (y2 - y1)/(x2 - x1) * (xmax - x2);
        x2 = xmax;
    }

    if (y1 < ymin) {
        if (y2 <= ymin)
            goto clipped;
        x1 += (x2 - x1)/(y2 - y1) * (ymin - y1);
        y1 = ymin;
    } else if (y1 > ymax) {
        if (y2 >= ymax)
            goto clipped;
        x1 += (x2 - x1)/(y2 - y1) * (ymax - y1);
        y1 = ymax;
    }
    if (y2 < ymin) {
        lastPixel.x = INT_MIN;
        x2 += (x2 - x1)/(y2 - y1) * (ymin - y2);
        y2 = ymin;
    } else if (y2 > ymax) {
        lastPixel.x = INT_MIN;
        x2 += (x2 - x1)/(y2 - y1) * (ymax - y2);
        y2 = ymax;
    }

    return false;

  clipped:
    lastPixel.x = INT_MIN;
    return true;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 39, as local:qcosmeticstroker.cpp:FDot16FixedDiv
inline static FDot16 FDot16FixedDiv(int x, int y)
{
#if Q_PROCESSOR_WORDSIZE == 8
    return FDot16(x) * (1<<16) / y;
#else
    if (qAbs(x) > 0x7fff)
        return static_cast<qlonglong>(x) * (1<<16) / y;
    return x * (1<<16) / y;
#endif
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 343, as _ZN16QCosmeticStroker8drawLineERK7QPointFS2_
inline void QCosmeticStroker::drawLine(const QPointF &p1, const QPointF &p2)
{
    QPointF start = p1 * state->matrix;
    QPointF end = p2 * state->matrix;

    if (start == end) {
        drawPoints(&p1, 1);
        return;
    }

    patternOffset = state->lastPen.dashOffset()*64;
    lastPixel.x = INT_MIN;
    lastPixel.y = INT_MIN;

    stroke(this, start.x(), start.y(), end.x(), end.y(), drawCaps ? CapBegin|CapEnd : 0);

    blend(current_span, spans, &state->penData);
    current_span = 0;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 497, as _ZN16QCosmeticStroker8drawPathERK11QVectorPath
inline void QCosmeticStroker::drawPath(const QVectorPath &path)
{
//    qDebug() << ">>>> drawpath" << path.convertToPainterPath()
//             << "antialiasing:" << (bool)(state->renderHints & QPainter::Antialiasing) << " implicit close:" << path.hasImplicitClose();
    if (path.isEmpty())
        return;

    const qreal *points = path.points();
    const QPainterPath::ElementType *type = path.elements();

    if (type) {
        const QPainterPath::ElementType *end = type + path.elementCount();

        while (type < end) {
            Q_ASSERT(type == path.elements() || *type == QPainterPath::MoveToElement);

            QPointF p = QPointF(points[0], points[1]) * state->matrix;
            patternOffset = state->lastPen.dashOffset()*64;
            lastPixel.x = INT_MIN;
            lastPixel.y = INT_MIN;

            bool closed;
            const QPainterPath::ElementType *e = subPath(type, end, points, &closed);
            if (closed) {
                const qreal *p = points + 2*(e-type);
                QPointF p1 = QPointF(p[-4], p[-3]) * state->matrix;
                QPointF p2 = QPointF(p[-2], p[-1]) * state->matrix;
                calculateLastPoint(p1.x(), p1.y(), p2.x(), p2.y());
            }
            int caps = (!closed && drawCaps) ? CapBegin : NoCaps;
//            qDebug() << "closed =" << closed << capString(caps);

            points += 2;
            ++type;

            while (type < e) {
                QPointF p2 = QPointF(points[0], points[1]) * state->matrix;
                switch (*type) {
                case QPainterPath::MoveToElement:
                    Q_ASSERT(!"Logic error");
                    break;

                case QPainterPath::LineToElement:
                    if (!closed && drawCaps && type == e - 1)
                        caps |= CapEnd;
                    stroke(this, p.x(), p.y(), p2.x(), p2.y(), caps);
                    p = p2;
                    points += 2;
                    ++type;
                    break;

                case QPainterPath::CurveToElement: {
                    if (!closed && drawCaps && type == e - 3)
                        caps |= CapEnd;
                    QPointF p3 = QPointF(points[2], points[3]) * state->matrix;
                    QPointF p4 = QPointF(points[4], points[5]) * state->matrix;
                    renderCubic(p, p2, p3, p4, caps);
                    p = p4;
                    type += 3;
                    points += 6;
                    break;
                }
                case QPainterPath::CurveToDataElement:
                    Q_ASSERT(!"QPainterPath::toSubpathPolygons(), bad element type");
                    break;
                }
                caps = NoCaps;
            }
        }
    } else { // !type, simple polygon
        QPointF p = QPointF(points[0], points[1]) * state->matrix;
        QPointF movedTo = p;
        patternOffset = state->lastPen.dashOffset()*64;
        lastPixel.x = INT_MIN;
        lastPixel.y = INT_MIN;

        const qreal *begin = points;
        const qreal *end = points + 2*path.elementCount();
        // handle closed path case
        bool closed = path.hasImplicitClose() || (points[0] == end[-2] && points[1] == end[-1]);
        int caps = (!closed && drawCaps) ? CapBegin : NoCaps;
        if (closed) {
            QPointF p2;
            if (points[0] == end[-2] && points[1] == end[-1] && path.elementCount() > 2)
                p2 = QPointF(end[-4], end[-3]) * state->matrix;
            else
                p2 = QPointF(end[-2], end[-1]) * state->matrix;
            calculateLastPoint(p2.x(), p2.y(), p.x(), p.y());
        }

        bool fastPenAliased = (state->flags.fast_pen && !state->flags.antialiased);
        points += 2;
        while (points < end) {
            QPointF p2 = QPointF(points[0], points[1]) * state->matrix;

            if (!closed && drawCaps && points == end - 2)
                caps |= CapEnd;

            bool moveNextStart = stroke(this, p.x(), p.y(), p2.x(), p2.y(), caps);

            /* fix for gaps in polylines with fastpen and aliased in a sequence
               of points with small distances: if current point p2 has been dropped
               out, keep last non dropped point p.

               However, if the line was completely outside the devicerect, we
               still need to update p to avoid drawing the line after this one from
               a bad starting position.
            */
            if (!fastPenAliased || moveNextStart || points == begin + 2 || points == end - 2)
                p = p2;
            points += 2;
            caps = NoCaps;
        }
        if (path.hasImplicitClose())
            stroke(this, p.x(), p.y(), movedTo.x(), movedTo.y(), NoCaps);
    }


    blend(current_span, spans, &state->penData);
    current_span = 0;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 376, as _ZN16QCosmeticStroker10drawPointsEPK7QPointFi
inline void QCosmeticStroker::drawPoints(const QPointF *points, int num)
{
    const QPointF *end = points + num;
    while (points < end) {
        QPointF p = (*points) * state->matrix;
        drawPixel(this, std::floor(p.x()), std::floor(p.y()), 255);
        ++points;
    }

    blend(current_span, spans, &state->penData);
    current_span = 0;
}

//  from src/gui/painting/qcosmeticstroker.cpp, line 389, as _ZN16QCosmeticStroker18calculateLastPointEdddd
inline void QCosmeticStroker::calculateLastPoint(qreal rx1, qreal ry1, qreal rx2, qreal ry2)
{
    // this is basically the same code as used in the aliased stroke method,
    // but it only determines the direction and last point of a line
    //
    // This is being used to have proper dropout control for closed contours
    // by calculating the direction and last pixel of the last segment in the contour.
    // the info is then used to perform dropout control when drawing the first line segment
    // of the contour
    lastPixel.x = INT_MIN;
    lastPixel.y = INT_MIN;

    if (clipLine(rx1, ry1, rx2, ry2))
        return;

    int x1 = toF26Dot6(rx1);
    int y1 = toF26Dot6(ry1);
    int x2 = toF26Dot6(rx2);
    int y2 = toF26Dot6(ry2);

    int dx = qAbs(x2 - x1);
    int dy = qAbs(y2 - y1);

    if (dx < dy) {
        // vertical
        bool swapped = false;
        if (y1 > y2) {
            swapped = true;
            qSwap(y1, y2);
            qSwap(x1, x2);
        }
        FDot16 xinc = FDot16FixedDiv(x2 - x1, y2 - y1);
        FDot16 x = FDot16(x1) * (1<<10);

        int y = (y1 + 32) >> 6;
        int ys = (y2 + 32) >> 6;

        int round = (xinc > 0) ? 32 : 0;
        if (y != ys) {
            x += ((y * (1<<6)) + round - y1) * xinc >> 6;

            if (swapped) {
                lastPixel.x = x >> 16;
                lastPixel.y = y;
                lastDir = QCosmeticStroker::BottomToTop;
            } else {
                lastPixel.x = (x + (ys - y - 1)*xinc) >> 16;
                lastPixel.y = ys - 1;
                lastDir = QCosmeticStroker::TopToBottom;
            }
            lastAxisAligned = qAbs(xinc) < (1 << 14);
        }
    } else {
        // horizontal
        if (!dx)
            return;

        bool swapped = false;
        if (x1 > x2) {
            swapped = true;
            qSwap(x1, x2);
            qSwap(y1, y2);
        }
        FDot16 yinc = FDot16FixedDiv(y2 - y1, x2 - x1);
        FDot16 y = FDot16(y1) * (1 << 10);

        int x = (x1 + 32) >> 6;
        int xs = (x2 + 32) >> 6;

        int round = (yinc > 0) ? 32 : 0;
        if (x != xs) {
            y += ((x * (1<<6)) + round - x1) * yinc >> 6;

            if (swapped) {
                lastPixel.x = x;
                lastPixel.y = y >> 16;
                lastDir = QCosmeticStroker::RightToLeft;
            } else {
                lastPixel.x = xs - 1;
                lastPixel.y = (y + (xs - x - 1)*yinc) >> 16;
                lastDir = QCosmeticStroker::LeftToRight;
            }
            lastAxisAligned = qAbs(yinc) < (1 << 14);
        }
    }
//    qDebug() << "   moveTo: setting last pixel to x/y dir" << lastPixel.x << lastPixel.y << lastDir;
}
//  -----------------------------------------------------------------------

//  QCosmeticStroker::~QCosmeticStroker()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStrokerD1Ev(QCosmeticStroker *self) {
  delete self;
}

//  void QCosmeticStroker::drawPoints(const QPoint *points, int num)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker10drawPointsEPK6QPointi(
    QCosmeticStroker *self,
    const QPoint *points,
    int num) {
  self->drawPoints(points, num);
}

//  void QCosmeticStroker::renderCubic(const QPointF &p1, const QPointF &p2,
//      const QPointF &p3, const QPointF &p4, int caps)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker11renderCubicERK7QPointFS2_S2_S2_i(
    QCosmeticStroker *self,
    const QPointF *p1,
    const QPointF *p2,
    const QPointF *p3,
    const QPointF *p4,
    int caps) {
  self->renderCubic(*p1, *p2, *p3, *p4, caps);
}

//  void QCosmeticStroker::renderCubicSubdivision(PointF *points, int level,
//      int caps)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker22renderCubicSubdivisionEPNS_6PointFEii(
    QCosmeticStroker *self,
    QCosmeticStroker::PointF *points,
    int level,
    int caps) {
  self->renderCubicSubdivision(points, level, caps);
}

//  bool QCosmeticStroker::clipLine(qreal &x1, qreal &y1, qreal &x2, qreal
//      &y2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCosmeticStroker8clipLineERdS0_S0_S0_(
    QCosmeticStroker *self,
    qreal *x1,
    qreal *y1,
    qreal *x2,
    qreal *y2) {
  return self->clipLine(*x1, *y1, *x2, *y2);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QCosmeticStroker::QCosmeticStroker(const QCosmeticStroker &other)
extern "C" Q_DECL_EXPORT
QCosmeticStroker *ritual_ZN16QCosmeticStrokerC1ERKS_(
    const QCosmeticStroker *other) {
  return new QCosmeticStroker(*other);
}

//  reads the data member QRasterPaintEngineState * QCosmeticStroker::state
extern "C" Q_DECL_EXPORT
QRasterPaintEngineState *ritual_get_16QCosmeticStroker5state(
    QCosmeticStroker *self) {
  return self->state;
}

//  writes the data member QRasterPaintEngineState * QCosmeticStroker::state
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker5state(
    QCosmeticStroker *self,
    QRasterPaintEngineState *value) {
  self->state = value;
}

//  reads the data member QRect QCosmeticStroker::deviceRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_16QCosmeticStroker10deviceRect(QCosmeticStroker *self) {
  return &self->deviceRect;
}

//  writes the data member QRect QCosmeticStroker::deviceRect
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker10deviceRect(
    QCosmeticStroker *self,
    const QRect *value) {
  self->deviceRect = *value;
}

//  reads the data member QRect QCosmeticStroker::clip
extern "C" Q_DECL_EXPORT
QRect *ritual_get_16QCosmeticStroker4clip(QCosmeticStroker *self) {
  return &self->clip;
}

//  writes the data member QRect QCosmeticStroker::clip
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker4clip(
    QCosmeticStroker *self,
    const QRect *value) {
  self->clip = *value;
}

//  reads the data member qreal QCosmeticStroker::xmin
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QCosmeticStroker4xmin(QCosmeticStroker *self) {
  return self->xmin;
}

//  writes the data member qreal QCosmeticStroker::xmin
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker4xmin(
    QCosmeticStroker *self,
    qreal value) {
  self->xmin = value;
}

//  reads the data member qreal QCosmeticStroker::xmax
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QCosmeticStroker4xmax(QCosmeticStroker *self) {
  return self->xmax;
}

//  writes the data member qreal QCosmeticStroker::xmax
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker4xmax(
    QCosmeticStroker *self,
    qreal value) {
  self->xmax = value;
}

//  reads the data member qreal QCosmeticStroker::ymin
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QCosmeticStroker4ymin(QCosmeticStroker *self) {
  return self->ymin;
}

//  writes the data member qreal QCosmeticStroker::ymin
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker4ymin(
    QCosmeticStroker *self,
    qreal value) {
  self->ymin = value;
}

//  reads the data member qreal QCosmeticStroker::ymax
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QCosmeticStroker4ymax(QCosmeticStroker *self) {
  return self->ymax;
}

//  writes the data member qreal QCosmeticStroker::ymax
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker4ymax(
    QCosmeticStroker *self,
    qreal value) {
  self->ymax = value;
}

//  reads the data member StrokeLine QCosmeticStroker::stroke
extern "C" Q_DECL_EXPORT
void *ritual_get_16QCosmeticStroker6stroke(QCosmeticStroker *self) {
  return reinterpret_cast<void *>(self->stroke);
}

//  writes the data member StrokeLine QCosmeticStroker::stroke
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker6stroke(
    QCosmeticStroker *self,
    void *value) {
  self->stroke = reinterpret_cast<StrokeLine>(value);
}

//  reads the data member bool QCosmeticStroker::drawCaps
extern "C" Q_DECL_EXPORT
bool ritual_get_16QCosmeticStroker8drawCaps(QCosmeticStroker *self) {
  return self->drawCaps;
}

//  writes the data member bool QCosmeticStroker::drawCaps
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker8drawCaps(
    QCosmeticStroker *self,
    bool value) {
  self->drawCaps = value;
}

//  reads the data member int QCosmeticStroker::patternSize
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker11patternSize(QCosmeticStroker *self) {
  return self->patternSize;
}

//  writes the data member int QCosmeticStroker::patternSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker11patternSize(
    QCosmeticStroker *self,
    int value) {
  self->patternSize = value;
}

//  reads the data member int QCosmeticStroker::patternLength
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker13patternLength(QCosmeticStroker *self) {
  return self->patternLength;
}

//  writes the data member int QCosmeticStroker::patternLength
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker13patternLength(
    QCosmeticStroker *self,
    int value) {
  self->patternLength = value;
}

//  reads the data member int QCosmeticStroker::patternOffset
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker13patternOffset(QCosmeticStroker *self) {
  return self->patternOffset;
}

//  writes the data member int QCosmeticStroker::patternOffset
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker13patternOffset(
    QCosmeticStroker *self,
    int value) {
  self->patternOffset = value;
}

//  reads the data member int QCosmeticStroker::current_span
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker12current_span(QCosmeticStroker *self) {
  return self->current_span;
}

//  writes the data member int QCosmeticStroker::current_span
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker12current_span(
    QCosmeticStroker *self,
    int value) {
  self->current_span = value;
}

//  reads the data member ProcessSpans QCosmeticStroker::blend
extern "C" Q_DECL_EXPORT
void *ritual_get_16QCosmeticStroker5blend(QCosmeticStroker *self) {
  return reinterpret_cast<void *>(self->blend);
}

//  writes the data member ProcessSpans QCosmeticStroker::blend
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker5blend(
    QCosmeticStroker *self,
    void *value) {
  self->blend = reinterpret_cast<ProcessSpans>(value);
}

//  reads the data member int QCosmeticStroker::opacity
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker7opacity(QCosmeticStroker *self) {
  return self->opacity;
}

//  writes the data member int QCosmeticStroker::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker7opacity(
    QCosmeticStroker *self,
    int value) {
  self->opacity = value;
}

//  reads the data member uint QCosmeticStroker::color
extern "C" Q_DECL_EXPORT
uint ritual_get_16QCosmeticStroker5color(QCosmeticStroker *self) {
  return self->color;
}

//  writes the data member uint QCosmeticStroker::color
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker5color(
    QCosmeticStroker *self,
    uint value) {
  self->color = value;
}

//  reads the data member int QCosmeticStroker::ppl
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker3ppl(QCosmeticStroker *self) {
  return self->ppl;
}

//  writes the data member int QCosmeticStroker::ppl
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker3ppl(QCosmeticStroker *self, int value) {
  self->ppl = value;
}

//  reads the data member Direction QCosmeticStroker::lastDir
extern "C" Q_DECL_EXPORT
QCosmeticStroker::Direction ritual_get_16QCosmeticStroker7lastDir(
    QCosmeticStroker *self) {
  return self->lastDir;
}

//  writes the data member Direction QCosmeticStroker::lastDir
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker7lastDir(
    QCosmeticStroker *self,
    QCosmeticStroker::Direction value) {
  self->lastDir = value;
}

//  reads the data member Point QCosmeticStroker::lastPixel
extern "C" Q_DECL_EXPORT
QCosmeticStroker::Point *ritual_get_16QCosmeticStroker9lastPixel(
    QCosmeticStroker *self) {
  return &self->lastPixel;
}

//  writes the data member Point QCosmeticStroker::lastPixel
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker9lastPixel(
    QCosmeticStroker *self,
    const QCosmeticStroker::Point *value) {
  self->lastPixel = *value;
}

//  reads the data member bool QCosmeticStroker::lastAxisAligned
extern "C" Q_DECL_EXPORT
bool ritual_get_16QCosmeticStroker15lastAxisAligned(QCosmeticStroker *self) {
  return self->lastAxisAligned;
}

//  writes the data member bool QCosmeticStroker::lastAxisAligned
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker15lastAxisAligned(
    QCosmeticStroker *self,
    bool value) {
  self->lastAxisAligned = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QCosmeticStroker::drawLine(const QPointF &p1, const QPointF &p2)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker8drawLineERK7QPointFS2_(
    QCosmeticStroker *self,
    const QPointF *p1,
    const QPointF *p2) {
  self->drawLine(*p1, *p2);
}

//  void QCosmeticStroker::drawPath(const QVectorPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker8drawPathERK11QVectorPath(
    QCosmeticStroker *self,
    const QVectorPath *path) {
  self->drawPath(*path);
}

//  void QCosmeticStroker::drawPoints(const QPointF *points, int num)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker10drawPointsEPK7QPointFi(
    QCosmeticStroker *self,
    const QPointF *points,
    int num) {
  self->drawPoints(points, num);
}

//  void QCosmeticStroker::calculateLastPoint(qreal rx1, qreal ry1, qreal
//      rx2, qreal ry2)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker18calculateLastPointEdddd(
    QCosmeticStroker *self,
    qreal rx1,
    qreal ry1,
    qreal rx2,
    qreal ry2) {
  self->calculateLastPoint(rx1, ry1, rx2, ry2);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCosmeticStroker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCosmeticStroker() {
  return new QMetaType(QMetaType::fromType<QCosmeticStroker>());
}
