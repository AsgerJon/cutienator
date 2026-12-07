//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/6.12.0/QtPrintSupport/private/qpaintengine_alpha_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPrintSupport/qtprintsupportglobal.h>
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#if !defined(QT_NO_PRINTER)
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#include <QtPrintSupport/QtPrintSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qpaintengine_alpha_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/qtprintsupportglobal.h>
#ifndef QT_NO_PRINTER
#include <QtCore/qdebug.h>
#include <QtPrintSupport/private/qpaintengine_alpha_p.h>
#include <QtGui/private/qpainter_p.h>
#include <QtGui/private/qpicture_p.h>
#include <QtGui/private/qfont_p.h>
#include "QtGui/qpicture.h"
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

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 350, as _ZN24QAlphaPaintEnginePrivateC1Ev
#if !defined(QT_NO_PRINTER)
inline QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate()
    :   m_pass(0),
        m_pic(nullptr),
        m_picengine(nullptr),
        m_picpainter(nullptr),
        m_numberOfCachedRects(0),
        m_hasalpha(false),
        m_alphaPen(false),
        m_alphaBrush(false),
        m_alphaOpacity(false),
        m_advancedPen(false),
        m_advancedBrush(false),
        m_complexTransform(false)
{

}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 367, as _ZN24QAlphaPaintEnginePrivateD1Ev
#if !defined(QT_NO_PRINTER)
inline QAlphaPaintEnginePrivate::~QAlphaPaintEnginePrivate()
{
    delete m_picpainter;
    delete m_pic;
}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 397, as _ZN24QAlphaPaintEnginePrivate12addAlphaRectERK6QRectF
#if !defined(QT_NO_PRINTER)
inline void QAlphaPaintEnginePrivate::addAlphaRect(const QRectF &rect)
{
    m_alphargn |= rect.toAlignedRect();
}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 402, as _ZNK24QAlphaPaintEnginePrivate22canSeeTroughBackgroundEbRK6QRectF
#if !defined(QT_NO_PRINTER)
inline bool QAlphaPaintEnginePrivate::canSeeTroughBackground(bool somethingInRectHasAlpha, const QRectF &rect) const
{
    if (somethingInRectHasAlpha) {
        if (m_dirtyRects.size() != m_numberOfCachedRects) {
            m_cachedDirtyRgn.setRects(m_dirtyRects.constData(), m_dirtyRects.size());
            m_numberOfCachedRects = m_dirtyRects.size();
        }
        return m_cachedDirtyRgn.intersects(rect.toAlignedRect());
    }
    return false;
}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 373, as _ZN24QAlphaPaintEnginePrivate11addPenWidthERK12QPainterPath
#if !defined(QT_NO_PRINTER)
inline QRectF QAlphaPaintEnginePrivate::addPenWidth(const QPainterPath &path)
{
    QPainterPath tmp = path;

    if (m_pen.style() == Qt::NoPen)
        return (path.controlPointRect() * m_transform).boundingRect();
    bool cosmetic = m_pen.isCosmetic();
    if (cosmetic)
        tmp = path * m_transform;

    QPainterPathStroker stroker;
    if (m_pen.widthF() == 0.0f)
        stroker.setWidth(1.0);
    else
        stroker.setWidth(m_pen.widthF());
    stroker.setJoinStyle(m_pen.joinStyle());
    stroker.setCapStyle(m_pen.capStyle());
    tmp = stroker.createStroke(tmp);
    if (cosmetic)
        return tmp.controlPointRect();

    return (tmp.controlPointRect() * m_transform).boundingRect();
}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 414, as _ZN24QAlphaPaintEnginePrivate14drawAlphaImageERK6QRectF
#if !defined(QT_NO_PRINTER)
inline void QAlphaPaintEnginePrivate::drawAlphaImage(const QRectF &rect)
{
    Q_Q(QAlphaPaintEngine);

    qreal dpiX = qMax(m_pdev->logicalDpiX(), 300);
    qreal dpiY = qMax(m_pdev->logicalDpiY(), 300);
    qreal xscale = (dpiX / m_pdev->logicalDpiX());
    qreal yscale = (dpiY / m_pdev->logicalDpiY());

    QTransform picscale;
    picscale.scale(xscale, yscale);

    const int tileSize = 2048;
    QSize size((int(rect.width() * xscale)), int(rect.height() * yscale));
    int divw = (size.width() / tileSize);
    int divh = (size.height() / tileSize);
    divw += 1;
    divh += 1;

    int incx = int(rect.width() / divw);
    int incy = int(rect.height() / divh);

    for (int y=0; y<divh; ++y) {
        int ypos = int((incy * y) + rect.y());
        int height = int((y == (divh - 1)) ? (rect.height() - (incy * y)) : incy) + 1;

        for (int x=0; x<divw; ++x) {
            int xpos = int((incx * x) + rect.x());
            int width = int((x == (divw - 1)) ? (rect.width() - (incx * x)) : incx) + 1;

            QSize imgsize((int)(width * xscale), (int)(height * yscale));
            QImage img(imgsize, QImage::Format_RGB32);
            img.fill(0xffffffff);

            QPainter imgpainter(&img);
            imgpainter.setTransform(picscale);
            QPointF picpos(qreal(-xpos), qreal(-ypos));
            imgpainter.drawPicture(picpos, *m_pic);
            imgpainter.end();

            q->painter()->setTransform(QTransform());
            QRect r(xpos, ypos, width, height);
            q->painter()->drawImage(r, img);
        }
    }
}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 461, as _ZNK24QAlphaPaintEnginePrivate14fullyContainedERK6QRectF
#if !defined(QT_NO_PRINTER)
inline bool QAlphaPaintEnginePrivate::fullyContained(const QRectF &rect) const
{
    QRegion r(rect.toAlignedRect());
    return (m_cliprgn.intersected(r) == r);
}
#endif  // !defined(QT_NO_PRINTER)

