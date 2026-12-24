//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qrhiwidget.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_rhi_widget_rhi, _color_texture and _resolve_texture added,
//  for QRhiWidget.rhi, colorTexture and resolveTexture, which give a QRhi
//  and a QRhiTexture, eldritch classes. Kept as it is when RitualGenerator
//  writes the file again. Edited by hand on 2026-12-14:
//  ritual_cute_rhi_widget_render_target, _initialize and _render added:
//  QRhiWidget.renderTarget gives a QRhiRenderTarget, and 'initialize' and
//  'render' take a QRhiCommandBuffer, eldritch classes. Edited by hand on
//  2026-12-15: ritual_cute_rhi_widget_msaa_color_buffer and
//  _depth_stencil_buffer added: QRhiWidget.msaaColorBuffer and
//  depthStencilBuffer give a QRhiRenderBuffer, an eldritch class. Edited by
//  hand on 2026-12-24 (the ledger's P280): 'watch', 'settle' and 'event' of
//  the Cute++ class, and its destructor; 'cuteSettle', 'grabFramebuffer' and
//  'ritual_cute_rhi_widget_rhi'.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qrhiwidget.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qscopeguard.h>
#include <QtGui/qevent.h>
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtGui/qimage.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QRhiWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRhiWidget : QRhiWidget {
  using QRhiWidget::initialize;
  using QRhiWidget::render;
  using QRhiWidget::releaseResources;
  using QRhiWidget::resizeEvent;
  using QRhiWidget::paintEvent;
  using QRhiWidget::event;
};

