//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvaspainterwidget.h, Qt 6.12.0. Changes made here are
//  lost, save 'CuteQCanvasPainterWidget', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt. Edited by hand on
//  2026-12-06: ritual_cute_canvas_painter_widget_grab_canvas, for
//  QCanvasPainterWidget.grabCanvas, with the two lines bringing in QImage
//  and std::shared_ptr for it.
#include <QtGui/qtguiglobal.h>
#include <QtCanvasPainter/qtcanvaspainterglobal.h>
#if 1
#include <QtCanvasPainter/QtCanvasPainter>
#include <QtCanvasPainter/qcanvaspainterwidget.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtCanvasPainter/qcanvasoffscreencanvas.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qimage.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qscopeguard.h>
#include <QtGui/qevent.h>
#include <QtGui/rhi/qrhi.h>
#include <cstring>
#include <memory>

//  Only a class built on QCanvasPainterWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQCanvasPainterWidget : QCanvasPainterWidget {
  using QCanvasPainterWidget::initializeResources;
  using QCanvasPainterWidget::prePaint;
  using QCanvasPainterWidget::paint;
  using QCanvasPainterWidget::graphicsResourcesInvalidated;
  using QCanvasPainterWidget::initialize;
  using QCanvasPainterWidget::render;
  using QCanvasPainterWidget::releaseResources;
  using QCanvasPainterWidget::event;
};

