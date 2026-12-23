//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdfWidgets/qpdfview.h, Qt 6.12.0. Changes made here are lost, save the
//  drawing of CuteQPdfView, written by hand on 2026-12-21, and 'setDocument'
//  and 'document' with 'cuteEmpty', written by hand on 2026-12-23, and the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtPdfWidgets/qpdfview.h>
#include <QtCore/qstring.h>
#include <QtCore/qmargins.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <climits>
#include <cmath>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qlist.h>
#include <QtCore/qmargins.h>
#include <QtCore/qpointer.h>
#include <QtCore/qrect.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtGui/qevent.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qimage.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpen.h>
#include <QtGui/qregion.h>
#include <QtGui/qscreen.h>
#include <QtGui/qtransform.h>
#include <QtWidgets/qscrollbar.h>
#include <QtPdf/qpdfdocument.h>
#include <QtPdf/qpdfdocumentrenderoptions.h>
#include <QtPdf/qpdflink.h>
#include <QtPdf/qpdfpagenavigator.h>
#include <QtPdf/qpdfsearchmodel.h>

//  Only a class built on QPdfView may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQPdfView : QPdfView {
  using QPdfView::paintEvent;
  using QPdfView::resizeEvent;
  using QPdfView::scrollContentsBy;
  using QPdfView::mousePressEvent;
  using QPdfView::mouseMoveEvent;
  using QPdfView::mouseReleaseEvent;
  using QPdfView::wheelEvent;
};