//  A QRhiWidget that Python can take functions over in. Every QRhiWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRhiWidgetCall0)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiWidgetCall1)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiWidgetCall2)(const void *, int *);
typedef void (*CuteQRhiWidgetCall3)(const void *, QResizeEvent *, int *);
typedef void (*CuteQRhiWidgetCall4)(const void *, QPaintEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRhiWidgetCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQRhiWidgetCall6)(const void *, int *);
typedef void (*CuteQRhiWidgetCall7)(const void *, bool, int *);
typedef const QSize * (*CuteQRhiWidgetCall8)(const void *, int *);
typedef const QSize * (*CuteQRhiWidgetCall9)(const void *, int *);
typedef int (*CuteQRhiWidgetCall10)(const void *, int, int *);
typedef bool (*CuteQRhiWidgetCall11)(const void *, int *);
typedef void * (*CuteQRhiWidgetCall12)(const void *, int *);
typedef void (*CuteQRhiWidgetCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQRhiWidgetCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQRhiWidgetCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQRhiWidgetCall16)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQRhiWidgetCall17)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQRhiWidgetCall18)(const void *, QKeyEvent *, int *);
typedef void (*CuteQRhiWidgetCall19)(const void *, QKeyEvent *, int *);
typedef void (*CuteQRhiWidgetCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQRhiWidgetCall21)(const void *, QFocusEvent *, int *);
typedef void (*CuteQRhiWidgetCall22)(const void *, QEnterEvent *, int *);
typedef void (*CuteQRhiWidgetCall23)(const void *, QEvent *, int *);
typedef void (*CuteQRhiWidgetCall24)(const void *, QMoveEvent *, int *);
typedef void (*CuteQRhiWidgetCall25)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQRhiWidgetCall26)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQRhiWidgetCall27)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQRhiWidgetCall28)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRhiWidgetCall29)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRhiWidgetCall30)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRhiWidgetCall31)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRhiWidgetCall32)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQRhiWidgetCall33)(const void *, QShowEvent *, int *);
typedef void (*CuteQRhiWidgetCall34)(const void *, QHideEvent *, int *);
typedef bool (*CuteQRhiWidgetCall35)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQRhiWidgetCall36)(const void *, QEvent *, int *);
typedef int (*CuteQRhiWidgetCall37)(const void *, int, int *);
typedef void (*CuteQRhiWidgetCall38)(const void *, QPainter *, int *);
typedef void * (*CuteQRhiWidgetCall39)(const void *, QPoint *, int *);
typedef void * (*CuteQRhiWidgetCall40)(const void *, int *);
typedef void (*CuteQRhiWidgetCall41)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQRhiWidgetCall42)(const void *, int, int *);
typedef bool (*CuteQRhiWidgetCall43)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRhiWidgetCall44)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRhiWidgetCall45)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRhiWidgetCall46)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRhiWidgetCall47)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRhiWidgetCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRhiWidgetCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRhiWidget : public QRhiWidget {
public:
  using QRhiWidget::QRhiWidget;
  void *taken[50] = {};

  //  Qt draws it by the QRhi of its window, and keeps the address of that
  //  where it moves to another one. The old window goes, and its QRhi with
  //  it; and the next one to ask the widget for it read there, be it the
  //  destructor of QRhiWidget: the program ended, in C++ too. So Qt tells
  //  here as that QRhi goes, and the widget is asked to paint, by which it
  //  looks for the one of the window it is in now, and has none where that
  //  was never shown.
  ~CuteQRhiWidget() override {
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
      QRhiWidget::resizeEvent(&some);
    }
    QPaintEvent paints(rect());
    QRhiWidget::paintEvent(&paints);
    if (isEmpty) {
      QResizeEvent none(size(), QSize(1, 1));
      QRhiWidget::resizeEvent(&none);
    }
    setAttribute(Qt::WA_UpdatesDisabled, isStill);
    category->setEnabled(QtWarningMsg, isWarning);
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10QRhiWidget10initializeEP17QRhiCommandBuffer")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QRhiWidget6renderEP17QRhiCommandBuffer")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QRhiWidget16releaseResourcesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[25] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[43] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QRhiWidget::initialize(QRhiCommandBuffer *cb)
  void initialize(QRhiCommandBuffer *cb) override {
    if (isEnding) return;
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall0 cuteCall = reinterpret_cast<CuteQRhiWidgetCall0>(taken[0]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::initialize(cb);
  }

  //  void QRhiWidget::render(QRhiCommandBuffer *cb)
  void render(QRhiCommandBuffer *cb) override {
    if (isEnding) return;
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall1 cuteCall = reinterpret_cast<CuteQRhiWidgetCall1>(taken[1]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::render(cb);
  }

  //  void QRhiWidget::releaseResources()
  void releaseResources() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall2 cuteCall = reinterpret_cast<CuteQRhiWidgetCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::releaseResources();
  }

  //  void QRhiWidget::resizeEvent(QResizeEvent *e)
  void resizeEvent(QResizeEvent *e) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall3 cuteCall = reinterpret_cast<CuteQRhiWidgetCall3>(taken[3]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::resizeEvent(e);
  }

  //  void QRhiWidget::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall4 cuteCall = reinterpret_cast<CuteQRhiWidgetCall4>(taken[4]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiWidget::paintEvent(e);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QRhiWidget::event(QEvent *e)
  bool event(QEvent *e) override {
    QRhi *old = e->type() == QEvent::WindowAboutToChangeInternal && !isLeft
                    ? rhi() : nullptr;
    const auto after = qScopeGuard([this, old] {
      if (old) watch(old);
    });
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall5 cuteCall = reinterpret_cast<CuteQRhiWidgetCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiWidget::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall6 cuteCall = reinterpret_cast<CuteQRhiWidgetCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall7 cuteCall = reinterpret_cast<CuteQRhiWidgetCall7>(taken[7]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall8 cuteCall = reinterpret_cast<CuteQRhiWidgetCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall9 cuteCall = reinterpret_cast<CuteQRhiWidgetCall9>(taken[9]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall10 cuteCall = reinterpret_cast<CuteQRhiWidgetCall10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall11 cuteCall = reinterpret_cast<CuteQRhiWidgetCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall12 cuteCall = reinterpret_cast<CuteQRhiWidgetCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall13 cuteCall = reinterpret_cast<CuteQRhiWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall14 cuteCall = reinterpret_cast<CuteQRhiWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall15 cuteCall = reinterpret_cast<CuteQRhiWidgetCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall16 cuteCall = reinterpret_cast<CuteQRhiWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall17 cuteCall = reinterpret_cast<CuteQRhiWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall18 cuteCall = reinterpret_cast<CuteQRhiWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall19 cuteCall = reinterpret_cast<CuteQRhiWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall20 cuteCall = reinterpret_cast<CuteQRhiWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall21 cuteCall = reinterpret_cast<CuteQRhiWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall22 cuteCall = reinterpret_cast<CuteQRhiWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall23 cuteCall = reinterpret_cast<CuteQRhiWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall24 cuteCall = reinterpret_cast<CuteQRhiWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall25 cuteCall = reinterpret_cast<CuteQRhiWidgetCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall26 cuteCall = reinterpret_cast<CuteQRhiWidgetCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall27 cuteCall = reinterpret_cast<CuteQRhiWidgetCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall28 cuteCall = reinterpret_cast<CuteQRhiWidgetCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall29 cuteCall = reinterpret_cast<CuteQRhiWidgetCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall30 cuteCall = reinterpret_cast<CuteQRhiWidgetCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall31 cuteCall = reinterpret_cast<CuteQRhiWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall32 cuteCall = reinterpret_cast<CuteQRhiWidgetCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall33 cuteCall = reinterpret_cast<CuteQRhiWidgetCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall34 cuteCall = reinterpret_cast<CuteQRhiWidgetCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall35 cuteCall = reinterpret_cast<CuteQRhiWidgetCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall36 cuteCall = reinterpret_cast<CuteQRhiWidgetCall36>(taken[36]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall37 cuteCall = reinterpret_cast<CuteQRhiWidgetCall37>(taken[37]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall38 cuteCall = reinterpret_cast<CuteQRhiWidgetCall38>(taken[38]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall39 cuteCall = reinterpret_cast<CuteQRhiWidgetCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall40 cuteCall = reinterpret_cast<CuteQRhiWidgetCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall41 cuteCall = reinterpret_cast<CuteQRhiWidgetCall41>(taken[41]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall42 cuteCall = reinterpret_cast<CuteQRhiWidgetCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall43 cuteCall = reinterpret_cast<CuteQRhiWidgetCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall44 cuteCall = reinterpret_cast<CuteQRhiWidgetCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall45 cuteCall = reinterpret_cast<CuteQRhiWidgetCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall46 cuteCall = reinterpret_cast<CuteQRhiWidgetCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall47 cuteCall = reinterpret_cast<CuteQRhiWidgetCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall48 cuteCall = reinterpret_cast<CuteQRhiWidgetCall48>(taken[48]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQRhiWidgetCall49 cuteCall = reinterpret_cast<CuteQRhiWidgetCall49>(taken[49]);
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
    return cuteClassMeta ? cuteClassMeta : QRhiWidget::metaObject();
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
    return QRhiWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  Before a program asks for what is of its QRhi; see 'CuteQRhiWidget'.
static void cuteSettle(const QRhiWidget *widget) {
  if (auto *cute = dynamic_cast<const CuteQRhiWidget *>(widget))
    const_cast<CuteQRhiWidget *>(cute)->settle();
}

//  const QMetaObject *QRhiWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QRhiWidget10metaObjectEv(
    const QRhiWidget *self) {
  return self->metaObject();
}

//  void *QRhiWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QRhiWidget11qt_metacastEPKc(
    QRhiWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRhiWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QRhiWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QRhiWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRhiWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QRhiWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRhiWidget::tr(s, c, n));
}

//  QRhiWidget::QRhiWidget(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QRhiWidget *ritual_ZN10QRhiWidgetC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int f) {
  return new CuteQRhiWidget(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  QRhiWidget::~QRhiWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidgetD1Ev(QRhiWidget *self) {
  delete self;
}

//  Api QRhiWidget::api() const
extern "C" Q_DECL_EXPORT
QRhiWidget::Api ritual_ZNK10QRhiWidget3apiEv(const QRhiWidget *self) {
  return self->api();
}

//  void QRhiWidget::setApi(Api api)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget6setApiENS_3ApiE(
    QRhiWidget *self,
    QRhiWidget::Api api) {
  self->setApi(api);
}

//  bool QRhiWidget::isDebugLayerEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiWidget19isDebugLayerEnabledEv(const QRhiWidget *self) {
  return self->isDebugLayerEnabled();
}

//  void QRhiWidget::setDebugLayerEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget20setDebugLayerEnabledEb(
    QRhiWidget *self,
    bool enable) {
  self->setDebugLayerEnabled(enable);
}

//  int QRhiWidget::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QRhiWidget11sampleCountEv(const QRhiWidget *self) {
  return self->sampleCount();
}

//  void QRhiWidget::setSampleCount(int samples)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget14setSampleCountEi(QRhiWidget *self, int samples) {
  self->setSampleCount(samples);
}

//  TextureFormat QRhiWidget::colorBufferFormat() const
extern "C" Q_DECL_EXPORT
QRhiWidget::TextureFormat ritual_ZNK10QRhiWidget17colorBufferFormatEv(
    const QRhiWidget *self) {
  return self->colorBufferFormat();
}

//  void QRhiWidget::setColorBufferFormat(TextureFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget20setColorBufferFormatENS_13TextureFormatE(
    QRhiWidget *self,
    QRhiWidget::TextureFormat format) {
  self->setColorBufferFormat(format);
}

//  QSize QRhiWidget::fixedColorBufferSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10QRhiWidget20fixedColorBufferSizeEv(
    const QRhiWidget *self) {
  return new QSize(self->fixedColorBufferSize());
}

