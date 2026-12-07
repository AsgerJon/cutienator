//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtPdfWidgets/qpdfview.h>
#include <QtPdfWidgets/QtPdfWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdfWidgets/private/qpdfview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qimage.h>
#include <QtCore/qpoint.h>
#include <QtPdf/qpdflink.h>
#include <QtGui/qtransform.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdfWidgets/qpdfview.h>
#include <QtPdfWidgets/private/qpdfview_p.h>
#include <QtPdf/qpdfpagerenderer.h>
#include <QtPdf/private/qtpdfglobal_p.h>
#include <QtGui/QGuiApplication>
#include <QtCore/QLoggingCategory>
#include <QtGui/QPainter>
#include <QtGui/QPaintEvent>
#include <QtPdf/QPdfDocument>
#include <QtPdf/QPdfPageNavigator>
#include <QtPdf/QPdfSearchModel>
#include <QtGui/QScreen>
#include <QtWidgets/QScrollBar>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 29, as _ZN15QPdfViewPrivateC1EP8QPdfView
inline QPdfViewPrivate::QPdfViewPrivate(QPdfView *q)
    : q_ptr(q)
    , m_document(nullptr)
    , m_pageNavigator(nullptr)
    , m_pageRenderer(nullptr)
    , m_pageMode(QPdfView::PageMode::SinglePage)
    , m_zoomMode(QPdfView::ZoomMode::Custom)
    , m_zoomFactor(1.0)
    , m_pageSpacing(3)
    , m_documentMargins(6, 6, 6, 6)
    , m_blockPageScrolling(false)
    , m_pageCacheLimit(20)
    , m_screenResolution(QGuiApplication::primaryScreen()->logicalDotsPerInch() / 72.0)
{
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 45, as _ZN15QPdfViewPrivate4initEv
inline void QPdfViewPrivate::init()
{
    Q_Q(QPdfView);

    m_pageNavigator = new QPdfPageNavigator(q);
    m_pageRenderer = new QPdfPageRenderer(q);
    m_pageRenderer->setRenderMode(QPdfPageRenderer::RenderMode::MultiThreaded);
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 54, as _ZN15QPdfViewPrivate21documentStatusChangedEN12QPdfDocument6StatusE
inline void QPdfViewPrivate::documentStatusChanged(QPdfDocument::Status status)
{
    if (status == QPdfDocument::Status::Ready)
        updateDocumentLayout();
    invalidatePageCache();
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 61, as _ZN15QPdfViewPrivate18currentPageChangedEi
inline void QPdfViewPrivate::currentPageChanged(int currentPage)
{
    Q_Q(QPdfView);

    if (m_blockPageScrolling)
        return;

    q->verticalScrollBar()->setValue(yPositionForPage(currentPage));

    if (m_pageMode == QPdfView::PageMode::SinglePage)
        invalidateDocumentLayout();
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 74, as _ZN15QPdfViewPrivate18currentZoomChangedEd
inline void QPdfViewPrivate::currentZoomChanged(qreal currentZoom)
{
    Q_Q(QPdfView);
    q->setZoomFactor(currentZoom);
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 80, as _ZN15QPdfViewPrivate17calculateViewportEv
inline void QPdfViewPrivate::calculateViewport()
{
    Q_Q(QPdfView);

    const int x = q->horizontalScrollBar()->value();
    const int y = q->verticalScrollBar()->value();
    const int width = q->viewport()->width();
    const int height = q->viewport()->height();

    setViewport(QRect(x, y, width, height));
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 92, as _ZN15QPdfViewPrivate11setViewportE5QRect
inline void QPdfViewPrivate::setViewport(QRect viewport)
{
    if (m_viewport == viewport)
        return;

    const QSize oldSize = m_viewport.size();

    m_viewport = viewport;

    if (oldSize != m_viewport.size()) {
        updateDocumentLayout();

        if (m_zoomMode != QPdfView::ZoomMode::Custom) {
            invalidatePageCache();
        }
    }

    if (m_pageMode == QPdfView::PageMode::MultiPage) {
        // An imaginary, 2px height line at the upper half of the viewport, which is used to
        // determine which page is currently located there -> we propagate that as 'current' page
        // to the QPdfPageNavigator object
        const QRect currentPageLine(m_viewport.x(), m_viewport.y() + m_viewport.height() * 0.4, m_viewport.width(), 2);

        int currentPage = 0;
        for (auto it = m_documentLayout.pageGeometryAndScale.cbegin();
             it != m_documentLayout.pageGeometryAndScale.cend(); ++it) {
            const QRect pageGeometry = it.value().first;
            if (pageGeometry.intersects(currentPageLine)) {
                currentPage = it.key();
                break;
            }
        }

        if (currentPage != m_pageNavigator->currentPage()) {
            m_blockPageScrolling = true;
            // ΤODO give location on the page
            m_pageNavigator->jump(currentPage, {}, m_zoomFactor);
            m_blockPageScrolling = false;
        }
    }
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 134, as _ZN15QPdfViewPrivate16updateScrollBarsEv
inline void QPdfViewPrivate::updateScrollBars()
{
    Q_Q(QPdfView);

    const QSize p = q->viewport()->size();
    const QSize v = m_documentLayout.documentSize;

    q->horizontalScrollBar()->setRange(0, v.width() - p.width());
    q->horizontalScrollBar()->setPageStep(p.width());
    q->verticalScrollBar()->setRange(0, v.height() - p.height());
    q->verticalScrollBar()->setPageStep(p.height());
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 199, as _ZN15QPdfViewPrivate12pageRenderedEi5QSizeRK6QImagey
inline void QPdfViewPrivate::pageRendered(int pageNumber, QSize imageSize, const QImage &image, quint64 requestId)
{
    Q_Q(QPdfView);

    Q_UNUSED(imageSize);
    Q_UNUSED(requestId);

    if (!m_cachedPagesLRU.contains(pageNumber)) {
        if (m_cachedPagesLRU.size() > m_pageCacheLimit)
            m_pageCache.remove(m_cachedPagesLRU.takeFirst());

        m_cachedPagesLRU.append(pageNumber);
    }

    m_pageCache.insert(pageNumber, image);

    q->viewport()->update();
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 218, as _ZN15QPdfViewPrivate24invalidateDocumentLayoutEv
inline void QPdfViewPrivate::invalidateDocumentLayout()
{
    updateDocumentLayout();
    invalidatePageCache();
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 224, as _ZN15QPdfViewPrivate19invalidatePageCacheEv
inline void QPdfViewPrivate::invalidatePageCache()
{
    Q_Q(QPdfView);

    m_pageCache.clear();
    q->viewport()->update();
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 307, as _ZNK15QPdfViewPrivate16yPositionForPageEi
inline qreal QPdfViewPrivate::yPositionForPage(int pageNumber) const
{
    const auto it = m_documentLayout.pageGeometryAndScale.constFind(pageNumber);
    if (it == m_documentLayout.pageGeometryAndScale.cend())
        return 0.0;

    return (*it).first.y();
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 316, as _ZN15QPdfViewPrivate12pagePositionERK7QPointF
inline QPdfLink QPdfViewPrivate::pagePosition(const QPointF &viewPosition)
{
    for (auto it = m_documentLayout.pageGeometryAndScale.cbegin();
         it != m_documentLayout.pageGeometryAndScale.cend(); ++it) {
        const int page = it.key();
        const QTransform screenInvTransform = screenScaleTransform(page).inverted();
        const QRect pageGeometry = it.value().first;
        if (pageGeometry.contains(viewPosition.toPoint())) {
            QPointF posInPoints = screenInvTransform.map(viewPosition - pageGeometry.topLeft()
                                                         + m_viewport.topLeft());
            return QPdfLink(page, posInPoints, 1);
        }
    }
    return {}; // invalid: not found
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 332, as _ZNK15QPdfViewPrivate20screenScaleTransformEi
inline QTransform QPdfViewPrivate::screenScaleTransform(int page) const
{
    qreal scale = m_screenResolution * m_zoomFactor;
    switch (m_zoomMode) {
    case QPdfView::ZoomMode::FitToWidth:
    case QPdfView::ZoomMode::FitInView:
        scale = m_screenResolution * m_documentLayout.pageGeometryAndScale[page].second;
        break;
    default:
        break;
    }

    return QTransform::fromScale(scale, scale);
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 232, as _ZNK15QPdfViewPrivate23calculateDocumentLayoutEv
inline QPdfViewPrivate::DocumentLayout QPdfViewPrivate::calculateDocumentLayout() const
{
    // The DocumentLayout describes a virtual layout where all pages are positioned inside
    //    - For SinglePage mode, this is just an area as large as the current page surrounded
    //      by the m_documentMargins.
    //    - For MultiPage mode, this is the area that is covered by all pages which are placed
    //      below each other, with m_pageSpacing inbetween and surrounded by m_documentMargins

    DocumentLayout documentLayout;

    if (!m_document || m_document->status() != QPdfDocument::Status::Ready)
        return documentLayout;

    QHash<int, QPair<QRect, qreal>> pageGeometryAndScale;

    const int pageCount = m_document->pageCount();

    int totalWidth = 0;

    const int startPage = (m_pageMode == QPdfView::PageMode::SinglePage ? m_pageNavigator->currentPage() : 0);
    const int endPage = (m_pageMode == QPdfView::PageMode::SinglePage ? m_pageNavigator->currentPage() + 1 : pageCount);

    // calculate page sizes
    for (int page = startPage; page < endPage; ++page) {
        QSize pageSize;
        qreal pageScale = m_zoomFactor;
        if (m_zoomMode == QPdfView::ZoomMode::Custom) {
            pageSize = QSizeF(m_document->pagePointSize(page) * m_screenResolution * m_zoomFactor).toSize();
        } else if (m_zoomMode == QPdfView::ZoomMode::FitToWidth) {
            pageSize = QSizeF(m_document->pagePointSize(page) * m_screenResolution).toSize();
            pageScale = (qreal(m_viewport.width() - m_documentMargins.left() - m_documentMargins.right()) /
                         qreal(pageSize.width()));
            pageSize *= pageScale;
        } else if (m_zoomMode == QPdfView::ZoomMode::FitInView) {
            const QSize viewportSize(m_viewport.size() +
                                     QSize(-m_documentMargins.left() - m_documentMargins.right(), -m_pageSpacing));

            pageSize = QSizeF(m_document->pagePointSize(page) * m_screenResolution).toSize();
            QSize scaledSize = pageSize.scaled(viewportSize, Qt::KeepAspectRatio);
            // because of KeepAspectRatio, the ratio of widths should be the same as the ratio of heights
            pageScale = qreal(scaledSize.width()) / qreal(pageSize.width());
            pageSize = scaledSize;
        }

        totalWidth = qMax(totalWidth, pageSize.width());

        pageGeometryAndScale[page] = {QRect(QPoint(0, 0), pageSize), pageScale};
    }

    totalWidth += m_documentMargins.left() + m_documentMargins.right();

    int pageY = m_documentMargins.top();

    // calculate page positions
    for (int page = startPage; page < endPage; ++page) {
        const QSize pageSize = pageGeometryAndScale[page].first.size();

        // center horizontal inside the viewport
        const int pageX = (qMax(totalWidth, m_viewport.width()) - pageSize.width()) / 2;

        pageGeometryAndScale[page].first.moveTopLeft(QPoint(pageX, pageY));

        pageY += pageSize.height() + m_pageSpacing;
    }

    pageY += m_documentMargins.bottom();

    documentLayout.pageGeometryAndScale = pageGeometryAndScale;

    // calculate overall document size
    documentLayout.documentSize = QSize(totalWidth, pageY);

    return documentLayout;
}

//  from ../qtwebengine/src/pdfwidgets/qpdfview.cpp, line 347, as _ZN15QPdfViewPrivate20updateDocumentLayoutEv
inline void QPdfViewPrivate::updateDocumentLayout()
{
    m_documentLayout = calculateDocumentLayout();

    updateScrollBars();
}
//  -----------------------------------------------------------------------

//  QPdfView *QPdfViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPdfView *ritual_ZN15QPdfViewPrivate6q_funcEv(QPdfViewPrivate *self) {
  return self->q_func();
}

//  const QPdfView *QPdfViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPdfView *ritual_ZNK15QPdfViewPrivate6q_funcEv(
    const QPdfViewPrivate *self) {
  return self->q_func();
}

//  QPdfViewPrivate::QPdfViewPrivate(QPdfView *q)
extern "C" Q_DECL_EXPORT
QPdfViewPrivate *ritual_ZN15QPdfViewPrivateC1EP8QPdfView(QPdfView *q) {
  return new QPdfViewPrivate(q);
}

//  void QPdfViewPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate4initEv(QPdfViewPrivate *self) {
  self->init();
}

//  void QPdfViewPrivate::documentStatusChanged(QPdfDocument::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate21documentStatusChangedEN12QPdfDocument6StatusE(
    QPdfViewPrivate *self,
    QPdfDocument::Status status) {
  self->documentStatusChanged(status);
}

//  void QPdfViewPrivate::currentPageChanged(int currentPage)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate18currentPageChangedEi(
    QPdfViewPrivate *self,
    int currentPage) {
  self->currentPageChanged(currentPage);
}

//  void QPdfViewPrivate::currentZoomChanged(qreal currentZoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate18currentZoomChangedEd(
    QPdfViewPrivate *self,
    qreal currentZoom) {
  self->currentZoomChanged(currentZoom);
}

//  void QPdfViewPrivate::calculateViewport()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate17calculateViewportEv(QPdfViewPrivate *self) {
  self->calculateViewport();
}

//  void QPdfViewPrivate::setViewport(QRect viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate11setViewportE5QRect(
    QPdfViewPrivate *self,
    const QRect *viewport) {
  self->setViewport(*viewport);
}

//  void QPdfViewPrivate::updateScrollBars()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate16updateScrollBarsEv(QPdfViewPrivate *self) {
  self->updateScrollBars();
}

//  void QPdfViewPrivate::pageRendered(int pageNumber, QSize imageSize, const
//      QImage &image, quint64 requestId)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate12pageRenderedEi5QSizeRK6QImagey(
    QPdfViewPrivate *self,
    int pageNumber,
    const QSize *imageSize,
    const QImage *image,
    quint64 requestId) {
  self->pageRendered(pageNumber, *imageSize, *image, requestId);
}

//  void QPdfViewPrivate::invalidateDocumentLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate24invalidateDocumentLayoutEv(
    QPdfViewPrivate *self) {
  self->invalidateDocumentLayout();
}

//  void QPdfViewPrivate::invalidatePageCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate19invalidatePageCacheEv(
    QPdfViewPrivate *self) {
  self->invalidatePageCache();
}

//  qreal QPdfViewPrivate::yPositionForPage(int page) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QPdfViewPrivate16yPositionForPageEi(
    const QPdfViewPrivate *self,
    int page) {
  return self->yPositionForPage(page);
}

//  QPdfLink QPdfViewPrivate::pagePosition(const QPointF &viewPosition)
extern "C" Q_DECL_EXPORT
QPdfLink *ritual_ZN15QPdfViewPrivate12pagePositionERK7QPointF(
    QPdfViewPrivate *self,
    const QPointF *viewPosition) {
  return new QPdfLink(self->pagePosition(*viewPosition));
}

//  QTransform QPdfViewPrivate::screenScaleTransform(int page) const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK15QPdfViewPrivate20screenScaleTransformEi(
    const QPdfViewPrivate *self,
    int page) {
  return new QTransform(self->screenScaleTransform(page));
}