//  A QPdfView that Python can take functions over in. Every QPdfView
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPdfViewCall0)(const void *, QPaintEvent *, int *);
typedef void (*CuteQPdfViewCall1)(const void *, QResizeEvent *, int *);
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall2)(const void *, int, int, int *);
#endif  // QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall3)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPdfViewCall4)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPdfViewCall5)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQPdfViewCall6)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQPdfViewCall7)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQPdfViewCall8)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall9)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef bool (*CuteQPdfViewCall10)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef bool (*CuteQPdfViewCall11)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef bool (*CuteQPdfViewCall12)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall13)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall14)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall15)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall16)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall17)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall18)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall19)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQPdfViewCall20)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
typedef void (*CuteQPdfViewCall21)(const void *, QEvent *, int *);
typedef void (*CuteQPdfViewCall22)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQPdfViewCall23)(const void *, int *);
typedef void (*CuteQPdfViewCall24)(const void *, bool, int *);
typedef int (*CuteQPdfViewCall25)(const void *, int, int *);
typedef bool (*CuteQPdfViewCall26)(const void *, int *);
typedef void * (*CuteQPdfViewCall27)(const void *, int *);
typedef void (*CuteQPdfViewCall28)(const void *, QKeyEvent *, int *);
typedef void (*CuteQPdfViewCall29)(const void *, QFocusEvent *, int *);
typedef void (*CuteQPdfViewCall30)(const void *, QFocusEvent *, int *);
typedef void (*CuteQPdfViewCall31)(const void *, QEnterEvent *, int *);
typedef void (*CuteQPdfViewCall32)(const void *, QEvent *, int *);
typedef void (*CuteQPdfViewCall33)(const void *, QMoveEvent *, int *);
typedef void (*CuteQPdfViewCall34)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQPdfViewCall35)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQPdfViewCall36)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQPdfViewCall37)(const void *, QShowEvent *, int *);
typedef void (*CuteQPdfViewCall38)(const void *, QHideEvent *, int *);
typedef bool (*CuteQPdfViewCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQPdfViewCall40)(const void *, int, int *);
typedef void (*CuteQPdfViewCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQPdfViewCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQPdfViewCall43)(const void *, int *);
typedef void (*CuteQPdfViewCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQPdfViewCall45)(const void *, int, int *);
typedef bool (*CuteQPdfViewCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfViewCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfViewCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfViewCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfViewCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfViewCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  Written by hand on 2026-12-21 (his word "draw"), kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's QPdfView draws each page it shows
//  whole, at the zoom, and keeps the last 21 pages so drawn (Qt's
//  qpdfview.cpp, 'paintEvent' and 'QPdfViewPrivate::pageRendered'): an
//  A4 page at 'setZoomFactor(4.0)' takes 54 MB, 21 of them 1.1 GB. The
//  QPdfView Python makes draws instead only what lies of each page on
//  the screen, by Qt's public 'QPdfDocument::render' with a clip, and
//  keeps one picture of the screen (8 MB at 1920 x 1080 dots), which it
//  moves while scrolling, so that only the strip coming into view is
//  drawn. Where each page lies is worked out as Qt's
//  'QPdfViewPrivate::calculateDocumentLayout' does (qpdfview.cpp,
//  234-307), from QPdfView's public functions, and the results of a
//  search are marked as Qt's 'QPdfView::paintEvent' marks them
//  (qpdfview.cpp, 706-728). Qt's own drawing, and its keeping of pages,
//  is never asked for.

//  One page as shown: its number, where it lies in the document, in dots
//  of the screen, and its zoom.
struct CutePdfPage {
  int page;
  QRect geometry;
  qreal scale;

  bool operator==(const CutePdfPage &other) const {
    return page == other.page && geometry == other.geometry
        && scale == other.scale;
  }
};

//  The most a kept picture of the screen may hold: that of a screen of
//  7680 x 4320 dots, 133 MB. A larger view is drawn in bands of at most
//  this, and nothing is kept.
static const qint64 CutePdfPictureCeiling = qint64(7680) * 4320 * 4;

//  How far a page may lie and how large it may be, in dots of the
//  screen: pages past it are left out, so that their dots on the device
//  still fit in an int.
static const qint64 CutePdfReach = qint64(INT_MAX) / 16;

//  The primary screen's dots per point, as Qt takes it for a QPdfView
//  (qpdfview.cpp, 43).
static qreal cutePdfResolution() {
  QScreen *screen = QGuiApplication::primaryScreen();
  if (!screen)
    return 96.0 / 72.0;
  return screen->logicalDotsPerInch() / 72.0;
}

//  What a QPdfView of Python keeps from one drawing to the next.
struct CutePdfScreen {
  //  Taken once as the view is made, as QPdfViewPrivate takes it.
  qreal resolution = cutePdfResolution();
  QPointer<QPdfDocument> document;
  QMetaObject::Connection watching;
  //  The size of each page in points, as asked of the document.
  QList<QSizeF> sizes;
  //  The background and the pages as last drawn, in dots of the device;
  //  'shown' is the part of the document it holds.
  QImage picture;
  QRect shown;
  QList<CutePdfPage> pages;
  qreal ratio = 0;
  QBrush background;

  void forget() {
    sizes.clear();
    picture = QImage();
    pages.clear();
  }

  ~CutePdfScreen() {
    QObject::disconnect(watching);
  }
};

//  A size in dots a page may take: not negative, and not past
//  CutePdfReach.
static bool cutePdfFits(const QSizeF &dots) {
  return dots.width() >= 0 && dots.height() >= 0
      && dots.width() <= CutePdfReach && dots.height() <= CutePdfReach;
}

//  A rectangle in dots of the screen as dots of the device, rounded as
//  Qt rounds 'QPoint * qreal' and 'QSize * qreal'; an empty one where
//  those would not fit in an int.
static QRect cutePdfDevice(const QRect &rect, qreal ratio) {
  const qreal most = qreal(INT_MAX) / 4;
  const qreal left = rect.x() * ratio;
  const qreal top = rect.y() * ratio;
  const qreal width = rect.width() * ratio;
  const qreal height = rect.height() * ratio;
  if (!(std::fabs(left) <= most && std::fabs(top) <= most
        && width >= 0 && width <= most && height >= 0 && height <= most))
    return QRect();
  return QRect(QPoint(qRound(left), qRound(top)),
               QSize(qRound(width), qRound(height)));
}

//  Notes the view's document, forgetting what was drawn of the one
//  before. A document that loads anew is forgotten too ('statusChanged'),
//  as Qt then forgets the pages it drew (qpdfview.cpp, 56-61).
static void cutePdfFollow(CutePdfScreen &screen, QPdfView *view,
                          bool watch) {
  QPdfDocument *document = view->document();
  if (screen.document == document)
    return;
  QObject::disconnect(screen.watching);
  screen.watching = QMetaObject::Connection();
  screen.document = document;
  screen.forget();
  if (watch && document) {
    CutePdfScreen *held = &screen;
    screen.watching = QObject::connect(
        document, &QPdfDocument::statusChanged, view,
        [held]() { held->forget(); });
  }
}

//  The size of a page in points, asked of the document once.
static QSizeF cutePdfPageSize(CutePdfScreen &screen,
                              QPdfDocument *document, int page) {
  const int count = document->pageCount();
  if (screen.sizes.size() != count) {
    screen.sizes.clear();
    screen.sizes.resize(count);
  }
  if (!screen.sizes.at(page).isValid())
    screen.sizes[page] = document->pagePointSize(page);
  return screen.sizes.at(page);
}

//  Where each page lies, as Qt's 'calculateDocumentLayout' places it
//  (qpdfview.cpp, 234-307). It leaves out a page the document lacks, a
//  page whose size Qt could not keep in an int, and pages past
//  CutePdfReach.
static QList<CutePdfPage> cutePdfLayout(QPdfView *view,
                                        CutePdfScreen &screen,
                                        const QSize &port) {
  QList<CutePdfPage> pages;
  QPdfDocument *document = view->document();
  if (!document || document->status() != QPdfDocument::Status::Ready)
    return pages;
  const int count = document->pageCount();
  const bool single = view->pageMode() == QPdfView::PageMode::SinglePage;
  const qint64 first = single ? view->pageNavigator()->currentPage() : 0;
  const qint64 end = single ? first + 1 : count;
  const QPdfView::ZoomMode mode = view->zoomMode();
  const qreal zoom = view->zoomFactor();
  const qreal resolution = screen.resolution;
  const QMargins margins = view->documentMargins();
  const int spacing = view->pageSpacing();
  int widest = 0;
  for (qint64 page = first; page < end; ++page) {
    if (page < 0 || page >= count)
      continue;
    const QSizeF points = cutePdfPageSize(screen, document, int(page));
    qreal scale = zoom;
    QSize size;
    if (mode == QPdfView::ZoomMode::Custom) {
      const QSizeF dots = points * resolution * zoom;
      if (!cutePdfFits(dots))
        continue;
      size = dots.toSize();
    } else {
      const QSizeF dots = points * resolution;
      if (!cutePdfFits(dots))
        continue;
      const QSize natural = dots.toSize();
      if (natural.width() <= 0 || natural.height() <= 0)
        continue;
      if (mode == QPdfView::ZoomMode::FitToWidth) {
        scale = qreal(port.width() - margins.left() - margins.right())
            / qreal(natural.width());
        const QSizeF wide = QSizeF(natural) * scale;
        if (!cutePdfFits(wide))
          continue;
        size = QSize(qRound(wide.width()), qRound(wide.height()));
      } else {
        const QSize room =
            port + QSize(-margins.left() - margins.right(), -spacing);
        size = natural.scaled(room, Qt::KeepAspectRatio);
        scale = qreal(size.width()) / qreal(natural.width());
      }
    }
    widest = qMax(widest, size.width());
    pages.append(CutePdfPage{int(page), QRect(QPoint(0, 0), size), scale});
  }
  const qint64 across =
      qint64(widest) + margins.left() + margins.right();
  qint64 top = margins.top();
  QList<CutePdfPage> placed;
  for (CutePdfPage entry : pages) {
    if (top > CutePdfReach || top < -CutePdfReach)
      break;
    const qint64 left =
        (qMax(across, qint64(port.width())) - entry.geometry.width()) / 2;
    if (left > CutePdfReach || left < -CutePdfReach)
      break;
    entry.geometry.moveTopLeft(QPoint(int(left), int(top)));
    placed.append(entry);
    top += qint64(entry.geometry.height()) + spacing;
  }
  return placed;
}

//  Draws the part 'part' of the document (in dots of the device) with
//  'painter', whose (0, 0) is 'origin' of the document: the background,
//  each page white as Qt draws it, and over it what lies there of the
//  page, drawn by 'QPdfDocument::render' at the page's whole size but
//  only as large as the part.
static void cutePdfPaintPart(QPainter &painter, QPdfDocument *document,
                             const QList<CutePdfPage> &pages,
                             const QRect &part, const QPoint &origin,
                             qreal ratio, const QBrush &background) {
  painter.fillRect(part.translated(-origin), background);
  for (const CutePdfPage &entry : pages) {
    const QRect whole = cutePdfDevice(entry.geometry, ratio);
    const QRect piece = whole.intersected(part);
    if (piece.isEmpty())
      continue;
    painter.fillRect(piece.translated(-origin), Qt::white);
    if (!document)
      continue;
    const QRect clip = piece.translated(-whole.topLeft());
    QPdfDocumentRenderOptions options;
    options.setScaledSize(whole.size());
    //  Qt's 'render' scales the page by the clip's 'right() - left()'
    //  over the picture's width (qpdfdocument.cpp, 949-971), one dot
    //  short of the clip's width: a clip one dot wider and higher than
    //  the picture makes that the page's own scale.
    options.setScaledClipRect(
        QRect(clip.topLeft(), clip.size() + QSize(1, 1)));
    const QImage image =
        document->render(entry.page, clip.size(), options);
    if (!image.isNull())
      painter.drawImage(piece.topLeft() - origin, image);
  }
}

//  Brings the kept picture to show 'seen' (in dots of the device): what
//  it held of it is moved, what it lacked is drawn. Other pages, another
//  background, or other dots of the device draw it all anew. False where
//  no picture is kept: one larger than CutePdfPictureCeiling, or no
//  memory for it.
static bool cutePdfRenew(CutePdfScreen &screen, QPdfDocument *document,
                         const QList<CutePdfPage> &pages,
                         const QRect &seen, qreal ratio,
                         const QBrush &background) {
  if (qint64(seen.width()) * seen.height() * 4 > CutePdfPictureCeiling) {
    screen.picture = QImage();
    return false;
  }
  const bool same = !screen.picture.isNull()
      && screen.picture.size() == seen.size() && screen.ratio == ratio
      && screen.background == background && screen.pages == pages;
  if (same && screen.shown == seen)
    return true;
  QImage picture(seen.size(), QImage::Format_ARGB32_Premultiplied);
  if (picture.isNull()) {
    screen.picture = QImage();
    return false;
  }
  picture.fill(Qt::transparent);
  QPainter painter(&picture);
  QRegion missing(seen);
  if (same && screen.shown.intersects(seen)) {
    painter.drawImage(screen.shown.topLeft() - seen.topLeft(),
                      screen.picture);
    missing -= QRegion(screen.shown);
  }
  screen.picture = QImage();
  for (const QRect &part : missing)
    cutePdfPaintPart(painter, document, pages, part, seen.topLeft(), ratio,
                     background);
  painter.end();
  screen.picture = picture;
  screen.shown = seen;
  screen.pages = pages;
  screen.ratio = ratio;
  screen.background = background;
  return true;
}

//  Marks the results of the view's search model as Qt does
//  (qpdfview.cpp, 706-728): each filled light blue, the current one
//  framed in cyan.
static void cutePdfMarkResults(QPainter &painter, QPdfView *view,
                               const QList<CutePdfPage> &pages,
                               const QRect &seen, qreal resolution) {
  QPdfSearchModel *model = view->searchModel();
  if (!model)
    return;
  const QColor highlight(0xB0, 0xC4, 0xDE, 0x80);
  const int frame = 2;
  const int half = frame / 2;
  const QMarginsF around(half, half, half, half);
  const int current = view->currentSearchResultIndex();
  const bool framed =
      current >= 0 && current < model->rowCount(QModelIndex());
  const QPdfLink chosen =
      framed ? model->resultAtIndex(current) : QPdfLink();
  for (const CutePdfPage &entry : pages) {
    if (!entry.geometry.intersects(seen))
      continue;
    const qreal scale = resolution * entry.scale;
    const QTransform transform = QTransform::fromScale(scale, scale);
    const QPointF at = entry.geometry.topLeft();
    const QList<QPdfLink> results = model->resultsOnPage(entry.page);
    for (const QPdfLink &result : results) {
      const QList<QRectF> rects = result.rectangles();
      for (const QRectF &rect : rects)
        painter.fillRect(
            transform.mapRect(rect.marginsAdded(around)).translated(at),
            highlight);
    }
    if (framed && chosen.page() == entry.page) {
      painter.setPen(QPen(QBrush(Qt::cyan), frame));
      const QList<QRectF> rects = chosen.rectangles();
      for (const QRectF &rect : rects)
        painter.drawRect(
            transform.mapRect(rect.marginsAdded(around)).translated(at));
    }
  }
}

//  The drawing of a QPdfView of Python, in place of Qt's
//  'QPdfView::paintEvent'. 'kept' is what the view keeps from one
//  drawing to the next; without it (a QPdfView Python did not make)
//  all that is seen is drawn each time.
static void cuteDrawPdfView(QPdfView *view, QPaintEvent *event,
                            CutePdfScreen *kept) {
  CutePdfScreen passing;
  CutePdfScreen &screen = kept ? *kept : passing;
  cutePdfFollow(screen, view, kept != nullptr);
  QPdfDocument *document = view->document();
  QWidget *port = view->viewport();
  const QRect seen(view->horizontalScrollBar()->value(),
                   view->verticalScrollBar()->value(), port->width(),
                   port->height());
  const QList<CutePdfPage> pages = cutePdfLayout(view, screen, seen.size());
  const qreal ratio = view->devicePixelRatioF();
  const QRect device = cutePdfDevice(seen, ratio);
  const QBrush background = view->palette().brush(QPalette::Dark);
  QPainter painter(port);
  if (device.isEmpty()) {
    painter.fillRect(event ? event->rect() : port->rect(), background);
  } else if (cutePdfRenew(screen, document, pages, device, ratio,
                          background)) {
    painter.drawImage(QRectF(QPointF(0, 0), QSizeF(seen.size())),
                      screen.picture, QRectF(screen.picture.rect()));
  } else {
    painter.save();
    painter.scale(1 / ratio, 1 / ratio);
    const qint64 rows = qMax<qint64>(
        1, CutePdfPictureCeiling / (4 * qint64(device.width())));
    for (qint64 top = device.top(); top <= device.bottom(); top += rows) {
      const qint64 height = qMin<qint64>(rows, device.bottom() - top + 1);
      const QRect band(device.left(), int(top), device.width(),
                       int(height));
      cutePdfPaintPart(painter, document, pages, band, device.topLeft(),
                       ratio, background);
    }
    painter.restore();
  }
  painter.translate(-seen.x(), -seen.y());
  cutePdfMarkResults(painter, view, pages, seen, screen.resolution);
}

class CuteQPdfView : public QPdfView {
public:
  using QPdfView::QPdfView;
  void *taken[52] = {};
  //  Written by hand on 2026-12-21: what its drawing keeps.
  CutePdfScreen cuteScreen;

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[1] = call;
      return true;
    }
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea16scrollContentsByEii")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13setupViewportEP7QWidget")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13viewportEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK19QAbstractScrollArea16viewportSizeHintEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[34] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[46] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QPdfView::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPdfViewCall0 cuteCall = reinterpret_cast<CuteQPdfViewCall0>(taken[0]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    //  Written by hand on 2026-12-21: its own drawing, not Qt's.
    cuteDrawPdfView(this, event, &cuteScreen);
  }

  //  void QPdfView::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPdfViewCall1 cuteCall = reinterpret_cast<CuteQPdfViewCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPdfView::resizeEvent(event);
  }