//  from src/printsupport/kernel/qpaintengine_alpha.cpp, line 467, as _ZN24QAlphaPaintEnginePrivate10resetStateEP8QPainter
#if !defined(QT_NO_PRINTER)
inline void QAlphaPaintEnginePrivate::resetState(QPainter *p)
{
    p->setPen(QPen());
    p->setBrush(QBrush());
    p->setBrushOrigin(0,0);
    p->setBackground(QBrush());
    p->setFont(QFont());
    p->setTransform(QTransform());
    // The view transform is already recorded and included in the
    // picture we're about to replay. If we don't turn if off,
    // the view matrix will be applied twice.
    p->setViewTransformEnabled(false);
    p->setClipRegion(QRegion(), Qt::NoClip);
    p->setClipPath(QPainterPath(), Qt::NoClip);
    p->setClipping(false);
    p->setOpacity(1.0f);
}
#endif  // !defined(QT_NO_PRINTER)
//  -----------------------------------------------------------------------

//  A QAlphaPaintEnginePrivate that Python can take functions over in. Every QAlphaPaintEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAlphaPaintEnginePrivateCall0)(const void *, int *);
typedef void * (*CuteQAlphaPaintEnginePrivateCall1)(const void *, int *);
typedef void * (*CuteQAlphaPaintEnginePrivateCall2)(const void *, int *);
class CuteQAlphaPaintEnginePrivate : public QAlphaPaintEnginePrivate {
public:
  using QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate;
  CuteQAlphaPaintEnginePrivate(const QAlphaPaintEnginePrivate & other) : QAlphaPaintEnginePrivate(other) {}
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

  //  void QPaintEnginePrivate::systemStateChanged()
  void systemStateChanged() override {
    if (taken[0]) {
      int handled = 0;
      CuteQAlphaPaintEnginePrivateCall0 call = reinterpret_cast<CuteQAlphaPaintEnginePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QPaintEnginePrivate::systemStateChanged();
  }

  //  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
  QPaintEngine *aggregateEngine() override {
    if (taken[1]) {
      int handled = 0;
      CuteQAlphaPaintEnginePrivateCall1 call = reinterpret_cast<CuteQAlphaPaintEnginePrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QPaintEnginePrivate::aggregateEngine();
  }

  //  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
  Qt::HANDLE nativeHandle() override {
    if (taken[2]) {
      int handled = 0;
      CuteQAlphaPaintEnginePrivateCall2 call = reinterpret_cast<CuteQAlphaPaintEnginePrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<Qt::HANDLE>(given);
    }
    return QPaintEnginePrivate::nativeHandle();
  }
};

//  QAlphaPaintEngine *QAlphaPaintEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QAlphaPaintEngine *ritual_ZN24QAlphaPaintEnginePrivate6q_funcEv(
    QAlphaPaintEnginePrivate *self) {
  return self->q_func();
}

//  const QAlphaPaintEngine *QAlphaPaintEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAlphaPaintEngine *ritual_ZNK24QAlphaPaintEnginePrivate6q_funcEv(
    const QAlphaPaintEnginePrivate *self) {
  return self->q_func();
}