//  DocumentLayout QPdfViewPrivate::calculateDocumentLayout() const
extern "C" Q_DECL_EXPORT
QPdfViewPrivate::DocumentLayout *ritual_ZNK15QPdfViewPrivate23calculateDocumentLayoutEv(
    const QPdfViewPrivate *self) {
  return new QPdfViewPrivate::DocumentLayout(
      self->calculateDocumentLayout());
}

//  void QPdfViewPrivate::updateDocumentLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate20updateDocumentLayoutEv(
    QPdfViewPrivate *self) {
  self->updateDocumentLayout();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmargins.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QPdfView * QPdfViewPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QPdfView *ritual_get_15QPdfViewPrivate5q_ptr(QPdfViewPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QPdfView * QPdfViewPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate5q_ptr(
    QPdfViewPrivate *self,
    QPdfView *value) {
  self->q_ptr = value;
}

//  reads the data member QPdfPageNavigator *
//      QPdfViewPrivate::m_pageNavigator
extern "C" Q_DECL_EXPORT
QPdfPageNavigator *ritual_get_15QPdfViewPrivate15m_pageNavigator(
    QPdfViewPrivate *self) {
  return self->m_pageNavigator;
}

//  writes the data member QPdfPageNavigator *
//      QPdfViewPrivate::m_pageNavigator
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate15m_pageNavigator(
    QPdfViewPrivate *self,
    QPdfPageNavigator *value) {
  self->m_pageNavigator = value;
}

//  reads the data member QPdfPageRenderer * QPdfViewPrivate::m_pageRenderer
extern "C" Q_DECL_EXPORT
QPdfPageRenderer *ritual_get_15QPdfViewPrivate14m_pageRenderer(
    QPdfViewPrivate *self) {
  return self->m_pageRenderer;
}

//  writes the data member QPdfPageRenderer * QPdfViewPrivate::m_pageRenderer
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate14m_pageRenderer(
    QPdfViewPrivate *self,
    QPdfPageRenderer *value) {
  self->m_pageRenderer = value;
}

//  reads the data member QPdfView::PageMode QPdfViewPrivate::m_pageMode
extern "C" Q_DECL_EXPORT
QPdfView::PageMode ritual_get_15QPdfViewPrivate10m_pageMode(
    QPdfViewPrivate *self) {
  return self->m_pageMode;
}

//  writes the data member QPdfView::PageMode QPdfViewPrivate::m_pageMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate10m_pageMode(
    QPdfViewPrivate *self,
    QPdfView::PageMode value) {
  self->m_pageMode = value;
}

//  reads the data member QPdfView::ZoomMode QPdfViewPrivate::m_zoomMode
extern "C" Q_DECL_EXPORT
QPdfView::ZoomMode ritual_get_15QPdfViewPrivate10m_zoomMode(
    QPdfViewPrivate *self) {
  return self->m_zoomMode;
}

//  writes the data member QPdfView::ZoomMode QPdfViewPrivate::m_zoomMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate10m_zoomMode(
    QPdfViewPrivate *self,
    QPdfView::ZoomMode value) {
  self->m_zoomMode = value;
}