#if QT_CONFIG(scrollarea)
  //  void QPdfView::scrollContentsBy(int dx, int dy)
  void scrollContentsBy(int dx, int dy) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPdfViewCall2 cuteCall = reinterpret_cast<CuteQPdfViewCall2>(taken[2]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    QPdfView::scrollContentsBy(dx, dy);
  }
#endif  // QT_CONFIG(scrollarea)

  //  void QPdfView::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPdfViewCall3 cuteCall = reinterpret_cast<CuteQPdfViewCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPdfView::mousePressEvent(event);
  }

  //  void QPdfView::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPdfViewCall4 cuteCall = reinterpret_cast<CuteQPdfViewCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPdfView::mouseMoveEvent(event);
  }

  //  void QPdfView::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPdfViewCall5 cuteCall = reinterpret_cast<CuteQPdfViewCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPdfView::mouseReleaseEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QPdfView::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPdfViewCall6 cuteCall = reinterpret_cast<CuteQPdfViewCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPdfView::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPdfViewCall7 cuteCall = reinterpret_cast<CuteQPdfViewCall7>(taken[7]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::minimumSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::sizeHint() const
  QSize sizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPdfViewCall8 cuteCall = reinterpret_cast<CuteQPdfViewCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::sizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::setupViewport(QWidget *viewport)
  void setupViewport(QWidget *viewport) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPdfViewCall9 cuteCall = reinterpret_cast<CuteQPdfViewCall9>(taken[9]);
      cuteCall(this, viewport, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::setupViewport(viewport);
  }