//  A QCanvasPainterWidget that Python can take functions over in. Every QCanvasPainterWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQCanvasPainterWidgetCall0)(const void *, QCanvasPainter *, int *);
typedef void (*CuteQCanvasPainterWidgetCall1)(const void *, QCanvasPainter *, int *);
typedef void (*CuteQCanvasPainterWidgetCall2)(const void *, QCanvasPainter *, int *);
typedef void (*CuteQCanvasPainterWidgetCall3)(const void *, int *);
typedef void (*CuteQCanvasPainterWidgetCall4)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQCanvasPainterWidgetCall5)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQCanvasPainterWidgetCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCanvasPainterWidgetCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQCanvasPainterWidgetCall8)(const void *, QResizeEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall9)(const void *, QPaintEvent *, int *);
typedef int (*CuteQCanvasPainterWidgetCall10)(const void *, int *);
typedef void (*CuteQCanvasPainterWidgetCall11)(const void *, bool, int *);
typedef const QSize * (*CuteQCanvasPainterWidgetCall12)(const void *, int *);
typedef const QSize * (*CuteQCanvasPainterWidgetCall13)(const void *, int *);
typedef int (*CuteQCanvasPainterWidgetCall14)(const void *, int, int *);
typedef bool (*CuteQCanvasPainterWidgetCall15)(const void *, int *);
typedef void * (*CuteQCanvasPainterWidgetCall16)(const void *, int *);
typedef void (*CuteQCanvasPainterWidgetCall17)(const void *, QMouseEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall20)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQCanvasPainterWidgetCall21)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQCanvasPainterWidgetCall22)(const void *, QKeyEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall23)(const void *, QKeyEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall24)(const void *, QFocusEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall25)(const void *, QFocusEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall26)(const void *, QEnterEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall27)(const void *, QEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall28)(const void *, QMoveEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall29)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQCanvasPainterWidgetCall30)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQCanvasPainterWidgetCall31)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQCanvasPainterWidgetCall32)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCanvasPainterWidgetCall33)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCanvasPainterWidgetCall34)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCanvasPainterWidgetCall35)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCanvasPainterWidgetCall36)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQCanvasPainterWidgetCall37)(const void *, QShowEvent *, int *);
typedef void (*CuteQCanvasPainterWidgetCall38)(const void *, QHideEvent *, int *);
typedef bool (*CuteQCanvasPainterWidgetCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQCanvasPainterWidgetCall40)(const void *, QEvent *, int *);
typedef int (*CuteQCanvasPainterWidgetCall41)(const void *, int, int *);
typedef void (*CuteQCanvasPainterWidgetCall42)(const void *, QPainter *, int *);
typedef void * (*CuteQCanvasPainterWidgetCall43)(const void *, QPoint *, int *);
typedef void * (*CuteQCanvasPainterWidgetCall44)(const void *, int *);
typedef void (*CuteQCanvasPainterWidgetCall45)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQCanvasPainterWidgetCall46)(const void *, int, int *);
typedef bool (*CuteQCanvasPainterWidgetCall47)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCanvasPainterWidgetCall48)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCanvasPainterWidgetCall49)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCanvasPainterWidgetCall50)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCanvasPainterWidgetCall51)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCanvasPainterWidgetCall52)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCanvasPainterWidgetCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCanvasPainterWidget : public QCanvasPainterWidget {
public:
  using QCanvasPainterWidget::QCanvasPainterWidget;
  void *taken[54] = {};
  //  Whether Qt is having it let go of what it draws with; see
  //  'releaseResources'.
  bool isLettingGo = false;

  //  By hand on 2026-12-24 (the ledger's P280), as in q_rhi_widget.cpp of
  //  QtWidgets, which this class is built on. Qt draws it by the QRhi of its
  //  window, and keeps the address of that where it moves to another one.
  //  The old window goes, and its QRhi with it; and the next one to ask the
  //  widget for it read there, be it the destructor of QRhiWidget: the
  //  program ended, in C++ too. So Qt tells here as that QRhi goes, and the
  //  widget is asked to paint, by which it looks for the one of the window
  //  it is in now, and has none where that was never shown.
  ~CuteQCanvasPainterWidget() override {
    isEnding = true;
    if (left)
      left->removeCleanupCallback(&left);
    settle();
  }

  QRhi *left = nullptr;
  bool isLeft = false;
  bool isEnding = false;

  void watch(QRhi *old) {
    if (left)
      left->removeCleanupCallback(&left);
    left = old;
    left->addCleanupCallback(&left, [this](QRhi *) {
      left = nullptr;
      isLeft = true;
      //  Not at once: the window may be going around it just now.
      QMetaObject::invokeMethod(this, [this] { settle(); },
                                Qt::QueuedConnection);
    });
  }

  void settle() {
    if (!isLeft)
      return;
    isLeft = false;
    //  That it has none is no failure to be told of.
    const QSignalBlocker blocker(this);
    QLoggingCategory *category = QLoggingCategory::defaultCategory();
    const bool isWarning = category->isWarningEnabled();
    category->setEnabled(QtWarningMsg, false);
    const bool isStill = testAttribute(Qt::WA_UpdatesDisabled);
    setAttribute(Qt::WA_UpdatesDisabled, false);
    //  One of no size paints nothing, by a note 'resizeEvent' makes.
    const bool isEmpty = size().isEmpty();
    if (isEmpty) {
      QResizeEvent some(QSize(1, 1), size());
      QCanvasPainterWidget::resizeEvent(&some);
    }
    QPaintEvent paints(rect());
    QCanvasPainterWidget::paintEvent(&paints);
    if (isEmpty) {
      QResizeEvent none(size(), QSize(1, 1));
      QCanvasPainterWidget::resizeEvent(&none);
    }
    setAttribute(Qt::WA_UpdatesDisabled, isStill);
    category->setEnabled(QtWarningMsg, isWarning);
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QCanvasPainterWidget19initializeResourcesEP14QCanvasPainter")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QCanvasPainterWidget8prePaintEP14QCanvasPainter")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QCanvasPainterWidget5paintEP14QCanvasPainter")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QCanvasPainterWidget28graphicsResourcesInvalidatedEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QRhiWidget10initializeEP17QRhiCommandBuffer")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QRhiWidget6renderEP17QRhiCommandBuffer")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QRhiWidget16releaseResourcesEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[29] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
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
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[47] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[53] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QCanvasPainterWidget::initializeResources(QCanvasPainter
  //      *painter)
  void initializeResources(QCanvasPainter *painter) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall0 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall0>(taken[0]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::initializeResources(painter);
  }

  //  void QCanvasPainterWidget::prePaint(QCanvasPainter *painter)
  void prePaint(QCanvasPainter *painter) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall1 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall1>(taken[1]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::prePaint(painter);
  }

  //  void QCanvasPainterWidget::paint(QCanvasPainter *painter)
  void paint(QCanvasPainter *painter) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall2 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall2>(taken[2]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::paint(painter);
  }

  //  void QCanvasPainterWidget::graphicsResourcesInvalidated()
  void graphicsResourcesInvalidated() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall3 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::graphicsResourcesInvalidated();
  }

  //  void QCanvasPainterWidget::initialize(QRhiCommandBuffer *cb)
  void initialize(QRhiCommandBuffer *cb) override {
    if (isEnding) return;
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall4 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall4>(taken[4]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::initialize(cb);
  }

  //  void QCanvasPainterWidget::render(QRhiCommandBuffer *cb)
  void render(QRhiCommandBuffer *cb) override {
    if (isEnding) return;
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall5 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall5>(taken[5]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::render(cb);
  }

  //  void QCanvasPainterWidget::releaseResources()
  void releaseResources() override {
    //  By hand on 2026-12-24 (the ledger's P296): Qt calls it, and the
    //  function of the program may call Qt's own from here alone.
    const QScopedValueRollback<bool> letting(isLettingGo, true);
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall6 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QCanvasPainterWidget::releaseResources();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QCanvasPainterWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    QRhi *old = nullptr;
    if (event->type() == QEvent::WindowAboutToChangeInternal && !isLeft)
      old = rhi();
    const auto after = qScopeGuard([this, old] {
      if (old) watch(old);
    });
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall7 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCanvasPainterWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QRhiWidget::resizeEvent(QResizeEvent *e)
  void resizeEvent(QResizeEvent *e) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall8 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall8>(taken[8]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::resizeEvent(e);
  }

  //  void QRhiWidget::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall9 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::paintEvent(e);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall10 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall11 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall11>(taken[11]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall12 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall12>(taken[12]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall13 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall13>(taken[13]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall14 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall14>(taken[14]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall15 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall16 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall17 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall18 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall19 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall20 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall21 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall22 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall23 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall24 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall25 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall26 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall27 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall28 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall29 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall30 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall31 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall32 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall33 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall34 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall35 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall36 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall37 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall38 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall38>(taken[38]);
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
      CuteQCanvasPainterWidgetCall39 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall40 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall41 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall41>(taken[41]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall42 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall42>(taken[42]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall43 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall44 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall44>(taken[44]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall45 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall45>(taken[45]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall46 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall46>(taken[46]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall47 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall47>(taken[47]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall48 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall48>(taken[48]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall49 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall50 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall51 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall52 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall52>(taken[52]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQCanvasPainterWidgetCall53 cuteCall = reinterpret_cast<CuteQCanvasPainterWidgetCall53>(taken[53]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QCanvasPainterWidget::metaObject();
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
    return QCanvasPainterWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCanvasPainterWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QCanvasPainterWidget10metaObjectEv(
    const QCanvasPainterWidget *self) {
  return self->metaObject();
}

//  void *QCanvasPainterWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QCanvasPainterWidget11qt_metacastEPKc(
    QCanvasPainterWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCanvasPainterWidget::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QCanvasPainterWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QCanvasPainterWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCanvasPainterWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QCanvasPainterWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCanvasPainterWidget::tr(s, c, n));
}

//  QCanvasPainterWidget::QCanvasPainterWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QCanvasPainterWidget *ritual_ZN20QCanvasPainterWidgetC1EP7QWidget(
    QWidget *parent) {
  return new CuteQCanvasPainterWidget(parent);
}

//  QCanvasPainterWidget::~QCanvasPainterWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidgetD1Ev(QCanvasPainterWidget *self) {
  delete self;
}

//  QColor QCanvasPainterWidget::fillColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK20QCanvasPainterWidget9fillColorEv(
    const QCanvasPainterWidget *self) {
  return new QColor(self->fillColor());
}

//  void QCanvasPainterWidget::setFillColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget12setFillColorE6QColor(
    QCanvasPainterWidget *self,
    const QColor *color) {
  self->setFillColor(*color);
}

//  bool QCanvasPainterWidget::hasSharedPainter() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QCanvasPainterWidget16hasSharedPainterEv(
    const QCanvasPainterWidget *self) {
  return self->hasSharedPainter();
}

//  void QCanvasPainterWidget::setSharedPainter(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget16setSharedPainterEb(
    QCanvasPainterWidget *self,
    bool enable) {
  self->setSharedPainter(enable);
}

//  void QCanvasPainterWidget::initializeResources(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget19initializeResourcesEP14QCanvasPainter(
    QCanvasPainterWidget *self,
    QCanvasPainter *painter) {
  self->initializeResources(painter);
}

//  void QCanvasPainterWidget::prePaint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget8prePaintEP14QCanvasPainter(
    QCanvasPainterWidget *self,
    QCanvasPainter *painter) {
  self->prePaint(painter);
}

//  void QCanvasPainterWidget::paint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget5paintEP14QCanvasPainter(
    QCanvasPainterWidget *self,
    QCanvasPainter *painter) {
  self->paint(painter);
}

//  void QCanvasPainterWidget::graphicsResourcesInvalidated()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget28graphicsResourcesInvalidatedEv(
    QCanvasPainterWidget *self) {
  self->graphicsResourcesInvalidated();
}