//  reads the data member qreal QPdfViewPrivate::m_zoomFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QPdfViewPrivate12m_zoomFactor(QPdfViewPrivate *self) {
  return self->m_zoomFactor;
}

//  writes the data member qreal QPdfViewPrivate::m_zoomFactor
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate12m_zoomFactor(
    QPdfViewPrivate *self,
    qreal value) {
  self->m_zoomFactor = value;
}

//  reads the data member int QPdfViewPrivate::m_currentSearchResultIndex
extern "C" Q_DECL_EXPORT
int ritual_get_15QPdfViewPrivate26m_currentSearchResultIndex(
    QPdfViewPrivate *self) {
  return self->m_currentSearchResultIndex;
}

//  writes the data member int QPdfViewPrivate::m_currentSearchResultIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate26m_currentSearchResultIndex(
    QPdfViewPrivate *self,
    int value) {
  self->m_currentSearchResultIndex = value;
}

//  reads the data member int QPdfViewPrivate::m_pageSpacing
extern "C" Q_DECL_EXPORT
int ritual_get_15QPdfViewPrivate13m_pageSpacing(QPdfViewPrivate *self) {
  return self->m_pageSpacing;
}

//  writes the data member int QPdfViewPrivate::m_pageSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate13m_pageSpacing(
    QPdfViewPrivate *self,
    int value) {
  self->m_pageSpacing = value;
}