#endif  // QT_CONFIG(scrollarea)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
  //  bool QAbstractScrollArea::eventFilter(QObject *a0, QEvent *a1)
  bool eventFilter(QObject *a0, QEvent *a1) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPdfViewCall10 cuteCall = reinterpret_cast<CuteQPdfViewCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractScrollArea::eventFilter(a0, a1);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
  //  bool QAbstractScrollArea::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPdfViewCall11 cuteCall = reinterpret_cast<CuteQPdfViewCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractScrollArea::event(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(scrollarea)
  //  bool QAbstractScrollArea::viewportEvent(QEvent *a0)
  bool viewportEvent(QEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPdfViewCall12 cuteCall = reinterpret_cast<CuteQPdfViewCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractScrollArea::viewportEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPdfViewCall13 cuteCall = reinterpret_cast<CuteQPdfViewCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::mouseDoubleClickEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPdfViewCall14 cuteCall = reinterpret_cast<CuteQPdfViewCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::contextMenuEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPdfViewCall15 cuteCall = reinterpret_cast<CuteQPdfViewCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPdfViewCall16 cuteCall = reinterpret_cast<CuteQPdfViewCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPdfViewCall17 cuteCall = reinterpret_cast<CuteQPdfViewCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPdfViewCall18 cuteCall = reinterpret_cast<CuteQPdfViewCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::dropEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPdfViewCall19 cuteCall = reinterpret_cast<CuteQPdfViewCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::viewportSizeHint() const
  QSize viewportSizeHint() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPdfViewCall20 cuteCall = reinterpret_cast<CuteQPdfViewCall20>(taken[20]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::viewportSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

  //  void QFrame::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPdfViewCall21 cuteCall = reinterpret_cast<CuteQPdfViewCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPdfViewCall22 cuteCall = reinterpret_cast<CuteQPdfViewCall22>(taken[22]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPdfViewCall23 cuteCall = reinterpret_cast<CuteQPdfViewCall23>(taken[23]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQPdfViewCall24 cuteCall = reinterpret_cast<CuteQPdfViewCall24>(taken[24]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQPdfViewCall25 cuteCall = reinterpret_cast<CuteQPdfViewCall25>(taken[25]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQPdfViewCall26 cuteCall = reinterpret_cast<CuteQPdfViewCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQPdfViewCall27 cuteCall = reinterpret_cast<CuteQPdfViewCall27>(taken[27]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQPdfViewCall28 cuteCall = reinterpret_cast<CuteQPdfViewCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQPdfViewCall29 cuteCall = reinterpret_cast<CuteQPdfViewCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQPdfViewCall30 cuteCall = reinterpret_cast<CuteQPdfViewCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQPdfViewCall31 cuteCall = reinterpret_cast<CuteQPdfViewCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQPdfViewCall32 cuteCall = reinterpret_cast<CuteQPdfViewCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQPdfViewCall33 cuteCall = reinterpret_cast<CuteQPdfViewCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQPdfViewCall34 cuteCall = reinterpret_cast<CuteQPdfViewCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQPdfViewCall35 cuteCall = reinterpret_cast<CuteQPdfViewCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQPdfViewCall36 cuteCall = reinterpret_cast<CuteQPdfViewCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQPdfViewCall37 cuteCall = reinterpret_cast<CuteQPdfViewCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQPdfViewCall38 cuteCall = reinterpret_cast<CuteQPdfViewCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::hideEvent(event);
  }

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQPdfViewCall39 cuteCall = reinterpret_cast<CuteQPdfViewCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQPdfViewCall40 cuteCall = reinterpret_cast<CuteQPdfViewCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQPdfViewCall41 cuteCall = reinterpret_cast<CuteQPdfViewCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQPdfViewCall42 cuteCall = reinterpret_cast<CuteQPdfViewCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQPdfViewCall43 cuteCall = reinterpret_cast<CuteQPdfViewCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQPdfViewCall44 cuteCall = reinterpret_cast<CuteQPdfViewCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQPdfViewCall45 cuteCall = reinterpret_cast<CuteQPdfViewCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQPdfViewCall46 cuteCall = reinterpret_cast<CuteQPdfViewCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQPdfViewCall47 cuteCall = reinterpret_cast<CuteQPdfViewCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQPdfViewCall48 cuteCall = reinterpret_cast<CuteQPdfViewCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQPdfViewCall49 cuteCall = reinterpret_cast<CuteQPdfViewCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQPdfViewCall50 cuteCall = reinterpret_cast<CuteQPdfViewCall50>(taken[50]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQPdfViewCall51 cuteCall = reinterpret_cast<CuteQPdfViewCall51>(taken[51]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QPdfView::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QPdfView::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPdfView::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QPdfView10metaObjectEv(const QPdfView *self) {
  return self->metaObject();
}

//  void *QPdfView::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QPdfView11qt_metacastEPKc(QPdfView *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPdfView::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QPdfView11qt_metacallEN11QMetaObject4CallEiPPv(
    QPdfView *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPdfView::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QPdfView2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QPdfView::tr(s, c, n));
}

//  QPdfView::QPdfView()
extern "C" Q_DECL_EXPORT
QPdfView *ritual_ZN8QPdfViewC1Ev() {
  return new CuteQPdfView();
}

//  QPdfView::QPdfView(QWidget *parent)
extern "C" Q_DECL_EXPORT
QPdfView *ritual_ZN8QPdfViewC1EP7QWidget(QWidget *parent) {
  return new CuteQPdfView(parent);
}

//  QPdfView::~QPdfView()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfViewD1Ev(QPdfView *self) {
  delete self;
}