//  void QRhiWidget::setFixedColorBufferSize(QSize pixelSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget23setFixedColorBufferSizeE5QSize(
    QRhiWidget *self,
    const QSize *pixelSize) {
  self->setFixedColorBufferSize(*pixelSize);
}

//  void QRhiWidget::setFixedColorBufferSize(int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget23setFixedColorBufferSizeEii(
    QRhiWidget *self,
    int w,
    int h) {
  self->setFixedColorBufferSize(w, h);
}

//  bool QRhiWidget::isMirrorVerticallyEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiWidget25isMirrorVerticallyEnabledEv(
    const QRhiWidget *self) {
  return self->isMirrorVerticallyEnabled();
}

//  void QRhiWidget::setMirrorVertically(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget19setMirrorVerticallyEb(
    QRhiWidget *self,
    bool enabled) {
  self->setMirrorVertically(enabled);
}

//  QImage QRhiWidget::grabFramebuffer() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK10QRhiWidget15grabFramebufferEv(const QRhiWidget *self) {
  cuteSettle(self);
  return new QImage(self->grabFramebuffer());
}

//  bool QRhiWidget::isAutoRenderTargetEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiWidget25isAutoRenderTargetEnabledEv(
    const QRhiWidget *self) {
  return self->isAutoRenderTargetEnabled();
}