//  QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate()
extern "C" Q_DECL_EXPORT
QAlphaPaintEnginePrivate *ritual_ZN24QAlphaPaintEnginePrivateC1Ev() {
  return new CuteQAlphaPaintEnginePrivate();
}

//  QAlphaPaintEnginePrivate::~QAlphaPaintEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAlphaPaintEnginePrivateD1Ev(
    QAlphaPaintEnginePrivate *self) {
  delete self;
}

#if !defined(QT_NO_PRINTER)
//  void QAlphaPaintEnginePrivate::addAlphaRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAlphaPaintEnginePrivate12addAlphaRectERK6QRectF(
    QAlphaPaintEnginePrivate *self,
    const QRectF *rect) {
  self->addAlphaRect(*rect);
}
#endif  // !defined(QT_NO_PRINTER)

//  void QAlphaPaintEnginePrivate::addDirtyRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAlphaPaintEnginePrivate12addDirtyRectERK6QRectF(
    QAlphaPaintEnginePrivate *self,
    const QRectF *rect) {
  self->addDirtyRect(*rect);
}

#if !defined(QT_NO_PRINTER)
//  bool QAlphaPaintEnginePrivate::canSeeTroughBackground(bool
//      somethingInRectHasAlpha, const QRectF &rect) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QAlphaPaintEnginePrivate22canSeeTroughBackgroundEbRK6QRectF(
    const QAlphaPaintEnginePrivate *self,
    bool somethingInRectHasAlpha,
    const QRectF *rect) {
  return self->canSeeTroughBackground(somethingInRectHasAlpha, *rect);
}
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
//  QRectF QAlphaPaintEnginePrivate::addPenWidth(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN24QAlphaPaintEnginePrivate11addPenWidthERK12QPainterPath(
    QAlphaPaintEnginePrivate *self,
    const QPainterPath *path) {
  return new QRectF(self->addPenWidth(*path));
}
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
//  void QAlphaPaintEnginePrivate::drawAlphaImage(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAlphaPaintEnginePrivate14drawAlphaImageERK6QRectF(
    QAlphaPaintEnginePrivate *self,
    const QRectF *rect) {
  self->drawAlphaImage(*rect);
}
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
//  bool QAlphaPaintEnginePrivate::fullyContained(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QAlphaPaintEnginePrivate14fullyContainedERK6QRectF(
    const QAlphaPaintEnginePrivate *self,
    const QRectF *rect) {
  return self->fullyContained(*rect);
}
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
//  void QAlphaPaintEnginePrivate::resetState(QPainter *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAlphaPaintEnginePrivate10resetStateEP8QPainter(
    QAlphaPaintEnginePrivate *self,
    QPainter *p) {
  self->resetState(p);
}
#endif  // !defined(QT_NO_PRINTER)

//  a Python function taken by a CuteQAlphaPaintEnginePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAlphaPaintEnginePrivate(
    QAlphaPaintEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAlphaPaintEnginePrivate *>(self)->take(key, call);
}

#endif  // !defined(QT_NO_PRINTER)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_PRINTER)
#include <QtGui/qregion.h>
#include <QtGui/qtransform.h>
#include <QtGui/qpen.h>
#include <QtCore/qlist.h>

//  QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate(const
//      QAlphaPaintEnginePrivate &other)
extern "C" Q_DECL_EXPORT
QAlphaPaintEnginePrivate *ritual_ZN24QAlphaPaintEnginePrivateC1ERKS_(
    const QAlphaPaintEnginePrivate *other) {
  return new CuteQAlphaPaintEnginePrivate(*other);
}

//  reads the data member int QAlphaPaintEnginePrivate::m_pass
extern "C" Q_DECL_EXPORT
int ritual_get_24QAlphaPaintEnginePrivate6m_pass(
    QAlphaPaintEnginePrivate *self) {
  return self->m_pass;
}

//  writes the data member int QAlphaPaintEnginePrivate::m_pass
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate6m_pass(
    QAlphaPaintEnginePrivate *self,
    int value) {
  self->m_pass = value;
}