//  By hand on 2026-12-23 (the ledger's P247): a view with no document. Qt's
//  model of the links inside of it keeps the bare address of the last one,
//  and reads there as it is handed another, or none; and the pages of the
//  last one stay laid out. So a view that had one and has none stands on an
//  empty one of its own, which nobody is told of.
static const char cuteNoDocument[] = "cuteNoDocument";

static bool cuteIsNone(const QPdfView *view, const QPdfDocument *document) {
  return document && document->parent() == view &&
         document->objectName() == QLatin1StringView(cuteNoDocument);
}

static void cuteEmpty(QPdfView *view) {
  auto *none = view->findChild<QPdfDocument *>(
      QLatin1StringView(cuteNoDocument), Qt::FindDirectChildrenOnly);
  if (!none) {
    none = new QPdfDocument(view);
    none->setObjectName(QLatin1StringView(cuteNoDocument));
  }
  const bool isBlocked = view->blockSignals(true);
  view->setDocument(none);
  //  Qt lays the pages out anew where the space between them changes.
  const int spacing = view->pageSpacing();
  view->setPageSpacing(spacing + 1);
  view->setPageSpacing(spacing);
  view->blockSignals(isBlocked);
}

//  void QPdfView::setDocument(QPdfDocument *document)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView11setDocumentEP12QPdfDocument(
    QPdfView *self,
    QPdfDocument *document) {
  QPdfDocument *const before = self->document();
  if (!document) {
    if (!before || cuteIsNone(self, before)) return;
    cuteEmpty(self);
    emit self->documentChanged(nullptr);
    return;
  }
  self->setDocument(document);
  if (before != document) {
    QObject::connect(document, &QObject::destroyed, self, [self] {
      if (!self->document()) cuteEmpty(self);
    });
  }
}