//  reads the data member QMargins QPdfViewPrivate::m_documentMargins
extern "C" Q_DECL_EXPORT
QMargins *ritual_get_15QPdfViewPrivate17m_documentMargins(
    QPdfViewPrivate *self) {
  return &self->m_documentMargins;
}

//  writes the data member QMargins QPdfViewPrivate::m_documentMargins
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate17m_documentMargins(
    QPdfViewPrivate *self,
    const QMargins *value) {
  self->m_documentMargins = *value;
}

//  reads the data member bool QPdfViewPrivate::m_blockPageScrolling
extern "C" Q_DECL_EXPORT
bool ritual_get_15QPdfViewPrivate20m_blockPageScrolling(
    QPdfViewPrivate *self) {
  return self->m_blockPageScrolling;
}

//  writes the data member bool QPdfViewPrivate::m_blockPageScrolling
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate20m_blockPageScrolling(
    QPdfViewPrivate *self,
    bool value) {
  self->m_blockPageScrolling = value;
}

//  reads the data member QMetaObject::Connection
//      QPdfViewPrivate::m_documentStatusChangedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_15QPdfViewPrivate33m_documentStatusChangedConnection(
    QPdfViewPrivate *self) {
  return &self->m_documentStatusChangedConnection;
}

//  writes the data member QMetaObject::Connection
//      QPdfViewPrivate::m_documentStatusChangedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate33m_documentStatusChangedConnection(
    QPdfViewPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_documentStatusChangedConnection = *value;
}