//  reads the data member QPicture * QAlphaPaintEnginePrivate::m_pic
extern "C" Q_DECL_EXPORT
QPicture *ritual_get_24QAlphaPaintEnginePrivate5m_pic(
    QAlphaPaintEnginePrivate *self) {
  return self->m_pic;
}

//  writes the data member QPicture * QAlphaPaintEnginePrivate::m_pic
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate5m_pic(
    QAlphaPaintEnginePrivate *self,
    QPicture *value) {
  self->m_pic = value;
}

//  reads the data member QPaintEngine *
//      QAlphaPaintEnginePrivate::m_picengine
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_get_24QAlphaPaintEnginePrivate11m_picengine(
    QAlphaPaintEnginePrivate *self) {
  return self->m_picengine;
}

//  writes the data member QPaintEngine *
//      QAlphaPaintEnginePrivate::m_picengine
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate11m_picengine(
    QAlphaPaintEnginePrivate *self,
    QPaintEngine *value) {
  self->m_picengine = value;
}

//  reads the data member QPainter * QAlphaPaintEnginePrivate::m_picpainter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_24QAlphaPaintEnginePrivate12m_picpainter(
    QAlphaPaintEnginePrivate *self) {
  return self->m_picpainter;
}

//  writes the data member QPainter * QAlphaPaintEnginePrivate::m_picpainter
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate12m_picpainter(
    QAlphaPaintEnginePrivate *self,
    QPainter *value) {
  self->m_picpainter = value;
}

//  reads the data member QPaintEngine::PaintEngineFeatures
//      QAlphaPaintEnginePrivate::m_savedcaps
extern "C" Q_DECL_EXPORT
int ritual_get_24QAlphaPaintEnginePrivate11m_savedcaps(
    QAlphaPaintEnginePrivate *self) {
  return static_cast<int>(self->m_savedcaps.toInt());
}

//  writes the data member QPaintEngine::PaintEngineFeatures
//      QAlphaPaintEnginePrivate::m_savedcaps
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate11m_savedcaps(
    QAlphaPaintEnginePrivate *self,
    int value) {
  self->m_savedcaps = QFlags<QPaintEngine::PaintEngineFeature>::fromInt(value);
}

//  reads the data member QPaintDevice * QAlphaPaintEnginePrivate::m_pdev
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_24QAlphaPaintEnginePrivate6m_pdev(
    QAlphaPaintEnginePrivate *self) {
  return self->m_pdev;
}

//  writes the data member QPaintDevice * QAlphaPaintEnginePrivate::m_pdev
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate6m_pdev(
    QAlphaPaintEnginePrivate *self,
    QPaintDevice *value) {
  self->m_pdev = value;
}

//  reads the data member QRegion QAlphaPaintEnginePrivate::m_alphargn
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_24QAlphaPaintEnginePrivate10m_alphargn(
    QAlphaPaintEnginePrivate *self) {
  return &self->m_alphargn;
}

//  writes the data member QRegion QAlphaPaintEnginePrivate::m_alphargn
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate10m_alphargn(
    QAlphaPaintEnginePrivate *self,
    const QRegion *value) {
  self->m_alphargn = *value;
}

//  reads the data member QRegion QAlphaPaintEnginePrivate::m_cliprgn
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_24QAlphaPaintEnginePrivate9m_cliprgn(
    QAlphaPaintEnginePrivate *self) {
  return &self->m_cliprgn;
}

//  writes the data member QRegion QAlphaPaintEnginePrivate::m_cliprgn
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate9m_cliprgn(
    QAlphaPaintEnginePrivate *self,
    const QRegion *value) {
  self->m_cliprgn = *value;
}

//  reads the data member QRegion QAlphaPaintEnginePrivate::m_cachedDirtyRgn
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_24QAlphaPaintEnginePrivate16m_cachedDirtyRgn(
    QAlphaPaintEnginePrivate *self) {
  return &self->m_cachedDirtyRgn;
}

//  writes the data member QRegion QAlphaPaintEnginePrivate::m_cachedDirtyRgn
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate16m_cachedDirtyRgn(
    QAlphaPaintEnginePrivate *self,
    const QRegion *value) {
  self->m_cachedDirtyRgn = *value;
}

//  reads the data member int QAlphaPaintEnginePrivate::m_numberOfCachedRects
extern "C" Q_DECL_EXPORT
int ritual_get_24QAlphaPaintEnginePrivate21m_numberOfCachedRects(
    QAlphaPaintEnginePrivate *self) {
  return self->m_numberOfCachedRects;
}