//  void QRhiWidget::setAutoRenderTarget(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget19setAutoRenderTargetEb(
    QRhiWidget *self,
    bool enabled) {
  self->setAutoRenderTarget(enabled);
}

//  void QRhiWidget::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget16releaseResourcesEv(QRhiWidget *self) {
  self->releaseResources();
}

//  void QRhiWidget::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget11resizeEventEP12QResizeEvent(
    QRhiWidget *self,
    QResizeEvent *e) {
  self->resizeEvent(e);
}

//  void QRhiWidget::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget10paintEventEP11QPaintEvent(
    QRhiWidget *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  bool QRhiWidget::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QRhiWidget5eventEP6QEvent(QRhiWidget *self, QEvent *e) {
  return self->event(e);
}

//  void QRhiWidget::frameSubmitted()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget14frameSubmittedEv(QRhiWidget *self) {
  self->frameSubmitted();
}

//  void QRhiWidget::renderFailed()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget12renderFailedEv(QRhiWidget *self) {
  self->renderFailed();
}

//  void QRhiWidget::sampleCountChanged(int samples)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget18sampleCountChangedEi(
    QRhiWidget *self,
    int samples) {
  self->sampleCountChanged(samples);
}

//  void QRhiWidget::colorBufferFormatChanged(TextureFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget24colorBufferFormatChangedENS_13TextureFormatE(
    QRhiWidget *self,
    QRhiWidget::TextureFormat format) {
  self->colorBufferFormatChanged(format);
}

//  void QRhiWidget::fixedColorBufferSizeChanged(const QSize &pixelSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget27fixedColorBufferSizeChangedERK5QSize(
    QRhiWidget *self,
    const QSize *pixelSize) {
  self->fixedColorBufferSizeChanged(*pixelSize);
}