//  void QCanvasPainterWidget::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget16releaseResourcesEv(
    QCanvasPainterWidget *self) {
  self->releaseResources();
}

//  bool QCanvasPainterWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QCanvasPainterWidget5eventEP6QEvent(
    QCanvasPainterWidget *self,
    QEvent *event) {
  return self->event(event);
}

//  void QCanvasPainterWidget::beginCanvasPainting(QCanvasOffscreenCanvas
//      &canvas)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget19beginCanvasPaintingER22QCanvasOffscreenCanvas(
    QCanvasPainterWidget *self,
    QCanvasOffscreenCanvas *canvas) {
  self->beginCanvasPainting(*canvas);
}

//  void QCanvasPainterWidget::endCanvasPainting()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCanvasPainterWidget17endCanvasPaintingEv(
    QCanvasPainterWidget *self) {
  self->endCanvasPainting();
}




//  a Python function taken by a CuteQCanvasPainterWidget, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasPainterWidget(
    QCanvasPainterWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasPainterWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QCanvasPainterWidget, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCanvasPainterWidget() {
  return &QCanvasPainterWidget::staticMetaObject;
}

//  void QCanvasPainterWidget::initializeResources(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget19initializeResourcesEP14QCanvasPainter(
    QCanvasPainterWidget *self,
    QCanvasPainter *painter) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::initializeResources(
      painter);
}