//  reads the data member QRect QPdfViewPrivate::m_viewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15QPdfViewPrivate10m_viewport(QPdfViewPrivate *self) {
  return &self->m_viewport;
}

//  writes the data member QRect QPdfViewPrivate::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate10m_viewport(
    QPdfViewPrivate *self,
    const QRect *value) {
  self->m_viewport = *value;
}

//  reads the data member QHash<int, QImage> QPdfViewPrivate::m_pageCache
extern "C" Q_DECL_EXPORT
QHash<int, QImage> *ritual_get_15QPdfViewPrivate11m_pageCache(
    QPdfViewPrivate *self) {
  return &self->m_pageCache;
}

//  writes the data member QHash<int, QImage> QPdfViewPrivate::m_pageCache
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate11m_pageCache(
    QPdfViewPrivate *self,
    const QHash<int, QImage> *value) {
  self->m_pageCache = *value;
}

//  reads the data member QList<int> QPdfViewPrivate::m_cachedPagesLRU
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_15QPdfViewPrivate16m_cachedPagesLRU(
    QPdfViewPrivate *self) {
  return &self->m_cachedPagesLRU;
}

//  writes the data member QList<int> QPdfViewPrivate::m_cachedPagesLRU
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate16m_cachedPagesLRU(
    QPdfViewPrivate *self,
    const QList<int> *value) {
  self->m_cachedPagesLRU = *value;
}

