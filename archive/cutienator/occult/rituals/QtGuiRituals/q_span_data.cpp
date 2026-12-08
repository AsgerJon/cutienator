//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from src/gui/painting/qpaintengine_raster.cpp, line 1758, as local:qpaintengine_raster.cpp:qPremultiplyWithExtraAlpha
static QColor qPremultiplyWithExtraAlpha(const QColor &c, int alpha)
{
    if (alpha == 0)
        return Qt::transparent;
    if (c.spec() == QColor::ExtendedRgb) {
        float r, g, b, a;
        c.getRgbF(&r, &g, &b, &a);
        a = a * alpha * (1.f / 256.f);
        return QColor::fromRgbF(r * a, g * a, b * a, a);
    }
    return qPremultiply(combineAlpha256(c.rgba64(), alpha));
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

//  from src/gui/painting/qpaintengine_raster.cpp, line 4465, as _ZN9QSpanData4initEP13QRasterBufferPK18QRasterPaintEngine
inline void QSpanData::init(QRasterBuffer *rb, const QRasterPaintEngine *pe)
{
    rasterBuffer = rb;
    type = None;
    txop = 0;
    bilinear = false;
    m11 = m22 = m33 = 1.;
    m12 = m13 = m21 = m23 = dx = dy = 0.0;
    clip = pe ? pe->d_func()->clip() : nullptr;
}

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
//  -----------------------------------------------------------------------

//  QSpanData::QSpanData()
extern "C" Q_DECL_EXPORT
QSpanData *ritual_ZN9QSpanDataC1Ev() {
  return new QSpanData();
}

//  QSpanData::~QSpanData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSpanDataD1Ev(QSpanData *self) {
  delete self;
}

//  void QSpanData::init(QRasterBuffer *rb, const QRasterPaintEngine *pe)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSpanData4initEP13QRasterBufferPK18QRasterPaintEngine(
    QSpanData *self,
    QRasterBuffer *rb,
    const QRasterPaintEngine *pe) {
  self->init(rb, pe);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  QSpanData::QSpanData(const QSpanData &other)
extern "C" Q_DECL_EXPORT
QSpanData *ritual_ZN9QSpanDataC1ERKS_(const QSpanData *other) {
  return new QSpanData(*other);
}

//  reads the data member QRasterBuffer * QSpanData::rasterBuffer
extern "C" Q_DECL_EXPORT
QRasterBuffer *ritual_get_9QSpanData12rasterBuffer(QSpanData *self) {
  return self->rasterBuffer;
}

//  writes the data member QRasterBuffer * QSpanData::rasterBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData12rasterBuffer(
    QSpanData *self,
    QRasterBuffer *value) {
  self->rasterBuffer = value;
}

//  reads the data member ProcessSpans QSpanData::blend
extern "C" Q_DECL_EXPORT
void *ritual_get_9QSpanData5blend(QSpanData *self) {
  return reinterpret_cast<void *>(self->blend);
}

//  writes the data member ProcessSpans QSpanData::blend
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData5blend(QSpanData *self, void *value) {
  self->blend = reinterpret_cast<ProcessSpans>(value);
}

//  reads the data member ProcessSpans QSpanData::unclipped_blend
extern "C" Q_DECL_EXPORT
void *ritual_get_9QSpanData15unclipped_blend(QSpanData *self) {
  return reinterpret_cast<void *>(self->unclipped_blend);
}

//  writes the data member ProcessSpans QSpanData::unclipped_blend
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData15unclipped_blend(QSpanData *self, void *value) {
  self->unclipped_blend = reinterpret_cast<ProcessSpans>(value);
}

//  reads the data member BitmapBlitFunc QSpanData::bitmapBlit
extern "C" Q_DECL_EXPORT
void *ritual_get_9QSpanData10bitmapBlit(QSpanData *self) {
  return reinterpret_cast<void *>(self->bitmapBlit);
}

//  writes the data member BitmapBlitFunc QSpanData::bitmapBlit
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData10bitmapBlit(QSpanData *self, void *value) {
  self->bitmapBlit = reinterpret_cast<BitmapBlitFunc>(value);
}

//  reads the data member AlphamapBlitFunc QSpanData::alphamapBlit
extern "C" Q_DECL_EXPORT
void *ritual_get_9QSpanData12alphamapBlit(QSpanData *self) {
  return reinterpret_cast<void *>(self->alphamapBlit);
}

//  writes the data member AlphamapBlitFunc QSpanData::alphamapBlit
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData12alphamapBlit(QSpanData *self, void *value) {
  self->alphamapBlit = reinterpret_cast<AlphamapBlitFunc>(value);
}

//  reads the data member AlphaRGBBlitFunc QSpanData::alphaRGBBlit
extern "C" Q_DECL_EXPORT
void *ritual_get_9QSpanData12alphaRGBBlit(QSpanData *self) {
  return reinterpret_cast<void *>(self->alphaRGBBlit);
}