//  void QRhiWidget::mirrorVerticallyChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiWidget23mirrorVerticallyChangedEb(
    QRhiWidget *self,
    bool enabled) {
  self->mirrorVerticallyChanged(enabled);
}

//  a Python function taken by a CuteQRhiWidget, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiWidget(QRhiWidget *self, const char *key, void *call) {
  return static_cast<CuteQRhiWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QRhiWidget, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRhiWidget() {
  return &QRhiWidget::staticMetaObject;
}

//  void QRhiWidget::initialize(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiWidget10initializeEP17QRhiCommandBuffer(
    QRhiWidget *self,
    QRhiCommandBuffer *cb) {
  static_cast<OwnQRhiWidget *>(self)->OwnQRhiWidget::initialize(cb);
}

//  void QRhiWidget::render(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiWidget6renderEP17QRhiCommandBuffer(
    QRhiWidget *self,
    QRhiCommandBuffer *cb) {
  static_cast<OwnQRhiWidget *>(self)->OwnQRhiWidget::render(cb);
}

//  void QRhiWidget::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiWidget16releaseResourcesEv(QRhiWidget *self) {
  static_cast<OwnQRhiWidget *>(self)->OwnQRhiWidget::releaseResources();
}

//  void QRhiWidget::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiWidget11resizeEventEP12QResizeEvent(
    QRhiWidget *self,
    QResizeEvent *e) {
  static_cast<OwnQRhiWidget *>(self)->OwnQRhiWidget::resizeEvent(e);
}

//  void QRhiWidget::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiWidget10paintEventEP11QPaintEvent(
    QRhiWidget *self,
    QPaintEvent *e) {
  static_cast<OwnQRhiWidget *>(self)->OwnQRhiWidget::paintEvent(e);
}

//  bool QRhiWidget::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QRhiWidget5eventEP6QEvent(QRhiWidget *self, QEvent *e) {
  return static_cast<OwnQRhiWidget *>(self)->OwnQRhiWidget::event(e);
}

//  QRhi *QRhiWidget::rhi() const
//  Added by hand on 2026-12-14: QRhi is an eldritch class, which Qt hands
//  out here.
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_rhi_widget_rhi(const QRhiWidget *self) {
  cuteSettle(self);
  return self->rhi();
}

//  QRhiTexture *QRhiWidget::colorTexture() const
//  Added by hand on 2026-12-14: QRhiTexture is an eldritch class, which Qt
//  hands out here.
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_widget_color_texture(const QRhiWidget *self) {
  return self->colorTexture();
}

//  QRhiTexture *QRhiWidget::resolveTexture() const
//  Added by hand on 2026-12-14: QRhiTexture is an eldritch class, which Qt
//  hands out here.
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_widget_resolve_texture(
    const QRhiWidget *self) {
  return self->resolveTexture();
}

//  QRhiRenderTarget *QRhiWidget::renderTarget() const
//  Added by hand on 2026-12-14: QRhiRenderTarget is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_cute_rhi_widget_render_target(
    const QRhiWidget *self) {
  return self->renderTarget();
}

//  void QRhiWidget::initialize(QRhiCommandBuffer *cb), as the class of the
//      object has it
//  Added by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
//  which Qt takes here.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_widget_initialize(
    QRhiWidget *self,
    QRhiCommandBuffer *cb) {
  self->initialize(cb);
}

//  void QRhiWidget::render(QRhiCommandBuffer *cb), as the class of the
//      object has it
//  Added by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
//  which Qt takes here.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_widget_render(QRhiWidget *self, QRhiCommandBuffer *cb) {
  self->render(cb);
}

//  QRhiRenderBuffer *QRhiWidget::msaaColorBuffer() const
//  Added by hand on 2026-12-15: QRhiRenderBuffer is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_rhi_widget_msaa_color_buffer(
    const QRhiWidget *self) {
  return self->msaaColorBuffer();
}

//  QRhiRenderBuffer *QRhiWidget::depthStencilBuffer() const
//  Added by hand on 2026-12-15: QRhiRenderBuffer is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_rhi_widget_depth_stencil_buffer(
    const QRhiWidget *self) {
  return self->depthStencilBuffer();
}
