//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
//  made here are lost.
//  Edited by hand on 2026-12-05: the copied QRasterizer::~QRasterizer()
//  moved below the copied class QRasterizerPrivate (deleting it while
//  incomplete made every linker want QRasterizerPrivate's destructor);
//  the copied QScFixed got Qt's 'typedef int' for 32-bit words; the
//  copied qSafeFloatToQScFixed lost an x86-64 guard Qt's source does not
//  have (macOS on Apple silicon refused rasterizeLine without it).
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengine_raster_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrasterizer_p.h>
#include <QtCore/QPoint>
#include <QtCore/QRect>
#include <QtGui/private/qmath_p.h>
#include <QtGui/private/qdatabuffer_p.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QtGui/qpainterpath.h>
#include <algorithm>
#include <QtCore/qglobal.h>
#include <QtCore/qmutex.h>
#include <QtGui/private/qrasterdefs_p.h>
#include <QtGui/private/qgrayraster_p.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qdebug.h>
#include <QtGui/qbitmap.h>
#include <QtGui/private/qmath_p.h>
#include <QtCore/qrandom.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qpixmap_raster_p.h>
#include <QtGui/private/qimage_p.h>
#include <QtGui/private/qstatictext_p.h>
#include <QtGui/private/qcosmeticstroker_p.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QtGui/private/qmemrotate_p.h>
#include <QtGui/private/qpixellayout_p.h>
#include <QtGui/private/qrgba64_p.h>
#include <QtGui/private/qpaintengine_raster_p.h>
#include <QtGui/private/qoutlinemapper_p.h>
#include <limits.h>
#include <algorithm>
#ifdef Q_OS_WIN
#  include <QtCore/qvarlengtharray.h>
#  include <QtGui/private/qfontengine_p.h>
#  include <QtCore/qt_windows.h>
#ifdef Q_OS_WIN64
#    include <malloc.h>
#  endif
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qpaintengine_raster.cpp, line 1100, as local:qpaintengine_raster.cpp:qrasterpaintengine_state_setNoClip
static void qrasterpaintengine_state_setNoClip(QRasterPaintEngineState *s)
{
    if (s->flags.has_clip_ownership)
        delete s->clip;
    s->clip = nullptr;
    s->flags.has_clip_ownership = false;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2190, as local:qpaintengine_raster.cpp:isPixelAligned
namespace {
inline bool isPixelAligned(const QPointF &pt)
    {
        return QPointF(pt.toPoint()) == pt;
    }
}  // namespace

//  from src/gui/painting/qpaintengine_raster.cpp, line 3572, as local:qpaintengine_raster.cpp:alignAddress
static inline uchar *alignAddress(uchar *address, quintptr alignmentMask)
{
    return (uchar *)(((quintptr)address + alignmentMask) & ~alignmentMask);
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 4024, as local:qpaintengine_raster.cpp:qt_intersect_spans
static const QT_FT_Span *qt_intersect_spans(const QClipData *clip, int *currentClip,
                                            const QT_FT_Span *spans, const QT_FT_Span *end,
                                            QT_FT_Span **outSpans, int available)
{
    const_cast<QClipData *>(clip)->initialize();

    QT_FT_Span *out = *outSpans;

    const QT_FT_Span *clipSpans = clip->m_spans + *currentClip;
    const QT_FT_Span *clipEnd = clip->m_spans + clip->count;

    while (available && spans < end ) {
        if (clipSpans >= clipEnd) {
            spans = end;
            break;
        }
        if (clipSpans->y > spans->y) {
            ++spans;
            continue;
        }
        if (spans->y != clipSpans->y) {
            if (spans->y < clip->count && clip->m_clipLines[spans->y].spans)
                clipSpans = clip->m_clipLines[spans->y].spans;
            else
                ++clipSpans;
            continue;
        }
        Q_ASSERT(spans->y == clipSpans->y);

        int sx1 = spans->x;
        int sx2 = sx1 + spans->len;
        int cx1 = clipSpans->x;
        int cx2 = cx1 + clipSpans->len;

        if (cx1 < sx1 && cx2 < sx1) {
            ++clipSpans;
            continue;
        } else if (sx1 < cx1 && sx2 < cx1) {
            ++spans;
            continue;
        }
        int x = qMax(sx1, cx1);
        int len = qMin(sx2, cx2) - x;
        if (len) {
            out->x = qMax(sx1, cx1);
            out->len = qMin(sx2, cx2) - out->x;
            out->y = spans->y;
            out->coverage = qt_div_255(spans->coverage * clipSpans->coverage);
            ++out;
            --available;
        }
        if (sx2 < cx2) {
            ++spans;
        } else {
            ++clipSpans;
        }
    }

    *outSpans = out;
    *currentClip = clipSpans - clip->m_spans;
    return spans;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 4087, as local:qpaintengine_raster.cpp:qt_span_fill_clipped
static void qt_span_fill_clipped(int spanCount, const QT_FT_Span *spans, void *userData)
{
//     qDebug() << "qt_span_fill_clipped" << spanCount;
    QSpanData *fillData = reinterpret_cast<QSpanData *>(userData);

    Q_ASSERT(fillData->blend && fillData->unclipped_blend);

    const int NSPANS = 512;
    Q_DECL_UNINITIALIZED QT_FT_Span cspans[NSPANS];
    int currentClip = 0;
    const QT_FT_Span *end = spans + spanCount;
    while (spans < end) {
        QT_FT_Span *clipped = cspans;
        spans = qt_intersect_spans(fillData->clip, &currentClip, spans, end, &clipped, NSPANS);
//         qDebug() << "processed " << spanCount - (end - spans) << "clipped" << clipped-cspans
//                  << "span:" << cspans->x << cspans->y << cspans->len << spans->coverage;

        if (clipped - cspans)
            fillData->unclipped_blend(clipped - cspans, cspans, fillData);
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 21, as local:qrasterizer.cpp:QScFixed
#if Q_PROCESSOR_WORDSIZE == 8
typedef qint64 QScFixed;
#else
typedef int QScFixed;
#endif  // Q_PROCESSOR_WORDSIZE == 8

//  from src/gui/painting/qrasterizer.cpp, line 28, as local:qrasterizer.cpp:QScFixedToInt
#define QScFixedToInt(i) ((i) >> 16)

//  from src/gui/painting/qrasterizer.cpp, line 35, as local:qrasterizer.cpp:SPAN_BUFFER_SIZE
#define SPAN_BUFFER_SIZE 256

//  from src/gui/painting/qrasterizer.cpp, line 97, as local:qrasterizer.cpp:CHUNK_SIZE
#define CHUNK_SIZE 64

//  from src/gui/painting/qrasterizer.cpp, line 248, as local:qrasterizer.cpp:split
static void split(QT_FT_Vector *b)
{
    b[6] = b[3];

    {
        const QT_FT_Pos temp = (b[1].x + b[2].x)/2;

        b[1].x = (b[0].x + b[1].x)/2;
        b[5].x = (b[2].x + b[3].x)/2;
        b[2].x = (b[1].x + temp)/2;
        b[4].x = (b[5].x + temp)/2;
        b[3].x = (b[2].x + b[4].x)/2;
    }
    {
        const QT_FT_Pos temp = (b[1].y + b[2].y)/2;

        b[1].y = (b[0].y + b[1].y)/2;
        b[5].y = (b[2].y + b[3].y)/2;
        b[2].y = (b[1].y + temp)/2;
        b[4].y = (b[5].y + temp)/2;
        b[3].y = (b[2].y + b[4].y)/2;
    }
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3750, as _ZN13QRasterBufferD1Ev
inline QRasterBuffer::~QRasterBuffer()
{
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 1011, as _ZN25QRasterPaintEnginePrivate18systemStateChangedEv
inline void QRasterPaintEnginePrivate::systemStateChanged()
{
    deviceRectUnclipped = QRect(0, 0,
            qMin(QT_RASTER_COORD_LIMIT, device->width()),
            qMin(QT_RASTER_COORD_LIMIT, device->height()));

    if (!systemClip.isEmpty()) {
        QRegion clippedDeviceRgn = systemClip & deviceRectUnclipped;
        deviceRect = clippedDeviceRgn.boundingRect();
        baseClip->setClipRegion(clippedDeviceRgn);
    } else {
        deviceRect = deviceRectUnclipped;
        baseClip->setClipRect(deviceRect);
    }
#ifdef QT_DEBUG_DRAW
    qDebug() << "systemStateChanged" << this << "deviceRect" << deviceRect << deviceRectUnclipped << systemClip;
#endif

    exDeviceRect = deviceRect;

    Q_Q(QRasterPaintEngine);
    if (q->state()) {
        q->state()->strokeFlags |= QPaintEngine::DirtyClipRegion;
        q->state()->fillFlags |= QPaintEngine::DirtyClipRegion;
        q->state()->pixmapFlags |= QPaintEngine::DirtyClipRegion;
    }
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3796, as _ZN9QClipDataD1Ev
inline QClipData::~QClipData()
{
    if (m_clipLines)
        free(m_clipLines);
    if (m_spans)
        free(m_spans);
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 4653, as _ZN9QSpanData11setupMatrixERK10QTransformi
inline void QSpanData::setupMatrix(const QTransform &matrix, int bilin)
{
    QTransform delta;
    // make sure we round off correctly in qdrawhelper.cpp
    delta.translate(1.0 / 65536, 1.0 / 65536);

    QTransform inv = (delta * matrix).inverted();
    m11 = inv.m11();
    m12 = inv.m12();
    m13 = inv.m13();
    m21 = inv.m21();
    m22 = inv.m22();
    m23 = inv.m23();
    m33 = inv.m33();
    dx = inv.dx();
    dy = inv.dy();
    txop = inv.type();
    bilinear = bilin;

    const bool affine = inv.isAffine();
    const qreal f1 = m11 * m11 + m21 * m21;
    const qreal f2 = m12 * m12 + m22 * m22;
    fast_matrix = affine
        && f1 < 1e4
        && f2 < 1e4
        && f1 > (1.0 / 65536)
        && f2 > (1.0 / 65536)
        && qAbs(dx) < 1e4
        && qAbs(dy) < 1e4;

    adjustSpanMethods();
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3968, as _ZN9QClipData11setClipRectERK5QRect
inline void QClipData::setClipRect(const QRect &rect)
{
    if (hasRectClip && rect == clipRect)
        return;

//    qDebug() << "setClipRect" << clipSpanHeight << count << allocated << rect;
    hasRectClip = true;
    hasRegionClip = false;
    clipRect = rect;

    xmin = rect.x();
    xmax = rect.x() + rect.width();
    ymin = qMin(rect.y(), clipSpanHeight);
    ymax = qMin(rect.y() + rect.height(), clipSpanHeight);

    if (m_spans) {
        free(m_spans);
        m_spans = nullptr;
    }

//    qDebug() << xmin << xmax << ymin << ymax;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3994, as _ZN9QClipData13setClipRegionERK7QRegion
inline void QClipData::setClipRegion(const QRegion &region)
{
    if (region.rectCount() == 1) {
        setClipRect(region.boundingRect());
        return;
    }

    hasRegionClip = true;
    hasRectClip = false;
    clipRegion = region;

    { // set bounding rect
        const QRect rect = region.boundingRect();
        xmin = rect.x();
        xmax = rect.x() + rect.width();
        ymin = rect.y();
        ymax = rect.y() + rect.height();
    }

    if (m_spans) {
        free(m_spans);
        m_spans = nullptr;
    }

}

//  from src/gui/painting/qpaintengine_raster.cpp, line 241, as _ZN25QRasterPaintEnginePrivateC1Ev
inline QRasterPaintEnginePrivate::QRasterPaintEnginePrivate() :
    QPaintEngineExPrivate(),
    cachedLines(0)
{
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3669, as _ZN25QRasterPaintEnginePrivate14updateClippingEv
inline void QRasterPaintEnginePrivate::updateClipping()
{
    Q_Q(QRasterPaintEngine);
    QRasterPaintEngineState *s = q->state();

    if (!s->clipEnabled)
        return;

    qrasterpaintengine_state_setNoClip(s);
    replayClipOperations();
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 863, as _ZN25QRasterPaintEnginePrivate9drawImageERK7QPointFRK6QImagePFvPhiPKhiiiiERK5QRectiSD_
inline void QRasterPaintEnginePrivate::drawImage(const QPointF &pt,
                                          const QImage &img,
                                          SrcOverBlendFunc func,
                                          const QRect &clip,
                                          int alpha,
                                          const QRect &sr)
{
    if (alpha == 0 || !clip.isValid())
        return;
    if (pt.x() > qreal(clip.right()) || pt.y() > qreal(clip.bottom()))
        return;
    if ((pt.x() + img.width()) < qreal(clip.left()) || (pt.y() + img.height()) < qreal(clip.top()))
        return;

    Q_ASSERT(img.depth() >= 8);

    qsizetype srcBPL = img.bytesPerLine();
    const uchar *srcBits = img.bits();
    int srcSize = img.depth() >> 3; // This is the part that is incompatible with lower than 8-bit..
    int iw = img.width();
    int ih = img.height();

    if (!sr.isEmpty()) {
        iw = sr.width();
        ih = sr.height();
        // Adjust the image according to the source offset...
        srcBits += ((sr.y() * srcBPL) + sr.x() * srcSize);
    }

    // adapt the x parameters
    int x = qRound(pt.x());
    int cx1 = clip.x();
    int cx2 = clip.x() + clip.width();
    if (x < cx1) {
        int d = cx1 - x;
        srcBits += srcSize * d;
        iw -= d;
        x = cx1;
    }
    if (x + iw > cx2) {
        int d = x + iw - cx2;
        iw -= d;
    }
    if (iw <= 0)
        return;

    // adapt the y parameters...
    int cy1 = clip.y();
    int cy2 = clip.y() + clip.height();
    int y = qRound(pt.y());
    if (y < cy1) {
        int d = cy1 - y;
        srcBits += srcBPL * d;
        ih -= d;
        y = cy1;
    }
    if (y + ih > cy2) {
        int d = y + ih - cy2;
        ih -= d;
    }
    if (ih <= 0)
        return;

    // call the blend function...
    int dstSize = rasterBuffer->bytesPerPixel();
    qsizetype dstBPL = rasterBuffer->bytesPerLine();
    func(rasterBuffer->buffer() + x * dstSize + y * dstBPL, dstBPL,
         srcBits, srcBPL,
         iw, ih,
         alpha);
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 935, as _ZN25QRasterPaintEnginePrivate9blitImageERK7QPointFRK6QImageRK5QRectS8_
inline void QRasterPaintEnginePrivate::blitImage(const QPointF &pt,
                                          const QImage &img,
                                          const QRect &clip,
                                          const QRect &sr)
{
    if (!clip.isValid())
        return;
    if (pt.x() > qreal(clip.right()) || pt.y() > qreal(clip.bottom()))
        return;
    if ((pt.x() + img.width()) < qreal(clip.left()) || (pt.y() + img.height()) < qreal(clip.top()))
        return;

    Q_ASSERT(img.depth() >= 8);

    qsizetype srcBPL = img.bytesPerLine();
    const uchar *srcBits = img.bits();
    int srcSize = img.depth() >> 3; // This is the part that is incompatible with lower than 8-bit..
    int iw = img.width();
    int ih = img.height();

    if (!sr.isEmpty()) {
        iw = sr.width();
        ih = sr.height();
        // Adjust the image according to the source offset...
        srcBits += ((sr.y() * srcBPL) + sr.x() * srcSize);
    }

    // adapt the x parameters
    int x = qRound(pt.x());
    int cx1 = clip.x();
    int cx2 = clip.x() + clip.width();
    if (x < cx1) {
        int d = cx1 - x;
        srcBits += srcSize * d;
        iw -= d;
        x = cx1;
    }
    if (x + iw > cx2) {
        int d = x + iw - cx2;
        iw -= d;
    }
    if (iw <= 0)
        return;

    // adapt the y parameters...
    int cy1 = clip.y();
    int cy2 = clip.y() + clip.height();
    int y = qRound(pt.y());
    if (y < cy1) {
        int d = cy1 - y;
        srcBits += srcBPL * d;
        ih -= d;
        y = cy1;
    }
    if (y + ih > cy2) {
        int d = y + ih - cy2;
        ih -= d;
    }
    if (ih <= 0)
        return;

    // blit..
    int dstSize = rasterBuffer->bytesPerPixel();
    qsizetype dstBPL = rasterBuffer->bytesPerLine();
    const uint *src = (const uint *) srcBits;
    uint *dst = reinterpret_cast<uint *>(rasterBuffer->buffer() + x * dstSize + y * dstBPL);

    const int len = iw * (qt_depthForFormat(rasterBuffer->format) >> 3);
    for (int y = 0; y < ih; ++y) {
        memcpy(dst, src, len);
        dst = (quint32 *)(((uchar *) dst) + dstBPL);
        src = (const quint32 *)(((const uchar *) src) + srcBPL);
    }
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2902, as _ZNK25QRasterPaintEnginePrivate22isUnclipped_normalizedERK5QRect
inline bool QRasterPaintEnginePrivate::isUnclipped_normalized(const QRect &r) const
{
    const QClipData *cl = clip();
    if (!cl) {
        // inline contains() for performance (we know the rects are normalized)
        const QRect &r1 = deviceRect;
        return (r.left() >= r1.left() && r.right() <= r1.right()
                && r.top() >= r1.top() && r.bottom() <= r1.bottom());
    }


    if (cl->hasRectClip) {
        // currently all painting functions clips to deviceRect internally
        if (cl->clipRect == deviceRect)
            return true;

        // inline contains() for performance (we know the rects are normalized)
        const QRect &r1 = cl->clipRect;
        return (r.left() >= r1.left() && r.right() <= r1.right()
                && r.top() >= r1.top() && r.bottom() <= r1.bottom());
    } else {
        return qt_region_strictContains(cl->clipRegion, r);
    }
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2927, as _ZNK25QRasterPaintEnginePrivate11isUnclippedERK5QRecti
inline bool QRasterPaintEnginePrivate::isUnclipped(const QRect &rect,
                                            int penWidth) const
{
    Q_Q(const QRasterPaintEngine);
    const QRasterPaintEngineState *s = q->state();
    const QClipData *cl = clip();
    QRect r = rect.normalized();
    if (!cl) {
        // inline contains() for performance (we know the rects are normalized)
        const QRect &r1 = deviceRect;
        return (r.left() >= r1.left() && r.right() <= r1.right()
                && r.top() >= r1.top() && r.bottom() <= r1.bottom());
    }


    // currently all painting functions that call this function clip to deviceRect internally
    if (cl->hasRectClip && cl->clipRect == deviceRect)
        return true;

    if (s->flags.antialiased)
        ++penWidth;

    if (penWidth > 0) {
        r.setX(r.x() - penWidth);
        r.setY(r.y() - penWidth);
        r.setWidth(r.width() + 2 * penWidth);
        r.setHeight(r.height() + 2 * penWidth);
    }

    if (cl->hasRectClip) {
        // inline contains() for performance (we know the rects are normalized)
        const QRect &r1 = cl->clipRect;
        return (r.left() >= r1.left() && r.right() <= r1.right()
                && r.top() >= r1.top() && r.bottom() <= r1.bottom());
    } else {
        return qt_region_strictContains(cl->clipRegion, r);
    }
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2966, as _ZNK25QRasterPaintEnginePrivate11isUnclippedERK6QRectFi
inline bool QRasterPaintEnginePrivate::isUnclipped(const QRectF &rect,
                                                   int penWidth) const
{
    const QRectF norm = rect.normalized();
    if (norm.left() <= qreal(INT_MIN) || norm.top() <= qreal(INT_MIN)
            || norm.right() > qreal(INT_MAX) || norm.bottom() > qreal(INT_MAX)
            || norm.width() > qreal(INT_MAX) || norm.height() > qreal(INT_MAX))
        return false;
    return isUnclipped(norm.toAlignedRect(), penWidth);
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2991, as _ZNK25QRasterPaintEnginePrivate10getPenFuncERK6QRectFPK9QSpanData
inline ProcessSpans
QRasterPaintEnginePrivate::getPenFunc(const QRectF &rect,
                                      const QSpanData *data) const
{
    Q_Q(const QRasterPaintEngine);
    const QRasterPaintEngineState *s = q->state();

    if (!s->flags.fast_pen && s->matrix.type() > QTransform::TxTranslate)
        return data->blend;
    const int penWidth = s->flags.fast_pen ? 1 : qCeil(s->lastPen.widthF());
    return isUnclipped(rect, penWidth) ? data->unclipped_blend : data->blend;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2977, as _ZNK25QRasterPaintEnginePrivate12getBrushFuncERK5QRectPK9QSpanData
inline ProcessSpans
QRasterPaintEnginePrivate::getBrushFunc(const QRect &rect,
                                        const QSpanData *data) const
{
    return isUnclipped(rect, 0) ? data->unclipped_blend : data->blend;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2984, as _ZNK25QRasterPaintEnginePrivate12getBrushFuncERK6QRectFPK9QSpanData
inline ProcessSpans
QRasterPaintEnginePrivate::getBrushFunc(const QRectF &rect,
                                        const QSpanData *data) const
{
    return isUnclipped(rect, 0) ? data->unclipped_blend : data->blend;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3681, as _ZN25QRasterPaintEnginePrivate21recalculateFastImagesEv
inline void QRasterPaintEnginePrivate::recalculateFastImages()
{
    Q_Q(QRasterPaintEngine);
    QRasterPaintEngineState *s = q->state();

    s->flags.fast_images = !(s->renderHints & QPainter::SmoothPixmapTransform)
                           && s->matrix.type() <= QTransform::TxShear;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3690, as _ZNK25QRasterPaintEnginePrivate23canUseFastImageBlendingEN8QPainter15CompositionModeERK6QImage
inline bool QRasterPaintEnginePrivate::canUseFastImageBlending(QPainter::CompositionMode mode, const QImage &image) const
{
    Q_Q(const QRasterPaintEngine);
    const QRasterPaintEngineState *s = q->state();

    return s->flags.fast_images
           && (mode == QPainter::CompositionMode_SourceOver
               || (mode == QPainter::CompositionMode_Source
                   && !image.hasAlphaChannel()));
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 2194, as local:qpaintengine_raster.cpp:isPixelAligned@2194
namespace {
inline bool isPixelAligned(const QRectF &rect)
    {
        return QRectF(rect.toRect()) == rect;
    }
}  // namespace

//  from src/gui/painting/qpaintengine_raster.cpp, line 4114, as local:qpaintengine_raster.cpp:qt_intersect_spans@4114
static int qt_intersect_spans(QT_FT_Span *&spans, int numSpans,
                              const QRect &clip)
{
    const int minx = clip.left();
    const int miny = clip.top();
    const int maxx = clip.right();
    const int maxy = clip.bottom();

    QT_FT_Span *end = spans + numSpans;
    while (spans < end) {
        if (spans->y >= miny)
            break;
        ++spans;
    }

    QT_FT_Span *s = spans;
    while (s < end) {
        if (s->y > maxy)
            break;
        if (s->x > maxx || s->x + s->len <= minx) {
            s->len = 0;
            ++s;
            continue;
        }
        if (s->x < minx) {
            s->len = qMin(s->len - (minx - s->x), maxx - minx + 1);
            s->x = minx;
        } else {
            s->len = qMin(s->len, (maxx - s->x + 1));
        }
        ++s;
    }

    return s - spans;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 4151, as local:qpaintengine_raster.cpp:qt_span_fill_clipRect
static void qt_span_fill_clipRect(int count, const QT_FT_Span *spans,
                                  void *userData)
{
    QSpanData *fillData = reinterpret_cast<QSpanData *>(userData);
    Q_ASSERT(fillData->blend && fillData->unclipped_blend);

    Q_ASSERT(fillData->clip);
    Q_ASSERT(!fillData->clip->clipRect.isEmpty());

    QT_FT_Span *s = const_cast<QT_FT_Span *>(spans);
    // hw: check if this const_cast<> is safe!!!
    count = qt_intersect_spans(s, count,
                               fillData->clip->clipRect);
    if (count > 0)
        fillData->unclipped_blend(count, s, fillData);
}

//  from src/gui/painting/qrasterizer.cpp, line 25, as local:qrasterizer.cpp:QScFixedToFloat
#define QScFixedToFloat(i) ((i) * (1./65536.))

//  from src/gui/painting/qrasterizer.cpp, line 26, as local:qrasterizer.cpp:FloatToQScFixed
#define FloatToQScFixed(i) (QScFixed)((i) * 65536.)

//  from src/gui/painting/qrasterizer.cpp, line 27, as local:qrasterizer.cpp:IntToQScFixed
#define IntToQScFixed(i) ((QScFixed)(i) * (1 << 16))

//  from src/gui/painting/qrasterizer.cpp, line 29, as local:qrasterizer.cpp:QScFixedFactor
#define QScFixedFactor 65536

//  from src/gui/painting/qrasterizer.cpp, line 30, as local:qrasterizer.cpp:FTPosToQScFixed
#define FTPosToQScFixed(i) ((QScFixed)(i) * (1 << 10))

//  from src/gui/painting/qrasterizer.cpp, line 32, as local:qrasterizer.cpp:QScFixedMultiply
#define QScFixedMultiply(x, y) (QScFixed)((qlonglong(x) * qlonglong(y)) >> 16)

//  from src/gui/painting/qrasterizer.cpp, line 33, as local:qrasterizer.cpp:QScFixedFastMultiply
#define QScFixedFastMultiply(x, y) (((x) * (y)) >> 16)

//  from src/gui/painting/qrasterizer.cpp, line 46, as local:qrasterizer.cpp:QSpanBuffer
class QSpanBuffer {
public:
    QSpanBuffer(ProcessSpans blend, void *data, const QRect &clipRect)
        : m_spanCount(0)
        , m_blend(blend)
        , m_data(data)
        , m_clipRect(clipRect)
    {
    }

    ~QSpanBuffer()
    {
        flushSpans();
    }

    void addSpan(int x, int len, int y, int coverage)
    {
        if (!coverage || !len)
            return;

        Q_ASSERT(coverage >= 0 && coverage <= 255);
        Q_ASSERT(y >= m_clipRect.top());
        Q_ASSERT(y <= m_clipRect.bottom());
        Q_ASSERT(x >= m_clipRect.left());
        Q_ASSERT(x + int(len) - 1 <= m_clipRect.right());

        m_spans[m_spanCount].x = x;
        m_spans[m_spanCount].len = len;
        m_spans[m_spanCount].y = y;
        m_spans[m_spanCount].coverage = coverage;

        if (++m_spanCount == SPAN_BUFFER_SIZE)
            flushSpans();
    }

private:
    void flushSpans()
    {
        m_blend(m_spanCount, m_spans, m_data);
        m_spanCount = 0;
    }

    QT_FT_Span m_spans[SPAN_BUFFER_SIZE];
    int m_spanCount;

    ProcessSpans m_blend;
    void *m_data;

    QRect m_clipRect;
};

//  from src/gui/painting/qrasterizer.cpp, line 98, as local:qrasterizer.cpp:QScanConverter
class QScanConverter
{
public:
    QScanConverter();
    ~QScanConverter();

    void begin(int top, int bottom, int left, int right,
               Qt::FillRule fillRule, QSpanBuffer *spanBuffer);
    void end();

    void mergeCurve(const QT_FT_Vector &a, const QT_FT_Vector &b,
                    const QT_FT_Vector &c, const QT_FT_Vector &d);
    void mergeLine(QT_FT_Vector a, QT_FT_Vector b);

    struct Line
    {
        QScFixed x;
        QScFixed delta;

        int top, bottom;

        int winding;
    };

private:
    struct Intersection
    {
        int x;
        int winding;

        int left, right;
    };

    inline bool clip(QScFixed &xFP, int &iTop, int &iBottom, QScFixed slopeFP, QScFixed edgeFP, int winding);
    inline void mergeIntersection(Intersection *head, const Intersection &isect);

    void prepareChunk();

    void emitNode(const Intersection *node);
    void emitSpans(int chunk);

    inline void allocate(int size);

    QDataBuffer<Line> m_lines;

    int m_alloc;
    int m_size;

    int m_top;
    int m_bottom;

    QScFixed m_leftFP;
    QScFixed m_rightFP;

    int m_fillRuleMask;

    int m_x;
    int m_y;
    int m_winding;

    Intersection *m_intersections;

    QSpanBuffer *m_spanBuffer;

    QDataBuffer<Line *> m_active;

    template <bool AllVertical>
    void scanConvert();
};

//  from src/gui/painting/qrasterizer.cpp, line 168, as local:qrasterizer.cpp:QRasterizerPrivate
class QRasterizerPrivate
{
public:
    bool antialiased;
    ProcessSpans blend;
    void *data;
    QRect clipRect;

    QScanConverter scanConverter;
};

//  from src/gui/painting/qrasterizer.cpp, line 598, as _ZN11QRasterizerD1Ev
//  (moved by hand below QRasterizerPrivate, 2026-12-05)
inline QRasterizer::~QRasterizer()
{
    delete d;
}

//  from src/gui/painting/qrasterizer.cpp, line 188, as local:qrasterizer.cpp:QScanConverter::~QScanConverter
inline QScanConverter::~QScanConverter()
{
    if (m_intersections)
        free(m_intersections);
}

//  from src/gui/painting/qrasterizer.cpp, line 194, as local:qrasterizer.cpp:QScanConverter::begin
inline void QScanConverter::begin(int top, int bottom, int left, int right,
                           Qt::FillRule fillRule,
                           QSpanBuffer *spanBuffer)
{
    m_top = top;
    m_bottom = bottom;
    m_leftFP = IntToQScFixed(left);
    m_rightFP = IntToQScFixed(right + 1);

    m_lines.reset();

    m_fillRuleMask = fillRule == Qt::WindingFill ? ~0x0 : 0x1;
    m_spanBuffer = spanBuffer;
}

//  from src/gui/painting/qrasterizer.cpp, line 209, as local:qrasterizer.cpp:QScanConverter::prepareChunk
inline void QScanConverter::prepareChunk()
{
    m_size = CHUNK_SIZE;

    allocate(CHUNK_SIZE);
    memset(m_intersections, 0, CHUNK_SIZE * sizeof(Intersection));
}

//  from src/gui/painting/qrasterizer.cpp, line 217, as local:qrasterizer.cpp:QScanConverter::emitNode
inline void QScanConverter::emitNode(const Intersection *node)
{
tail_call:
    if (node->left)
        emitNode(node + node->left);

    if (m_winding & m_fillRuleMask)
        m_spanBuffer->addSpan(m_x, node->x - m_x, m_y, 0xff);

    m_x = node->x;
    m_winding += node->winding;

    if (node->right) {
        node += node->right;
        goto tail_call;
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 235, as local:qrasterizer.cpp:QScanConverter::emitSpans
inline void QScanConverter::emitSpans(int chunk)
{
    for (int dy = 0; dy < CHUNK_SIZE; ++dy) {
        m_x = 0;
        m_y = chunk + dy;
        m_winding = 0;

        emitNode(&m_intersections[dy]);
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 272, as local:qrasterizer.cpp:QScanConverter::scanConvert
inline template <bool AllVertical>
void QScanConverter::scanConvert()
{
    if (!m_lines.size()) {
        m_active.reset();
        return;
    }
    constexpr auto topOrder = [](const Line &a, const Line &b) {
        return a.top < b.top;
    };
    constexpr auto xOrder = [](const Line *a, const Line *b) {
        return a->x < b->x;
    };

    std::sort(m_lines.data(), m_lines.data() + m_lines.size(), topOrder);
    int line = 0;
    for (int y = m_lines.first().top; y <= m_bottom; ++y) {
        for (; line < m_lines.size() && m_lines.at(line).top == y; ++line) {
            // add node to active list
            if constexpr(AllVertical) {
                QScanConverter::Line *l = &m_lines.at(line);
                m_active.resize(m_active.size() + 1);
                int j;
                for (j = m_active.size() - 2; j >= 0 && xOrder(l, m_active.at(j)); --j)
                    m_active.at(j+1) = m_active.at(j);
                m_active.at(j+1) = l;
            } else {
                m_active << &m_lines.at(line);
            }
        }

        int numActive = m_active.size();
        if constexpr(!AllVertical) {
            // use insertion sort instead of std::sort, as the active edge list is quite small
            // and in the average case already sorted
            for (int i = 1; i < numActive; ++i) {
                QScanConverter::Line *l = m_active.at(i);
                int j;
                for (j = i-1; j >= 0 && xOrder(l, m_active.at(j)); --j)
                    m_active.at(j+1) = m_active.at(j);
                m_active.at(j+1) = l;
            }
        }

        int x = 0;
        int winding = 0;
        for (int i = 0; i < numActive; ++i) {
            QScanConverter::Line *node = m_active.at(i);

            const int current = QScFixedToInt(node->x);
            if (winding & m_fillRuleMask)
                m_spanBuffer->addSpan(x, current - x, y, 0xff);

            x = current;
            winding += node->winding;

            if (node->bottom == y) {
                // remove node from active list
                for (int j = i; j < numActive - 1; ++j)
                    m_active.at(j) = m_active.at(j+1);

                m_active.resize(--numActive);
                --i;
            } else {
                if constexpr(!AllVertical)
                    node->x += node->delta;
            }
        }
    }
    m_active.reset();
}

//  from src/gui/painting/qrasterizer.cpp, line 411, as local:qrasterizer.cpp:QScanConverter::allocate
inline void QScanConverter::allocate(int size)
{
    if (m_alloc < size) {
        int newAlloc = qMax(size, 2 * m_alloc);
        m_intersections = q_check_ptr((Intersection *)realloc(m_intersections, newAlloc * sizeof(Intersection)));
        m_alloc = newAlloc;
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 420, as local:qrasterizer.cpp:QScanConverter::mergeIntersection
inline void QScanConverter::mergeIntersection(Intersection *it, const Intersection &isect)
{
    Intersection *current = it;

    while (isect.x != current->x) {
        int &next = isect.x < current->x ? current->left : current->right;
        if (next)
            current += next;
        else {
            Intersection *last = m_intersections + m_size;
            next = last - current;
            *last = isect;
            ++m_size;
            return;
        }
    }

    current->winding += isect.winding;
}

//  from src/gui/painting/qrasterizer.cpp, line 440, as local:qrasterizer.cpp:QScanConverter::mergeCurve
inline void QScanConverter::mergeCurve(const QT_FT_Vector &pa, const QT_FT_Vector &pb,
                                const QT_FT_Vector &pc, const QT_FT_Vector &pd)
{
    // make room for 32 splits
    QT_FT_Vector beziers[4 + 3 * 32];

    QT_FT_Vector *b = beziers;

    b[0] = pa;
    b[1] = pb;
    b[2] = pc;
    b[3] = pd;

    const QT_FT_Pos flatness = 16;

    while (b >= beziers) {
        QT_FT_Vector delta = { b[3].x - b[0].x, b[3].y - b[0].y };
        QT_FT_Pos l = qAbs(delta.x) + qAbs(delta.y);

        bool belowThreshold;
        if (l > 64) {
            qlonglong d2 = qAbs(qlonglong(b[1].x-b[0].x) * qlonglong(delta.y) -
                                qlonglong(b[1].y-b[0].y) * qlonglong(delta.x));
            qlonglong d3 = qAbs(qlonglong(b[2].x-b[0].x) * qlonglong(delta.y) -
                                qlonglong(b[2].y-b[0].y) * qlonglong(delta.x));

            qlonglong d = d2 + d3;

            belowThreshold = (d <= qlonglong(flatness) * qlonglong(l));
        } else {
            QT_FT_Pos d = qAbs(b[0].x-b[1].x) + qAbs(b[0].y-b[1].y) +
                          qAbs(b[0].x-b[2].x) + qAbs(b[0].y-b[2].y);

            belowThreshold = (d <= flatness);
        }

        if (belowThreshold || b == beziers + 3 * 32) {
            mergeLine(b[0], b[3]);
            b -= 3;
            continue;
        }

        split(b);
        b += 3;
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 487, as local:qrasterizer.cpp:QScanConverter::clip
inline bool QScanConverter::clip(QScFixed &xFP, int &iTop, int &iBottom, QScFixed slopeFP, QScFixed edgeFP, int winding)
{
    bool right = edgeFP == m_rightFP;

    if (xFP == edgeFP) {
        if ((slopeFP > 0) ^ right)
            return false;
        else {
            Line line = { edgeFP, 0, iTop, iBottom, winding };
            m_lines.add(line);
            return true;
        }
    }

    QScFixed lastFP = xFP + slopeFP * (iBottom - iTop);

    if (lastFP == edgeFP) {
        if ((slopeFP < 0) ^ right)
            return false;
        else {
            Line line = { edgeFP, 0, iTop, iBottom, winding };
            m_lines.add(line);
            return true;
        }
    }

    // does line cross edge?
    if ((lastFP < edgeFP) ^ (xFP < edgeFP)) {
        QScFixed deltaY = QScFixed((edgeFP - xFP) / QScFixedToFloat(slopeFP));

        if ((xFP < edgeFP) ^ right) {
            // top segment needs to be clipped
            int iHeight = QScFixedToInt(deltaY + 1);
            int iMiddle = iTop + iHeight;

            Line line = { edgeFP, 0, iTop, iMiddle, winding };
            m_lines.add(line);

            if (iMiddle != iBottom) {
                xFP += slopeFP * (iHeight + 1);
                iTop = iMiddle + 1;
            } else
                return true;
        } else {
            // bottom segment needs to be clipped
            int iHeight = QScFixedToInt(deltaY);
            int iMiddle = iTop + iHeight;

            if (iMiddle != iBottom) {
                Line line = { edgeFP, 0, iMiddle + 1, iBottom, winding };
                m_lines.add(line);

                iBottom = iMiddle;
            }
        }
        return false;
    } else if ((xFP < edgeFP) ^ right) {
        Line line = { edgeFP, 0, iTop, iBottom, winding };
        m_lines.add(line);
        return true;
    }

    return false;
}

//  from src/gui/painting/qrasterizer.cpp, line 552, as local:qrasterizer.cpp:QScanConverter::mergeLine
inline void QScanConverter::mergeLine(QT_FT_Vector a, QT_FT_Vector b)
{
    int winding = 1;

    if (a.y > b.y) {
        qSwap(a, b);
        winding = -1;
    }

    int iTop = qMax(m_top, int((a.y + 32) >> 6));
    int iBottom = qMin(m_bottom, int((b.y - 32) >> 6));

    if (iTop <= iBottom) {
        QScFixed aFP = QScFixedFactor/2 + FTPosToQScFixed(a.x);

        if (b.x == a.x) {
            Line line = { qBound(m_leftFP, aFP, m_rightFP), 0, iTop, iBottom, winding };
            m_lines.add(line);
        } else {
            const qreal slope = (b.x - a.x) / qreal(b.y - a.y);

            const QScFixed slopeFP = FloatToQScFixed(slope);

            QScFixed xFP = aFP + QScFixedMultiply(slopeFP,
                                                  IntToQScFixed(iTop)
                                                  + QScFixedFactor/2 - FTPosToQScFixed(a.y));

            if (clip(xFP, iTop, iBottom, slopeFP, m_leftFP, winding))
                return;

            if (clip(xFP, iTop, iBottom, slopeFP, m_rightFP, winding))
                return;

            Q_ASSERT(xFP >= m_leftFP);

            Line line = { xFP, slopeFP, iTop, iBottom, winding };
            m_lines.add(line);
        }
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 619, as local:qrasterizer.cpp:intersectPixelFP
static QScFixed intersectPixelFP(int x, QScFixed top, QScFixed bottom, QScFixed leftIntersectX, QScFixed rightIntersectX, QScFixed slope, QScFixed invSlope)
{
    QScFixed leftX = IntToQScFixed(x);
    QScFixed rightX = IntToQScFixed(x) + QScFixedFactor;

    QScFixed leftIntersectY, rightIntersectY;
    auto computeIntersectY = [&]() {
        if (slope > 0) {
            leftIntersectY = top + QScFixedMultiply(leftX - leftIntersectX, invSlope);
            rightIntersectY = leftIntersectY + invSlope;
        } else {
            leftIntersectY = top + QScFixedMultiply(leftX - rightIntersectX, invSlope);
            rightIntersectY = leftIntersectY + invSlope;
        }
    };

    if (leftIntersectX >= leftX && rightIntersectX <= rightX) {
        return QScFixedMultiply(bottom - top, leftIntersectX - leftX + ((rightIntersectX - leftIntersectX) >> 1));
    } else if (leftIntersectX >= rightX) {
        return bottom - top;
    } else if (leftIntersectX >= leftX) {
        computeIntersectY();
        if (slope > 0) {
            return (bottom - top) - QScFixedFastMultiply((rightX - leftIntersectX) >> 1, rightIntersectY - top);
        } else {
            return (bottom - top) - QScFixedFastMultiply((rightX - leftIntersectX) >> 1, bottom - rightIntersectY);
        }
    } else if (rightIntersectX <= leftX) {
        return 0;
    } else if (rightIntersectX <= rightX) {
        computeIntersectY();
        if (slope > 0) {
            return QScFixedFastMultiply((rightIntersectX - leftX) >> 1, bottom - leftIntersectY);
        } else {
            return QScFixedFastMultiply((rightIntersectX - leftX) >> 1, leftIntersectY - top);
        }
    } else {
        computeIntersectY();
        if (slope > 0) {
            return (bottom - rightIntersectY) + ((rightIntersectY - leftIntersectY) >> 1);
        } else {
            return (rightIntersectY - top) + ((leftIntersectY - rightIntersectY) >> 1);
        }
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 665, as local:qrasterizer.cpp:q26Dot6Compare
static inline bool q26Dot6Compare(qreal p1, qreal p2)
{
    return int((p2  - p1) * 64.) == 0;
}

//  from src/gui/painting/qrasterizer.cpp, line 670, as local:qrasterizer.cpp:snapTo26Dot6Grid
static inline QPointF snapTo26Dot6Grid(const QPointF &p)
{
    return QPointF(std::floor(p.x() * 64) * (1 / qreal(64)),
                   std::floor(p.y() * 64) * (1 / qreal(64)));
}

//  from src/gui/painting/qrasterizer.cpp, line 684, as local:qrasterizer.cpp:qSafeDivide
static inline qreal qSafeDivide(qreal x, qreal y)
{
    if (y == 0)
        return x > 0 ? 1e20 : -1e20;
    return x / y;
}

//  from src/gui/painting/qrasterizer.cpp, line 695, as local:qrasterizer.cpp:qSafeFloatToQScFixed
static inline QScFixed qSafeFloatToQScFixed(qreal x)
{
    qreal tmp = x * QScFixedFactor;
#if Q_PROCESSOR_WORDSIZE == 8
    if (tmp > qreal(INT_MAX) * QScFixedFactor)
        return QScFixed(INT_MAX) * QScFixedFactor;
    else if (tmp < qreal(INT_MIN) * QScFixedFactor)
        return QScFixed(INT_MIN) * QScFixedFactor;
#else
    if (tmp > qreal(INT_MAX))
        return INT_MAX;
    else if (tmp < qreal(INT_MIN))
        return -INT_MAX;
#endif
    return QScFixed(tmp);
}

//  from src/gui/painting/qrasterizer.cpp, line 713, as local:qrasterizer.cpp:qClipLine
static inline bool qClipLine(QPointF *pt1, QPointF *pt2, const QRectF &clip)
{
    qreal &x1 = pt1->rx();
    qreal &y1 = pt1->ry();
    qreal &x2 = pt2->rx();
    qreal &y2 = pt2->ry();

    if (!qIsFinite(x1) || !qIsFinite(y1) || !qIsFinite(x2) || !qIsFinite(y2))
        return true;

    const qreal xmin = clip.left();
    const qreal xmax = clip.right();
    const qreal ymin = clip.top();
    const qreal ymax = clip.bottom();

    if (x1 < xmin) {
        if (x2 <= xmin)
            return true;
        y1 += (y2 - y1) / (x2 - x1) * (xmin - x1);
        x1 = xmin;
    } else if (x1 > xmax) {
        if (x2 >= xmax)
            return true;
        y1 += (y2 - y1) / (x2 - x1) * (xmax - x1);
        x1 = xmax;
    }
    if (x2 < xmin) {
        y2 += (y2 - y1) / (x2 - x1) * (xmin - x2);
        x2 = xmin;
    } else if (x2 > xmax) {
        y2 += (y2 - y1) / (x2 - x1) * (xmax - x2);
        x2 = xmax;
    }

    if (y1 < ymin) {
        if (y2 <= ymin)
            return true;
        x1 += (x2 - x1) / (y2 - y1) * (ymin - y1);
        y1 = ymin;
    } else if (y1 > ymax) {
        if (y2 >= ymax)
            return true;
        x1 += (x2 - x1) / (y2 - y1) * (ymax - y1);
        y1 = ymax;
    }
    if (y2 < ymin) {
        x2 += (x2 - x1) / (y2 - y1) * (ymin - y2);
        y2 = ymin;
    } else if (y2 > ymax) {
        x2 += (x2 - x1) / (y2 - y1) * (ymax - y2);
        y2 = ymax;
    }

    return false;
}

//  from src/gui/painting/qrasterizer.cpp, line 769, as _ZN11QRasterizer13rasterizeLineERK7QPointFS2_db
inline void QRasterizer::rasterizeLine(const QPointF &a, const QPointF &b, qreal width, bool squareCap)
{
    if (a == b || !(width > 0.0) || d->clipRect.isEmpty())
        return;

    QPointF pa = a;
    QPointF pb = b;

    if (squareCap) {
        QPointF delta = pb - pa;
        pa -= (0.5f * width) * delta;
        pb += (0.5f * width) * delta;
    }

    QPointF offs = QPointF(qAbs(b.y() - a.y()), qAbs(b.x() - a.x())) * width * 0.5;
    const QRectF clip(d->clipRect.topLeft() - offs, d->clipRect.bottomRight() + QPoint(1, 1) + offs);
    if (qClipLine(&pa, &pb, clip))
        return;

    {
        // old delta
        const QPointF d0 = a - b;
        const qreal w0 = d0.x() * d0.x() + d0.y() * d0.y();

        // new delta
        const QPointF d = pa - pb;
        const qreal w = d.x() * d.x() + d.y() * d.y();

        if (w == 0)
            return;

        // adjust width which is given relative to |b - a|
        width *= qSqrt(w0 / w);
    }

    QSpanBuffer buffer(d->blend, d->data, d->clipRect);

    if (q26Dot6Compare(pa.y(), pb.y())) {
        const qreal x = (pa.x() + pb.x()) * 0.5f;
        const qreal dx = qAbs(pb.x() - pa.x()) * 0.5f;

        const qreal y = pa.y();
        const qreal dy = width * dx;

        pa = QPointF(x, y - dy);
        pb = QPointF(x, y + dy);

        width = 1 / width;
    }

    if (q26Dot6Compare(pa.x(), pb.x())) {
        if (pa.y() > pb.y())
            qSwap(pa, pb);

        const qreal dy = pb.y() - pa.y();
        const qreal halfWidth = 0.5f * width * dy;

        qreal left = pa.x() - halfWidth;
        qreal right = pa.x() + halfWidth;

        left = qBound(qreal(d->clipRect.left()), left, qreal(d->clipRect.right() + 1));
        right = qBound(qreal(d->clipRect.left()), right, qreal(d->clipRect.right() + 1));

        pa.ry() = qBound(qreal(d->clipRect.top()), pa.y(), qreal(d->clipRect.bottom() + 1));
        pb.ry() = qBound(qreal(d->clipRect.top()), pb.y(), qreal(d->clipRect.bottom() + 1));

        if (q26Dot6Compare(left, right) || q26Dot6Compare(pa.y(), pb.y()))
            return;

        if (d->antialiased) {
            const int iLeft = int(left);
            const int iRight = int(right);
            const QScFixed leftWidth = IntToQScFixed(iLeft + 1)
                                       - qSafeFloatToQScFixed(left);
            const QScFixed rightWidth = qSafeFloatToQScFixed(right)
                                        - IntToQScFixed(iRight);

            QScFixed coverage[3];
            int x[3];
            int len[3];

            int n = 1;
            if (iLeft == iRight) {
                if (leftWidth == QScFixedFactor)
                    coverage[0] = rightWidth * 255;
                else
                    coverage[0] = (rightWidth + leftWidth - QScFixedFactor) * 255;
                x[0] = iLeft;
                len[0] = 1;
            } else {
                coverage[0] = leftWidth * 255;
                x[0] = iLeft;
                len[0] = 1;
                if (leftWidth == QScFixedFactor) {
                    len[0] = iRight - iLeft;
                } else if (iRight - iLeft > 1) {
                    coverage[1] = IntToQScFixed(255);
                    x[1] = iLeft + 1;
                    len[1] = iRight - iLeft - 1;
                    ++n;
                }
                if (rightWidth) {
                    coverage[n] = rightWidth * 255;
                    x[n] = iRight;
                    len[n] = 1;
                    ++n;
                }
            }

            const QScFixed iTopFP = IntToQScFixed(int(pa.y()));
            const QScFixed iBottomFP = IntToQScFixed(int(pb.y()));
            const QScFixed yPa = qSafeFloatToQScFixed(pa.y());
            const QScFixed yPb = qSafeFloatToQScFixed(pb.y());
            for (QScFixed yFP = iTopFP; yFP <= iBottomFP; yFP += QScFixedFactor) {
                const QScFixed rowHeight = qMin(yFP + QScFixedFactor, yPb)
                                           - qMax(yFP, yPa);
                const int y = QScFixedToInt(yFP);
                if (y > d->clipRect.bottom())
                    break;
                for (int i = 0; i < n; ++i) {
                    buffer.addSpan(x[i], len[i], y,
                                   QScFixedToInt(QScFixedMultiply(rowHeight, coverage[i])));
                }
            }
        } else { // aliased
            int iTop = int(pa.y() + 0.5f);
            int iBottom = pb.y() < 0.5f ? -1 : int(pb.y() - 0.5f);
            int iLeft = int(left + 0.5f);
            int iRight = right < 0.5f ? -1 : int(right - 0.5f);

            int iWidth = iRight - iLeft + 1;
            for (int y = iTop; y <= iBottom; ++y)
                buffer.addSpan(iLeft, iWidth, y, 255);
        }
    } else {
        if (pa.y() > pb.y())
            qSwap(pa, pb);

        QPointF delta = pb - pa;
        delta *= 0.5f * width;
        const QPointF perp(delta.y(), -delta.x());

        QPointF top;
        QPointF left;
        QPointF right;
        QPointF bottom;

        if (pa.x() < pb.x()) {
            top = pa + perp;
            left = pa - perp;
            right = pb + perp;
            bottom = pb - perp;
        } else {
            top = pa - perp;
            left = pb - perp;
            right = pa + perp;
            bottom = pb + perp;
        }

        top = snapTo26Dot6Grid(top);
        bottom = snapTo26Dot6Grid(bottom);
        left = snapTo26Dot6Grid(left);
        right = snapTo26Dot6Grid(right);

        const qreal topBound = qBound(qreal(d->clipRect.top()), top.y(), qreal(d->clipRect.bottom()));
        const qreal bottomBound = qBound(qreal(d->clipRect.top()), bottom.y(), qreal(d->clipRect.bottom()));

        const QPointF topLeftEdge = left - top;
        const QPointF topRightEdge = right - top;
        const QPointF bottomLeftEdge = bottom - left;
        const QPointF bottomRightEdge = bottom - right;

        const qreal topLeftSlope = qSafeDivide(topLeftEdge.x(), topLeftEdge.y());
        const qreal bottomLeftSlope = qSafeDivide(bottomLeftEdge.x(), bottomLeftEdge.y());

        const qreal topRightSlope = qSafeDivide(topRightEdge.x(), topRightEdge.y());
        const qreal bottomRightSlope = qSafeDivide(bottomRightEdge.x(), bottomRightEdge.y());

        const QScFixed topLeftSlopeFP = qSafeFloatToQScFixed(topLeftSlope);
        const QScFixed topRightSlopeFP = qSafeFloatToQScFixed(topRightSlope);

        const QScFixed bottomLeftSlopeFP = qSafeFloatToQScFixed(bottomLeftSlope);
        const QScFixed bottomRightSlopeFP = qSafeFloatToQScFixed(bottomRightSlope);

        const QScFixed invTopLeftSlopeFP = qSafeFloatToQScFixed(qSafeDivide(1, topLeftSlope));
        const QScFixed invTopRightSlopeFP = qSafeFloatToQScFixed(qSafeDivide(1, topRightSlope));

        const QScFixed invBottomLeftSlopeFP = qSafeFloatToQScFixed(qSafeDivide(1, bottomLeftSlope));
        const QScFixed invBottomRightSlopeFP = qSafeFloatToQScFixed(qSafeDivide(1, bottomRightSlope));

        if (d->antialiased) {
            const QScFixed iTopFP = IntToQScFixed(int(topBound));
            const QScFixed iLeftFP = IntToQScFixed(int(left.y()));
            const QScFixed iRightFP = IntToQScFixed(int(right.y()));
            const QScFixed iBottomFP = IntToQScFixed(int(bottomBound));

            QScFixed leftIntersectAf = qSafeFloatToQScFixed(top.x() + (int(topBound) - top.y()) * topLeftSlope);
            QScFixed rightIntersectAf = qSafeFloatToQScFixed(top.x() + (int(topBound) - top.y()) * topRightSlope);
            QScFixed leftIntersectBf = 0;
            QScFixed rightIntersectBf = 0;

            if (iLeftFP < iTopFP)
                leftIntersectBf = qSafeFloatToQScFixed(left.x() + (int(topBound) - left.y()) * bottomLeftSlope);

            if (iRightFP < iTopFP)
                rightIntersectBf = qSafeFloatToQScFixed(right.x() + (int(topBound) - right.y()) * bottomRightSlope);

            QScFixed rowTop, rowBottomLeft, rowBottomRight, rowTopLeft, rowTopRight, rowBottom;
            QScFixed topLeftIntersectAf, topLeftIntersectBf, topRightIntersectAf, topRightIntersectBf;
            QScFixed bottomLeftIntersectAf, bottomLeftIntersectBf, bottomRightIntersectAf, bottomRightIntersectBf;

            int leftMin, leftMax, rightMin, rightMax;

            const QScFixed yTopFP = qSafeFloatToQScFixed(top.y());
            const QScFixed yLeftFP = qSafeFloatToQScFixed(left.y());
            const QScFixed yRightFP = qSafeFloatToQScFixed(right.y());
            const QScFixed yBottomFP = qSafeFloatToQScFixed(bottom.y());

            rowTop = qMax(iTopFP, yTopFP);
            topLeftIntersectAf = leftIntersectAf +
                                 QScFixedMultiply(topLeftSlopeFP, rowTop - iTopFP);
            topRightIntersectAf = rightIntersectAf +
                                  QScFixedMultiply(topRightSlopeFP, rowTop - iTopFP);

            QScFixed yFP = iTopFP;
            while (yFP <= iBottomFP) {
                rowBottomLeft = qMin(yFP + QScFixedFactor, yLeftFP);
                rowBottomRight = qMin(yFP + QScFixedFactor, yRightFP);
                rowTopLeft = qMax(yFP, yLeftFP);
                rowTopRight = qMax(yFP, yRightFP);
                rowBottom = qMin(yFP + QScFixedFactor, yBottomFP);

                if (yFP == iLeftFP) {
                    const int y = QScFixedToInt(yFP);
                    leftIntersectBf = qSafeFloatToQScFixed(left.x() + (y - left.y()) * bottomLeftSlope);
                    topLeftIntersectBf = leftIntersectBf + QScFixedMultiply(bottomLeftSlopeFP, rowTopLeft - yFP);
                    bottomLeftIntersectAf = leftIntersectAf + QScFixedMultiply(topLeftSlopeFP, rowBottomLeft - yFP);
                } else {
                    topLeftIntersectBf = leftIntersectBf;
                    bottomLeftIntersectAf = leftIntersectAf + topLeftSlopeFP;
                }

                if (yFP == iRightFP) {
                    const int y = QScFixedToInt(yFP);
                    rightIntersectBf = qSafeFloatToQScFixed(right.x() + (y - right.y()) * bottomRightSlope);
                    topRightIntersectBf = rightIntersectBf + QScFixedMultiply(bottomRightSlopeFP, rowTopRight - yFP);
                    bottomRightIntersectAf = rightIntersectAf + QScFixedMultiply(topRightSlopeFP, rowBottomRight - yFP);
                } else {
                    topRightIntersectBf = rightIntersectBf;
                    bottomRightIntersectAf = rightIntersectAf + topRightSlopeFP;
                }

                if (yFP == iBottomFP) {
                    bottomLeftIntersectBf = leftIntersectBf + QScFixedMultiply(bottomLeftSlopeFP, rowBottom - yFP);
                    bottomRightIntersectBf = rightIntersectBf + QScFixedMultiply(bottomRightSlopeFP, rowBottom - yFP);
                } else {
                    bottomLeftIntersectBf = leftIntersectBf + bottomLeftSlopeFP;
                    bottomRightIntersectBf = rightIntersectBf + bottomRightSlopeFP;
                }

                if (yFP < iLeftFP) {
                    leftMin = QScFixedToInt(bottomLeftIntersectAf);
                    leftMax = QScFixedToInt(topLeftIntersectAf);
                } else if (yFP == iLeftFP) {
                    leftMin = QScFixedToInt(qMax(bottomLeftIntersectAf, topLeftIntersectBf));
                    leftMax = QScFixedToInt(qMax(topLeftIntersectAf, bottomLeftIntersectBf));
                } else {
                    leftMin = QScFixedToInt(topLeftIntersectBf);
                    leftMax = QScFixedToInt(bottomLeftIntersectBf);
                }

                leftMin = qBound(d->clipRect.left(), leftMin, d->clipRect.right());
                leftMax = qBound(d->clipRect.left(), leftMax, d->clipRect.right());

                if (yFP < iRightFP) {
                    rightMin = QScFixedToInt(topRightIntersectAf);
                    rightMax = QScFixedToInt(bottomRightIntersectAf);
                } else if (yFP == iRightFP) {
                    rightMin = QScFixedToInt(qMin(topRightIntersectAf, bottomRightIntersectBf));
                    rightMax = QScFixedToInt(qMin(bottomRightIntersectAf, topRightIntersectBf));
                } else {
                    rightMin = QScFixedToInt(bottomRightIntersectBf);
                    rightMax = QScFixedToInt(topRightIntersectBf);
                }

                rightMin = qBound(d->clipRect.left(), rightMin, d->clipRect.right());
                rightMax = qBound(d->clipRect.left(), rightMax, d->clipRect.right());

                if (leftMax > rightMax)
                    leftMax = rightMax;
                if (rightMin < leftMin)
                    rightMin = leftMin;

                QScFixed rowHeight = rowBottom - rowTop;

                int x = leftMin;
                while (x <= leftMax) {
                    QScFixed excluded = 0;

                    if (yFP <= iLeftFP && rowBottomLeft > rowTop)
                        excluded += intersectPixelFP(x, rowTop, rowBottomLeft,
                                                     bottomLeftIntersectAf, topLeftIntersectAf,
                                                     topLeftSlopeFP, invTopLeftSlopeFP);
                    if (yFP >= iLeftFP && rowBottom > rowTopLeft)
                        excluded += intersectPixelFP(x, rowTopLeft, rowBottom,
                                                     topLeftIntersectBf, bottomLeftIntersectBf,
                                                     bottomLeftSlopeFP, invBottomLeftSlopeFP);
                    if (x >= rightMin) {
                        if (yFP <= iRightFP && rowBottomRight > rowTop)
                            excluded += (rowBottomRight - rowTop) - intersectPixelFP(x, rowTop, rowBottomRight,
                                                                                     topRightIntersectAf, bottomRightIntersectAf,
                                                                                     topRightSlopeFP, invTopRightSlopeFP);
                        if (yFP >= iRightFP && rowBottom > rowTopRight)
                            excluded += (rowBottom - rowTopRight) - intersectPixelFP(x, rowTopRight, rowBottom,
                                                                                     bottomRightIntersectBf, topRightIntersectBf,
                                                                                     bottomRightSlopeFP, invBottomRightSlopeFP);
                    }

                    Q_ASSERT(excluded >= 0 && excluded <= rowHeight);
                    QScFixed coverage = rowHeight - excluded;
                    buffer.addSpan(x, 1, QScFixedToInt(yFP),
                                   QScFixedToInt(255 * coverage));
                    ++x;
                }
                if (x < rightMin) {
                    buffer.addSpan(x, rightMin - x, QScFixedToInt(yFP),
                                   QScFixedToInt(255 * rowHeight));
                    x = rightMin;
                }
                while (x <= rightMax) {
                    QScFixed excluded = 0;
                    if (yFP <= iRightFP && rowBottomRight > rowTop)
                        excluded += (rowBottomRight - rowTop) - intersectPixelFP(x, rowTop, rowBottomRight,
                                                                                 topRightIntersectAf, bottomRightIntersectAf,
                                                                                 topRightSlopeFP, invTopRightSlopeFP);
                    if (yFP >= iRightFP && rowBottom > rowTopRight)
                        excluded += (rowBottom - rowTopRight) - intersectPixelFP(x, rowTopRight, rowBottom,
                                                                                 bottomRightIntersectBf, topRightIntersectBf,
                                                                                 bottomRightSlopeFP, invBottomRightSlopeFP);

                    Q_ASSERT(excluded >= 0 && excluded <= rowHeight);
                    QScFixed coverage = rowHeight - excluded;
                    buffer.addSpan(x, 1, QScFixedToInt(yFP),
                                   QScFixedToInt(255 * coverage));
                    ++x;
                }

                leftIntersectAf += topLeftSlopeFP;
                leftIntersectBf += bottomLeftSlopeFP;
                rightIntersectAf += topRightSlopeFP;
                rightIntersectBf += bottomRightSlopeFP;
                topLeftIntersectAf = leftIntersectAf;
                topRightIntersectAf = rightIntersectAf;

                yFP += QScFixedFactor;
                rowTop = yFP;
            }
        } else { // aliased
            int iTop = int(top.y() + 0.5f);
            int iLeft = left.y() < 0.5f ? -1 : int(left.y() - 0.5f);
            int iRight = right.y() < 0.5f ? -1 : int(right.y() - 0.5f);
            int iBottom = bottom.y() < 0.5f? -1 : int(bottom.y() - 0.5f);
            int iMiddle = qMin(iLeft, iRight);

            QScFixed leftIntersectAf = qSafeFloatToQScFixed(top.x() + 0.5f + (iTop + 0.5f - top.y()) * topLeftSlope);
            QScFixed leftIntersectBf = qSafeFloatToQScFixed(left.x() + 0.5f + (iLeft + 1.5f - left.y()) * bottomLeftSlope);
            QScFixed rightIntersectAf = qSafeFloatToQScFixed(top.x() - 0.5f + (iTop + 0.5f - top.y()) * topRightSlope);
            QScFixed rightIntersectBf = qSafeFloatToQScFixed(right.x() - 0.5f + (iRight + 1.5f - right.y()) * bottomRightSlope);

            int ny;
            int y = iTop;
#define DO_SEGMENT(next, li, ri, ls, rs) \
            ny = qMin(next + 1, d->clipRect.top()); \
            if (y < ny) { \
                li += ls * (ny - y); \
                ri += rs * (ny - y); \
                y = ny; \
            } \
            if (next > d->clipRect.bottom()) \
                next = d->clipRect.bottom(); \
            for (; y <= next; ++y) { \
                const int x1 = qMax(QScFixedToInt(li), d->clipRect.left()); \
                const int x2 = qMin(QScFixedToInt(ri), d->clipRect.right()); \
                if (x2 >= x1) \
                    buffer.addSpan(x1, x2 - x1 + 1, y, 255); \
                li += ls; \
                ri += rs; \
             }

            DO_SEGMENT(iMiddle, leftIntersectAf, rightIntersectAf, topLeftSlopeFP, topRightSlopeFP)
            DO_SEGMENT(iRight, leftIntersectBf, rightIntersectAf, bottomLeftSlopeFP, topRightSlopeFP)
            DO_SEGMENT(iLeft, leftIntersectAf, rightIntersectBf, topLeftSlopeFP, bottomRightSlopeFP);
            DO_SEGMENT(iBottom, leftIntersectBf, rightIntersectBf, bottomLeftSlopeFP, bottomRightSlopeFP);
#undef DO_SEGMENT
        }
    }
}

//  from src/gui/painting/qrasterizer.cpp, line 608, as _ZN11QRasterizer10initializeEPFviPK11QT_FT_Span_PvES3_
inline void QRasterizer::initialize(ProcessSpans blend, void *data)
{
    d->blend = blend;
    d->data = data;
}

//  from src/gui/painting/qrasterizer.cpp, line 614, as _ZN11QRasterizer11setClipRectERK5QRect
inline void QRasterizer::setClipRect(const QRect &clipRect)
{
    d->clipRect = clipRect;
}

//  from src/gui/painting/qrasterizer.cpp, line 603, as _ZN11QRasterizer14setAntialiasedEb
inline void QRasterizer::setAntialiased(bool antialiased)
{
    d->antialiased = antialiased;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3207, as _ZN25QRasterPaintEnginePrivate20rasterizeLine_dashedE6QLineFdPiPdPb
inline void QRasterPaintEnginePrivate::rasterizeLine_dashed(QLineF line,
                                                     qreal width,
                                                     int *dashIndex,
                                                     qreal *dashOffset,
                                                     bool *inDash)
{
    Q_Q(QRasterPaintEngine);
    QRasterPaintEngineState *s = q->state();

    const QPen &pen = s->lastPen;
    const bool squareCap = (pen.capStyle() == Qt::SquareCap);
    const QList<qreal> pattern = pen.dashPattern();

    qreal patternLength = 0;
    for (int i = 0; i < pattern.size(); ++i)
        patternLength += pattern.at(i);

    if (patternLength <= 0)
        return;

    qreal length = line.length();
    Q_ASSERT(length > 0);
    if (length / (patternLength * width) > QDashStroker::repetitionLimit()) {
        rasterizer->rasterizeLine(line.p1(), line.p2(), width / length, squareCap);
        return;
    }

    while (length > 0) {
        const bool rasterize = *inDash;
        qreal dash = (pattern.at(*dashIndex) - *dashOffset) * width;
        QLineF l = line;

        if (dash >= length) {
            dash = line.length();  // Avoid accumulated precision error in 'length'
            *dashOffset += dash / width;
            length = 0;
        } else {
            *dashOffset = 0;
            *inDash = !(*inDash);
            if (++*dashIndex >= pattern.size())
                *dashIndex = 0;
            length -= dash;
            l.setLength(dash);
            line.setP1(l.p2());
        }

        if (rasterize && dash > 0)
            rasterizer->rasterizeLine(l.p1(), l.p2(), width / dash, squareCap);
    }
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3519, as _ZN25QRasterPaintEnginePrivate20initializeRasterizerEP9QSpanData
inline void QRasterPaintEnginePrivate::initializeRasterizer(QSpanData *data)
{
    Q_Q(QRasterPaintEngine);
    QRasterPaintEngineState *s = q->state();

    rasterizer->setAntialiased(s->flags.antialiased);

    QRect clipRect(deviceRect);
    ProcessSpans blend;
    // ### get from optimized rectbased QClipData

    const QClipData *c = clip();
    if (c) {
        const QRect r(QPoint(c->xmin, c->ymin),
                      QSize(c->xmax - c->xmin, c->ymax - c->ymin));
        clipRect = clipRect.intersected(r);
        blend = data->blend;
    } else {
        blend = data->unclipped_blend;
    }

    rasterizer->setClipRect(clipRect);
    rasterizer->initialize(blend, data);
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3701, as _ZNK25QRasterPaintEnginePrivate19canUseImageBlittingEN8QPainter15CompositionModeERK6QImageRK7QPointFRK6QRectF
inline bool QRasterPaintEnginePrivate::canUseImageBlitting(QPainter::CompositionMode mode, const QImage &image, const QPointF &pt, const QRectF &sr) const
{
    Q_Q(const QRasterPaintEngine);

    if (!(mode == QPainter::CompositionMode_Source
          || (mode == QPainter::CompositionMode_SourceOver
              && !image.hasAlphaChannel())))
        return false;

    const QRasterPaintEngineState *s = q->state();
    Q_ASSERT(s->matrix.type() <= QTransform::TxTranslate || s->matrix.type() == QTransform::TxRotate);

    if (s->intOpacity != 256
        || image.depth() < 8
        || ((s->renderHints & (QPainter::SmoothPixmapTransform | QPainter::Antialiasing))
            && (!isPixelAligned(pt) || !isPixelAligned(sr))))
        return false;

    QImage::Format dFormat = rasterBuffer->format;
    QImage::Format sFormat = image.format();
    // Formats must match or source format must be an opaque version of destination format
    if (dFormat != sFormat && image.pixelFormat().alphaUsage() == QPixelFormat::IgnoresAlpha)
        dFormat = qt_maybeDataCompatibleOpaqueVersion(dFormat);
    return (dFormat == sFormat);
}
//  -----------------------------------------------------------------------

//  A QRasterPaintEnginePrivate that Python can take functions over in. Every QRasterPaintEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRasterPaintEnginePrivateCall0)(const void *, int *);
typedef void * (*CuteQRasterPaintEnginePrivateCall1)(const void *, int *);
typedef void * (*CuteQRasterPaintEnginePrivateCall2)(const void *, int *);
class CuteQRasterPaintEnginePrivate : public QRasterPaintEnginePrivate {
public:
  using QRasterPaintEnginePrivate::QRasterPaintEnginePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate18systemStateChangedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate15aggregateEngineEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate12nativeHandleEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QRasterPaintEnginePrivate::systemStateChanged()
  void systemStateChanged() override {
    if (taken[0]) {
      int handled = 0;
      CuteQRasterPaintEnginePrivateCall0 call = reinterpret_cast<CuteQRasterPaintEnginePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QRasterPaintEnginePrivate::systemStateChanged();
  }

  //  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
  QPaintEngine *aggregateEngine() override {
    if (taken[1]) {
      int handled = 0;
      CuteQRasterPaintEnginePrivateCall1 call = reinterpret_cast<CuteQRasterPaintEnginePrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QPaintEnginePrivate::aggregateEngine();
  }

  //  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
  Qt::HANDLE nativeHandle() override {
    if (taken[2]) {
      int handled = 0;
      CuteQRasterPaintEnginePrivateCall2 call = reinterpret_cast<CuteQRasterPaintEnginePrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<Qt::HANDLE>(given);
    }
    return QPaintEnginePrivate::nativeHandle();
  }
};

//  QRasterPaintEngine *QRasterPaintEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QRasterPaintEngine *ritual_ZN25QRasterPaintEnginePrivate6q_funcEv(
    QRasterPaintEnginePrivate *self) {
  return self->q_func();
}

//  const QRasterPaintEngine *QRasterPaintEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QRasterPaintEngine *ritual_ZNK25QRasterPaintEnginePrivate6q_funcEv(
    const QRasterPaintEnginePrivate *self) {
  return self->q_func();
}

//  QRasterPaintEnginePrivate::QRasterPaintEnginePrivate()
extern "C" Q_DECL_EXPORT
QRasterPaintEnginePrivate *ritual_ZN25QRasterPaintEnginePrivateC1Ev() {
  return new CuteQRasterPaintEnginePrivate();
}

//  void QRasterPaintEnginePrivate::updateClipping()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate14updateClippingEv(
    QRasterPaintEnginePrivate *self) {
  self->updateClipping();
}

//  void QRasterPaintEnginePrivate::systemStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate18systemStateChangedEv(
    QRasterPaintEnginePrivate *self) {
  self->systemStateChanged();
}

//  void QRasterPaintEnginePrivate::drawImage(const QPointF &pt, const QImage
//      &img, SrcOverBlendFunc func, const QRect &clip, int alpha, const
//      QRect &sr)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate9drawImageERK7QPointFRK6QImagePFvPhiPKhiiiiERK5QRectiSD_(
    QRasterPaintEnginePrivate *self,
    const QPointF *pt,
    const QImage *img,
    void *func,
    const QRect *clip,
    int alpha,
    const QRect *sr) {
  self->drawImage(
      *pt,
      *img,
      reinterpret_cast<SrcOverBlendFunc>(func),
      *clip,
      alpha,
      *sr);
}

//  void QRasterPaintEnginePrivate::blitImage(const QPointF &pt, const QImage
//      &img, const QRect &clip, const QRect &sr)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate9blitImageERK7QPointFRK6QImageRK5QRectS8_(
    QRasterPaintEnginePrivate *self,
    const QPointF *pt,
    const QImage *img,
    const QRect *clip,
    const QRect *sr) {
  self->blitImage(*pt, *img, *clip, *sr);
}

//  QTransform QRasterPaintEnginePrivate::brushMatrix() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK25QRasterPaintEnginePrivate11brushMatrixEv(
    const QRasterPaintEnginePrivate *self) {
  return new QTransform(self->brushMatrix());
}

//  bool QRasterPaintEnginePrivate::isUnclipped_normalized(const QRect &rect)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QRasterPaintEnginePrivate22isUnclipped_normalizedERK5QRect(
    const QRasterPaintEnginePrivate *self,
    const QRect *rect) {
  return self->isUnclipped_normalized(*rect);
}

//  bool QRasterPaintEnginePrivate::isUnclipped(const QRect &rect, int
//      penWidth) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QRasterPaintEnginePrivate11isUnclippedERK5QRecti(
    const QRasterPaintEnginePrivate *self,
    const QRect *rect,
    int penWidth) {
  return self->isUnclipped(*rect, penWidth);
}

//  bool QRasterPaintEnginePrivate::isUnclipped(const QRectF &rect, int
//      penWidth) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QRasterPaintEnginePrivate11isUnclippedERK6QRectFi(
    const QRasterPaintEnginePrivate *self,
    const QRectF *rect,
    int penWidth) {
  return self->isUnclipped(*rect, penWidth);
}

//  ProcessSpans QRasterPaintEnginePrivate::getPenFunc(const QRectF &rect,
//      const QSpanData *data) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK25QRasterPaintEnginePrivate10getPenFuncERK6QRectFPK9QSpanData(
    const QRasterPaintEnginePrivate *self,
    const QRectF *rect,
    const QSpanData *data) {
  return reinterpret_cast<void *>(self->getPenFunc(*rect, data));
}

//  ProcessSpans QRasterPaintEnginePrivate::getBrushFunc(const QRect &rect,
//      const QSpanData *data) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK25QRasterPaintEnginePrivate12getBrushFuncERK5QRectPK9QSpanData(
    const QRasterPaintEnginePrivate *self,
    const QRect *rect,
    const QSpanData *data) {
  return reinterpret_cast<void *>(self->getBrushFunc(*rect, data));
}

//  ProcessSpans QRasterPaintEnginePrivate::getBrushFunc(const QRectF &rect,
//      const QSpanData *data) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK25QRasterPaintEnginePrivate12getBrushFuncERK6QRectFPK9QSpanData(
    const QRasterPaintEnginePrivate *self,
    const QRectF *rect,
    const QSpanData *data) {
  return reinterpret_cast<void *>(self->getBrushFunc(*rect, data));
}

//  const QClipData *QRasterPaintEnginePrivate::clip() const
extern "C" Q_DECL_EXPORT
const QClipData *ritual_ZNK25QRasterPaintEnginePrivate4clipEv(
    const QRasterPaintEnginePrivate *self) {
  return self->clip();
}

//  void QRasterPaintEnginePrivate::recalculateFastImages()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate21recalculateFastImagesEv(
    QRasterPaintEnginePrivate *self) {
  self->recalculateFastImages();
}

//  bool QRasterPaintEnginePrivate::canUseFastImageBlending(QPainter::Composi
//      tionMode mode, const QImage &image) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QRasterPaintEnginePrivate23canUseFastImageBlendingEN8QPainter15CompositionModeERK6QImage(
    const QRasterPaintEnginePrivate *self,
    QPainter::CompositionMode mode,
    const QImage *image) {
  return self->canUseFastImageBlending(mode, *image);
}

//  a Python function taken by a CuteQRasterPaintEnginePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRasterPaintEnginePrivate(
    QRasterPaintEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRasterPaintEnginePrivate *>(self)->take(key, call);
}

//  void QRasterPaintEnginePrivate::systemStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QRasterPaintEnginePrivate18systemStateChangedEv(
    QRasterPaintEnginePrivate *self) {
  self->QRasterPaintEnginePrivate::systemStateChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/private/qdrawhelper_p.h>

//  reads the data member QPaintDevice * QRasterPaintEnginePrivate::device
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_25QRasterPaintEnginePrivate6device(
    QRasterPaintEnginePrivate *self) {
  return self->device;
}

//  writes the data member QPaintDevice * QRasterPaintEnginePrivate::device
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate6device(
    QRasterPaintEnginePrivate *self,
    QPaintDevice *value) {
  self->device = value;
}

//  reads the data member QRect QRasterPaintEnginePrivate::deviceRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_25QRasterPaintEnginePrivate10deviceRect(
    QRasterPaintEnginePrivate *self) {
  return &self->deviceRect;
}

//  writes the data member QRect QRasterPaintEnginePrivate::deviceRect
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate10deviceRect(
    QRasterPaintEnginePrivate *self,
    const QRect *value) {
  self->deviceRect = *value;
}

//  reads the data member QRect
//      QRasterPaintEnginePrivate::deviceRectUnclipped
extern "C" Q_DECL_EXPORT
QRect *ritual_get_25QRasterPaintEnginePrivate19deviceRectUnclipped(
    QRasterPaintEnginePrivate *self) {
  return &self->deviceRectUnclipped;
}

//  writes the data member QRect
//      QRasterPaintEnginePrivate::deviceRectUnclipped
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate19deviceRectUnclipped(
    QRasterPaintEnginePrivate *self,
    const QRect *value) {
  self->deviceRectUnclipped = *value;
}

//  reads the data member QSpanData QRasterPaintEnginePrivate::image_filler
extern "C" Q_DECL_EXPORT
QSpanData *ritual_get_25QRasterPaintEnginePrivate12image_filler(
    QRasterPaintEnginePrivate *self) {
  return &self->image_filler;
}

//  writes the data member QSpanData QRasterPaintEnginePrivate::image_filler
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate12image_filler(
    QRasterPaintEnginePrivate *self,
    const QSpanData *value) {
  self->image_filler = *value;
}

//  reads the data member QSpanData
//      QRasterPaintEnginePrivate::image_filler_xform
extern "C" Q_DECL_EXPORT
QSpanData *ritual_get_25QRasterPaintEnginePrivate18image_filler_xform(
    QRasterPaintEnginePrivate *self) {
  return &self->image_filler_xform;
}

//  writes the data member QSpanData
//      QRasterPaintEnginePrivate::image_filler_xform
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate18image_filler_xform(
    QRasterPaintEnginePrivate *self,
    const QSpanData *value) {
  self->image_filler_xform = *value;
}

//  reads the data member QSpanData
//      QRasterPaintEnginePrivate::solid_color_filler
extern "C" Q_DECL_EXPORT
QSpanData *ritual_get_25QRasterPaintEnginePrivate18solid_color_filler(
    QRasterPaintEnginePrivate *self) {
  return &self->solid_color_filler;
}

//  writes the data member QSpanData
//      QRasterPaintEnginePrivate::solid_color_filler
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate18solid_color_filler(
    QRasterPaintEnginePrivate *self,
    const QSpanData *value) {
  self->solid_color_filler = *value;
}

//  reads the data member QFontEngine::GlyphFormat
//      QRasterPaintEnginePrivate::glyphCacheFormat
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphFormat ritual_get_25QRasterPaintEnginePrivate16glyphCacheFormat(
    QRasterPaintEnginePrivate *self) {
  return self->glyphCacheFormat;
}

//  writes the data member QFontEngine::GlyphFormat
//      QRasterPaintEnginePrivate::glyphCacheFormat
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate16glyphCacheFormat(
    QRasterPaintEnginePrivate *self,
    QFontEngine::GlyphFormat value) {
  self->glyphCacheFormat = value;
}

//  reads the data member int QRasterPaintEnginePrivate::deviceDepth
extern "C" Q_DECL_EXPORT
int ritual_get_25QRasterPaintEnginePrivate11deviceDepth(
    QRasterPaintEnginePrivate *self) {
  return self->deviceDepth;
}

//  writes the data member int QRasterPaintEnginePrivate::deviceDepth
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate11deviceDepth(
    QRasterPaintEnginePrivate *self,
    int value) {
  self->deviceDepth = value;
}

//  reads the data member uint QRasterPaintEnginePrivate::mono_surface
extern "C" Q_DECL_EXPORT
uint ritual_get_25QRasterPaintEnginePrivate12mono_surface(
    QRasterPaintEnginePrivate *self) {
  return self->mono_surface;
}

//  writes the data member uint QRasterPaintEnginePrivate::mono_surface
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate12mono_surface(
    QRasterPaintEnginePrivate *self,
    uint value) {
  self->mono_surface = value;
}

//  reads the data member uint
//      QRasterPaintEnginePrivate::outlinemapper_xform_dirty
extern "C" Q_DECL_EXPORT
uint ritual_get_25QRasterPaintEnginePrivate25outlinemapper_xform_dirty(
    QRasterPaintEnginePrivate *self) {
  return self->outlinemapper_xform_dirty;
}

//  writes the data member uint
//      QRasterPaintEnginePrivate::outlinemapper_xform_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_25QRasterPaintEnginePrivate25outlinemapper_xform_dirty(
    QRasterPaintEnginePrivate *self,
    uint value) {
  self->outlinemapper_xform_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qline.h>

//  void QRasterPaintEnginePrivate::rasterizeLine_dashed(QLineF line, qreal
//      width, int *dashIndex, qreal *dashOffset, bool *inDash)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate20rasterizeLine_dashedE6QLineFdPiPdPb(
    QRasterPaintEnginePrivate *self,
    const QLineF *line,
    qreal width,
    int *dashIndex,
    qreal *dashOffset,
    bool *inDash) {
  self->rasterizeLine_dashed(*line, width, dashIndex, dashOffset, inDash);
}

//  void QRasterPaintEnginePrivate::initializeRasterizer(QSpanData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRasterPaintEnginePrivate20initializeRasterizerEP9QSpanData(
    QRasterPaintEnginePrivate *self,
    QSpanData *data) {
  self->initializeRasterizer(data);
}

//  bool
//      QRasterPaintEnginePrivate::canUseImageBlitting(QPainter::CompositionM
//      ode mode, const QImage &image, const QPointF &pt, const QRectF &sr)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QRasterPaintEnginePrivate19canUseImageBlittingEN8QPainter15CompositionModeERK6QImageRK7QPointFRK6QRectF(
    const QRasterPaintEnginePrivate *self,
    QPainter::CompositionMode mode,
    const QImage *image,
    const QPointF *pt,
    const QRectF *sr) {
  return self->canUseImageBlitting(mode, *image, *pt, *sr);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRasterPaintEnginePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRasterPaintEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QRasterPaintEnginePrivate>());
}