//  QPdfDocument *QPdfView::document() const
extern "C" Q_DECL_EXPORT
QPdfDocument *ritual_ZNK8QPdfView8documentEv(const QPdfView *self) {
  QPdfDocument *document = self->document();
  return cuteIsNone(self, document) ? nullptr : document;
}

//  QPdfSearchModel *QPdfView::searchModel() const
extern "C" Q_DECL_EXPORT
QPdfSearchModel *ritual_ZNK8QPdfView11searchModelEv(const QPdfView *self) {
  return self->searchModel();
}

//  void QPdfView::setSearchModel(QPdfSearchModel *searchModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView14setSearchModelEP15QPdfSearchModel(
    QPdfView *self,
    QPdfSearchModel *searchModel) {
  self->setSearchModel(searchModel);
}

//  int QPdfView::currentSearchResultIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QPdfView24currentSearchResultIndexEv(const QPdfView *self) {
  return self->currentSearchResultIndex();
}

//  QPdfPageNavigator *QPdfView::pageNavigator() const
extern "C" Q_DECL_EXPORT
QPdfPageNavigator *ritual_ZNK8QPdfView13pageNavigatorEv(
    const QPdfView *self) {
  return self->pageNavigator();
}

//  PageMode QPdfView::pageMode() const
extern "C" Q_DECL_EXPORT
QPdfView::PageMode ritual_ZNK8QPdfView8pageModeEv(const QPdfView *self) {
  return self->pageMode();
}