//  void QCanvasPainterWidget::prePaint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget8prePaintEP14QCanvasPainter(
    QCanvasPainterWidget *self,
    QCanvasPainter *painter) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::prePaint(
      painter);
}

//  void QCanvasPainterWidget::paint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget5paintEP14QCanvasPainter(
    QCanvasPainterWidget *self,
    QCanvasPainter *painter) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::paint(
      painter);
}

//  void QCanvasPainterWidget::graphicsResourcesInvalidated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget28graphicsResourcesInvalidatedEv(
    QCanvasPainterWidget *self) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::graphicsResourcesInvalidated();
}

//  void QCanvasPainterWidget::initialize(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget10initializeEP17QRhiCommandBuffer(
    QCanvasPainterWidget *self,
    QRhiCommandBuffer *cb) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::initialize(
      cb);
}

//  void QCanvasPainterWidget::render(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget6renderEP17QRhiCommandBuffer(
    QCanvasPainterWidget *self,
    QRhiCommandBuffer *cb) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::render(
      cb);
}

//  By hand on 2026-12-24 (the ledger's P296): whether Qt is calling
//  'releaseResources' of a widget just now.
extern "C" Q_DECL_EXPORT
bool ritual_cute_canvas_painter_widget_lets_go(
    const QCanvasPainterWidget *self) {
  const auto *own = dynamic_cast<const CuteQCanvasPainterWidget *>(self);
  return own && own->isLettingGo;
}

//  void QCanvasPainterWidget::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCanvasPainterWidget16releaseResourcesEv(
    QCanvasPainterWidget *self) {
  static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::releaseResources();
}

//  bool QCanvasPainterWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QCanvasPainterWidget5eventEP6QEvent(
    QCanvasPainterWidget *self,
    QEvent *event) {
  return static_cast<OwnQCanvasPainterWidget *>(self)->OwnQCanvasPainterWidget::event(
      event);
}

//  QCanvasPainterWidget::grabCanvas<Functor>(canvas, context, callback),
//  written by hand on 2026-12-06, for QCanvasPainterWidget.grabCanvas:
//  Qt's template with a functor of C++ around two functions of C that
//  Python hands over. Qt calls the functor with the picture once the
//  texture is read back, before this returns or later: 'call' gets 'key'
//  and the address of a copy made here with 'new', which is Python's own
//  from there. The copy has pixels of its own ('QImage::copy'): the image
//  Qt hands over may stand on the bytes of the readback, which go with the
//  call. Qt keeps the functor in a slot object until then, and Python its
//  function as long: 'drop' is called with 'key' when the last copy of the
//  functor goes, called or not (a null canvas, or the context removed
//  first). The shared pointer counts the copies, as C++ copies and moves a
//  functor on its way in.
//
//  Gives false, and calls nothing of Qt's, for a widget that has no
//  painter: Qt's 'grabCanvasImpl' reads the painter factory of the widget
//  without asking whether it is there, which ends the program before the
//  widget is rendered and after its graphics resources are taken. The
//  factory is a member of the widget's private class, whose header does
//  not compile from an installed Qt (it brings in "engine/..." beside
//  itself), so the buffer the widget renders into is asked for in its
//  place, as QRhiWidget itself asks before it calls 'initialize', which
//  makes the factory: the colour texture, or with several samples for
//  each pixel the multisample colour buffer. QRhiWidget makes it just
//  before that call and takes it away with 'releaseResources', which lets
//  go of the factory.
extern "C" Q_DECL_EXPORT
bool ritual_cute_canvas_painter_widget_grab_canvas(
    QCanvasPainterWidget *self,
    const QCanvasOffscreenCanvas *canvas,
    const QObject *context,
    void (*call)(void *, void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  if (!self->colorTexture() && !self->msaaColorBuffer())
    return false;
  self->grabCanvas(
      *canvas, context,
      [call, held](const QImage &image) {
        call(held.get(), new QImage(image.copy()));
      });
  return true;
}

#endif  // 1