//  writes the data member int
//      QAlphaPaintEnginePrivate::m_numberOfCachedRects
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate21m_numberOfCachedRects(
    QAlphaPaintEnginePrivate *self,
    int value) {
  self->m_numberOfCachedRects = value;
}

//  reads the data member QList<QRect> QAlphaPaintEnginePrivate::m_dirtyRects
extern "C" Q_DECL_EXPORT
QList<QRect> *ritual_get_24QAlphaPaintEnginePrivate12m_dirtyRects(
    QAlphaPaintEnginePrivate *self) {
  return &self->m_dirtyRects;
}

//  writes the data member QList<QRect>
//      QAlphaPaintEnginePrivate::m_dirtyRects
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate12m_dirtyRects(
    QAlphaPaintEnginePrivate *self,
    const QList<QRect> *value) {
  self->m_dirtyRects = *value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_hasalpha
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate10m_hasalpha(
    QAlphaPaintEnginePrivate *self) {
  return self->m_hasalpha;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_hasalpha
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate10m_hasalpha(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_hasalpha = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_alphaPen
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate10m_alphaPen(
    QAlphaPaintEnginePrivate *self) {
  return self->m_alphaPen;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_alphaPen
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate10m_alphaPen(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_alphaPen = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_alphaBrush
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate12m_alphaBrush(
    QAlphaPaintEnginePrivate *self) {
  return self->m_alphaBrush;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_alphaBrush
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate12m_alphaBrush(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_alphaBrush = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_alphaOpacity
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate14m_alphaOpacity(
    QAlphaPaintEnginePrivate *self) {
  return self->m_alphaOpacity;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_alphaOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate14m_alphaOpacity(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_alphaOpacity = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_advancedPen
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate13m_advancedPen(
    QAlphaPaintEnginePrivate *self) {
  return self->m_advancedPen;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_advancedPen
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate13m_advancedPen(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_advancedPen = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_advancedBrush
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate15m_advancedBrush(
    QAlphaPaintEnginePrivate *self) {
  return self->m_advancedBrush;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_advancedBrush
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate15m_advancedBrush(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_advancedBrush = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_complexTransform
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate18m_complexTransform(
    QAlphaPaintEnginePrivate *self) {
  return self->m_complexTransform;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_complexTransform
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate18m_complexTransform(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_complexTransform = value;
}

//  reads the data member bool
//      QAlphaPaintEnginePrivate::m_emulateProjectiveTransforms
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate29m_emulateProjectiveTransforms(
    QAlphaPaintEnginePrivate *self) {
  return self->m_emulateProjectiveTransforms;
}

//  writes the data member bool
//      QAlphaPaintEnginePrivate::m_emulateProjectiveTransforms
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate29m_emulateProjectiveTransforms(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_emulateProjectiveTransforms = value;
}

//  reads the data member bool QAlphaPaintEnginePrivate::m_continueCall
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAlphaPaintEnginePrivate14m_continueCall(
    QAlphaPaintEnginePrivate *self) {
  return self->m_continueCall;
}

//  writes the data member bool QAlphaPaintEnginePrivate::m_continueCall
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate14m_continueCall(
    QAlphaPaintEnginePrivate *self,
    bool value) {
  self->m_continueCall = value;
}

//  reads the data member QTransform QAlphaPaintEnginePrivate::m_transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_24QAlphaPaintEnginePrivate11m_transform(
    QAlphaPaintEnginePrivate *self) {
  return &self->m_transform;
}

//  writes the data member QTransform QAlphaPaintEnginePrivate::m_transform
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate11m_transform(
    QAlphaPaintEnginePrivate *self,
    const QTransform *value) {
  self->m_transform = *value;
}

//  reads the data member QPen QAlphaPaintEnginePrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_24QAlphaPaintEnginePrivate5m_pen(
    QAlphaPaintEnginePrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QAlphaPaintEnginePrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_24QAlphaPaintEnginePrivate5m_pen(
    QAlphaPaintEnginePrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

#endif  // !defined(QT_NO_PRINTER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PRINTER)

//  the QMetaType of QAlphaPaintEnginePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAlphaPaintEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QAlphaPaintEnginePrivate>());
}

#endif  // !defined(QT_NO_PRINTER)