//  ZoomMode QPdfView::zoomMode() const
extern "C" Q_DECL_EXPORT
QPdfView::ZoomMode ritual_ZNK8QPdfView8zoomModeEv(const QPdfView *self) {
  return self->zoomMode();
}

//  qreal QPdfView::zoomFactor() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8QPdfView10zoomFactorEv(const QPdfView *self) {
  return self->zoomFactor();
}

//  int QPdfView::pageSpacing() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QPdfView11pageSpacingEv(const QPdfView *self) {
  return self->pageSpacing();
}

//  void QPdfView::setPageSpacing(int spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView14setPageSpacingEi(QPdfView *self, int spacing) {
  self->setPageSpacing(spacing);
}

//  QMargins QPdfView::documentMargins() const
extern "C" Q_DECL_EXPORT
QMargins *ritual_ZNK8QPdfView15documentMarginsEv(const QPdfView *self) {
  return new QMargins(self->documentMargins());
}

//  void QPdfView::setDocumentMargins(QMargins margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView18setDocumentMarginsE8QMargins(
    QPdfView *self,
    const QMargins *margins) {
  self->setDocumentMargins(*margins);
}

//  void QPdfView::setPageMode(QPdfView::PageMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView11setPageModeENS_8PageModeE(
    QPdfView *self,
    QPdfView::PageMode mode) {
  self->setPageMode(mode);
}

//  void QPdfView::setZoomMode(QPdfView::ZoomMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView11setZoomModeENS_8ZoomModeE(
    QPdfView *self,
    QPdfView::ZoomMode mode) {
  self->setZoomMode(mode);
}

//  void QPdfView::setZoomFactor(qreal factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView13setZoomFactorEd(QPdfView *self, qreal factor) {
  self->setZoomFactor(factor);
}

//  void QPdfView::setCurrentSearchResultIndex(int currentResult)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView27setCurrentSearchResultIndexEi(
    QPdfView *self,
    int currentResult) {
  self->setCurrentSearchResultIndex(currentResult);
}

//  void QPdfView::documentChanged(QPdfDocument *document)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView15documentChangedEP12QPdfDocument(
    QPdfView *self,
    QPdfDocument *document) {
  self->documentChanged(document);
}

//  void QPdfView::pageModeChanged(QPdfView::PageMode pageMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView15pageModeChangedENS_8PageModeE(
    QPdfView *self,
    QPdfView::PageMode pageMode) {
  self->pageModeChanged(pageMode);
}