//  writes the data member AlphaRGBBlitFunc QSpanData::alphaRGBBlit
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData12alphaRGBBlit(QSpanData *self, void *value) {
  self->alphaRGBBlit = reinterpret_cast<AlphaRGBBlitFunc>(value);
}

//  reads the data member RectFillFunc QSpanData::fillRect
extern "C" Q_DECL_EXPORT
void *ritual_get_9QSpanData8fillRect(QSpanData *self) {
  return reinterpret_cast<void *>(self->fillRect);
}

//  writes the data member RectFillFunc QSpanData::fillRect
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData8fillRect(QSpanData *self, void *value) {
  self->fillRect = reinterpret_cast<RectFillFunc>(value);
}

//  reads the data member qreal QSpanData::m11
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m11(QSpanData *self) {
  return self->m11;
}

//  writes the data member qreal QSpanData::m11
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m11(QSpanData *self, qreal value) {
  self->m11 = value;
}

//  reads the data member qreal QSpanData::m12
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m12(QSpanData *self) {
  return self->m12;
}

//  writes the data member qreal QSpanData::m12
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m12(QSpanData *self, qreal value) {
  self->m12 = value;
}

//  reads the data member qreal QSpanData::m13
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m13(QSpanData *self) {
  return self->m13;
}

//  writes the data member qreal QSpanData::m13
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m13(QSpanData *self, qreal value) {
  self->m13 = value;
}

//  reads the data member qreal QSpanData::m21
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m21(QSpanData *self) {
  return self->m21;
}

//  writes the data member qreal QSpanData::m21
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m21(QSpanData *self, qreal value) {
  self->m21 = value;
}

//  reads the data member qreal QSpanData::m22
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m22(QSpanData *self) {
  return self->m22;
}

//  writes the data member qreal QSpanData::m22
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m22(QSpanData *self, qreal value) {
  self->m22 = value;
}

//  reads the data member qreal QSpanData::m23
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m23(QSpanData *self) {
  return self->m23;
}

//  writes the data member qreal QSpanData::m23
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m23(QSpanData *self, qreal value) {
  self->m23 = value;
}

//  reads the data member qreal QSpanData::m33
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData3m33(QSpanData *self) {
  return self->m33;
}

//  writes the data member qreal QSpanData::m33
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData3m33(QSpanData *self, qreal value) {
  self->m33 = value;
}

//  reads the data member qreal QSpanData::dx
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData2dx(QSpanData *self) {
  return self->dx;
}

//  writes the data member qreal QSpanData::dx
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData2dx(QSpanData *self, qreal value) {
  self->dx = value;
}

//  reads the data member qreal QSpanData::dy
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSpanData2dy(QSpanData *self) {
  return self->dy;
}

//  writes the data member qreal QSpanData::dy
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData2dy(QSpanData *self, qreal value) {
  self->dy = value;
}

//  reads the data member const QClipData * QSpanData::clip
extern "C" Q_DECL_EXPORT
const QClipData *ritual_get_9QSpanData4clip(QSpanData *self) {
  return self->clip;
}

//  writes the data member const QClipData * QSpanData::clip
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData4clip(QSpanData *self, const QClipData *value) {
  self->clip = value;
}

//  reads the data member int QSpanData::txop
extern "C" Q_DECL_EXPORT
int ritual_get_9QSpanData4txop(QSpanData *self) {
  return self->txop;
}

//  writes the data member int QSpanData::txop
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData4txop(QSpanData *self, int value) {
  self->txop = value;
}

//  reads the data member uint QSpanData::fast_matrix
extern "C" Q_DECL_EXPORT
uint ritual_get_9QSpanData11fast_matrix(QSpanData *self) {
  return self->fast_matrix;
}

//  writes the data member uint QSpanData::fast_matrix
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData11fast_matrix(QSpanData *self, uint value) {
  self->fast_matrix = value;
}

//  reads the data member bool QSpanData::bilinear
extern "C" Q_DECL_EXPORT
bool ritual_get_9QSpanData8bilinear(QSpanData *self) {
  return self->bilinear;
}

//  writes the data member bool QSpanData::bilinear
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData8bilinear(QSpanData *self, bool value) {
  self->bilinear = value;
}

//  reads the data member QImage * QSpanData::tempImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_9QSpanData9tempImage(QSpanData *self) {
  return self->tempImage;
}

//  writes the data member QImage * QSpanData::tempImage
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData9tempImage(QSpanData *self, QImage *value) {
  self->tempImage = value;
}

//  reads the data member QColor QSpanData::solidColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_9QSpanData10solidColor(QSpanData *self) {
  return &self->solidColor;
}

//  writes the data member QColor QSpanData::solidColor
extern "C" Q_DECL_EXPORT
void ritual_set_9QSpanData10solidColor(
    QSpanData *self,
    const QColor *value) {
  self->solidColor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSpanData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSpanData() {
  return new QMetaType(QMetaType::fromType<QSpanData>());
}