//  reads the data member int QPdfViewPrivate::m_pageCacheLimit
extern "C" Q_DECL_EXPORT
int ritual_get_15QPdfViewPrivate16m_pageCacheLimit(QPdfViewPrivate *self) {
  return self->m_pageCacheLimit;
}

//  writes the data member int QPdfViewPrivate::m_pageCacheLimit
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate16m_pageCacheLimit(
    QPdfViewPrivate *self,
    int value) {
  self->m_pageCacheLimit = value;
}

//  reads the data member DocumentLayout QPdfViewPrivate::m_documentLayout
extern "C" Q_DECL_EXPORT
QPdfViewPrivate::DocumentLayout *ritual_get_15QPdfViewPrivate16m_documentLayout(
    QPdfViewPrivate *self) {
  return &self->m_documentLayout;
}

//  writes the data member DocumentLayout QPdfViewPrivate::m_documentLayout
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate16m_documentLayout(
    QPdfViewPrivate *self,
    const QPdfViewPrivate::DocumentLayout *value) {
  self->m_documentLayout = *value;
}

//  reads the data member qreal QPdfViewPrivate::m_screenResolution
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QPdfViewPrivate18m_screenResolution(
    QPdfViewPrivate *self) {
  return self->m_screenResolution;
}

//  writes the data member qreal QPdfViewPrivate::m_screenResolution
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate18m_screenResolution(
    QPdfViewPrivate *self,
    qreal value) {
  self->m_screenResolution = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtPdf/qpdfdocument.h>
#include <QtPdf/qpdfsearchmodel.h>

//  reads the data member QPointer<QPdfDocument> QPdfViewPrivate::m_document
extern "C" Q_DECL_EXPORT
QPdfDocument *ritual_get_15QPdfViewPrivate10m_document(
    QPdfViewPrivate *self) {
  return (self->m_document).data();
}

//  writes the data member QPointer<QPdfDocument> QPdfViewPrivate::m_document
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate10m_document(
    QPdfViewPrivate *self,
    QPdfDocument *value) {
  self->m_document = QPointer<QPdfDocument>(value);
}

//  reads the data member QPointer<QPdfSearchModel>
//      QPdfViewPrivate::m_searchModel
extern "C" Q_DECL_EXPORT
QPdfSearchModel *ritual_get_15QPdfViewPrivate13m_searchModel(
    QPdfViewPrivate *self) {
  return (self->m_searchModel).data();
}

//  writes the data member QPointer<QPdfSearchModel>
//      QPdfViewPrivate::m_searchModel
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate13m_searchModel(
    QPdfViewPrivate *self,
    QPdfSearchModel *value) {
  self->m_searchModel = QPointer<QPdfSearchModel>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPdfViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfViewPrivate() {
  return new QMetaType(QMetaType::fromType<QPdfViewPrivate>());
}