//  void QPdfView::zoomModeChanged(QPdfView::ZoomMode zoomMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView15zoomModeChangedENS_8ZoomModeE(
    QPdfView *self,
    QPdfView::ZoomMode zoomMode) {
  self->zoomModeChanged(zoomMode);
}

//  void QPdfView::zoomFactorChanged(qreal zoomFactor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView17zoomFactorChangedEd(
    QPdfView *self,
    qreal zoomFactor) {
  self->zoomFactorChanged(zoomFactor);
}

//  void QPdfView::pageSpacingChanged(int pageSpacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView18pageSpacingChangedEi(
    QPdfView *self,
    int pageSpacing) {
  self->pageSpacingChanged(pageSpacing);
}

//  void QPdfView::documentMarginsChanged(QMargins documentMargins)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView22documentMarginsChangedE8QMargins(
    QPdfView *self,
    const QMargins *documentMargins) {
  self->documentMarginsChanged(*documentMargins);
}

//  void QPdfView::searchModelChanged(QPdfSearchModel *searchModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView18searchModelChangedEP15QPdfSearchModel(
    QPdfView *self,
    QPdfSearchModel *searchModel) {
  self->searchModelChanged(searchModel);
}

//  void QPdfView::currentSearchResultIndexChanged(int currentResult)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView31currentSearchResultIndexChangedEi(
    QPdfView *self,
    int currentResult) {
  self->currentSearchResultIndexChanged(currentResult);
}

//  void QPdfView::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView10paintEventEP11QPaintEvent(
    QPdfView *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  void QPdfView::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView11resizeEventEP12QResizeEvent(
    QPdfView *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QPdfView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView16scrollContentsByEii(
    QPdfView *self,
    int dx,
    int dy) {
  self->scrollContentsBy(dx, dy);
}

//  void QPdfView::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView15mousePressEventEP11QMouseEvent(
    QPdfView *self,
    QMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QPdfView::mouseMoveEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView14mouseMoveEventEP11QMouseEvent(
    QPdfView *self,
    QMouseEvent *event) {
  self->mouseMoveEvent(event);
}

//  void QPdfView::mouseReleaseEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView17mouseReleaseEventEP11QMouseEvent(
    QPdfView *self,
    QMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void QPdfView::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfView10wheelEventEP11QWheelEvent(
    QPdfView *self,
    QWheelEvent *event) {
  self->wheelEvent(event);
}

//  a Python function taken by a CuteQPdfView, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPdfView(QPdfView *self, const char *key, void *call) {
  return static_cast<CuteQPdfView *>(self)->take(key, call);
}

//  the method list moc wrote for QPdfView, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPdfView() {
  return &QPdfView::staticMetaObject;
}

//  void QPdfView::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView10paintEventEP11QPaintEvent(
    QPdfView *self,
    QPaintEvent *event) {
  //  Written by hand on 2026-12-21: CuteQPdfView's drawing, not Qt's.
  CuteQPdfView *cute = dynamic_cast<CuteQPdfView *>(self);
  cuteDrawPdfView(self, event, cute ? &cute->cuteScreen : nullptr);
}

//  void QPdfView::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView11resizeEventEP12QResizeEvent(
    QPdfView *self,
    QResizeEvent *event) {
  static_cast<OwnQPdfView *>(self)->OwnQPdfView::resizeEvent(event);
}

//  void QPdfView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView16scrollContentsByEii(
    QPdfView *self,
    int dx,
    int dy) {
  static_cast<OwnQPdfView *>(self)->OwnQPdfView::scrollContentsBy(dx, dy);
}

//  void QPdfView::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView15mousePressEventEP11QMouseEvent(
    QPdfView *self,
    QMouseEvent *event) {
  static_cast<OwnQPdfView *>(self)->OwnQPdfView::mousePressEvent(event);
}

//  void QPdfView::mouseMoveEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView14mouseMoveEventEP11QMouseEvent(
    QPdfView *self,
    QMouseEvent *event) {
  static_cast<OwnQPdfView *>(self)->OwnQPdfView::mouseMoveEvent(event);
}

//  void QPdfView::mouseReleaseEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView17mouseReleaseEventEP11QMouseEvent(
    QPdfView *self,
    QMouseEvent *event) {
  static_cast<OwnQPdfView *>(self)->OwnQPdfView::mouseReleaseEvent(event);
}

//  void QPdfView::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPdfView10wheelEventEP11QWheelEvent(
    QPdfView *self,
    QWheelEvent *event) {
  static_cast<OwnQPdfView *>(self)->OwnQPdfView::wheelEvent(event);
}
