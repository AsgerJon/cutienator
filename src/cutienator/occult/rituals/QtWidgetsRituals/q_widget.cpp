//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qwidget.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQWidget', 'CutePlacedQWidget', 'ritual_cute_placed_size_QWidget',
//  'ritual_cute_place_QWidget', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <new>
#include <QtCore/qset.h>
#include <QtGui/qtguiglobal.h>
#include <QtCore/qglobal.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtGui/qregion.h>
#include <QtGui/qpalette.h>
#include <QtGui/qfont.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qfontinfo.h>
#include <QtGui/qcursor.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpixmap.h>
#include <QtGui/qicon.h>
#include <QtCore/qlocale.h>
#include <QtGui/qkeysequence.h>
#include <QtCore/qbytearray.h>
#include <QtWidgets/qsizepolicy.h>
#include <QtCore/qmargins.h>
#include <QtGui/qaction.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtWidgets/QWidget>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  Only a class built on QWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWidget : QWidget {
  using QWidget::event;
  using QWidget::mousePressEvent;
  using QWidget::mouseReleaseEvent;
  using QWidget::mouseDoubleClickEvent;
  using QWidget::mouseMoveEvent;
  using QWidget::wheelEvent;
  using QWidget::keyPressEvent;
  using QWidget::keyReleaseEvent;
  using QWidget::focusInEvent;
  using QWidget::focusOutEvent;
  using QWidget::enterEvent;
  using QWidget::leaveEvent;
  using QWidget::paintEvent;
  using QWidget::moveEvent;
  using QWidget::resizeEvent;
  using QWidget::closeEvent;
  using QWidget::contextMenuEvent;
  using QWidget::tabletEvent;
  using QWidget::actionEvent;
  using QWidget::dragEnterEvent;
  using QWidget::dragMoveEvent;
  using QWidget::dragLeaveEvent;
  using QWidget::dropEvent;
  using QWidget::showEvent;
  using QWidget::hideEvent;
  using QWidget::nativeEvent;
  using QWidget::changeEvent;
  using QWidget::metric;
  using QWidget::initPainter;
  using QWidget::redirected;
  using QWidget::sharedPainter;
  using QWidget::inputMethodEvent;
  using QWidget::focusNextPrevChild;
};

//  A QWidget that Python can take functions over in. Every QWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQWidgetCall0)(const void *, int *);
typedef void (*CuteQWidgetCall1)(const void *, bool, int *);
typedef const QSize * (*CuteQWidgetCall2)(const void *, int *);
typedef const QSize * (*CuteQWidgetCall3)(const void *, int *);
typedef int (*CuteQWidgetCall4)(const void *, int, int *);
typedef bool (*CuteQWidgetCall5)(const void *, int *);
typedef void * (*CuteQWidgetCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWidgetCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetCall8)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWidgetCall9)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWidgetCall10)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWidgetCall11)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQWidgetCall12)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQWidgetCall13)(const void *, QKeyEvent *, int *);
typedef void (*CuteQWidgetCall14)(const void *, QKeyEvent *, int *);
typedef void (*CuteQWidgetCall15)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWidgetCall16)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWidgetCall17)(const void *, QEnterEvent *, int *);
typedef void (*CuteQWidgetCall18)(const void *, QEvent *, int *);
typedef void (*CuteQWidgetCall19)(const void *, QPaintEvent *, int *);
typedef void (*CuteQWidgetCall20)(const void *, QMoveEvent *, int *);
typedef void (*CuteQWidgetCall21)(const void *, QResizeEvent *, int *);
typedef void (*CuteQWidgetCall22)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQWidgetCall23)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQWidgetCall24)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQWidgetCall25)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWidgetCall26)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWidgetCall27)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWidgetCall28)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWidgetCall29)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQWidgetCall30)(const void *, QShowEvent *, int *);
typedef void (*CuteQWidgetCall31)(const void *, QHideEvent *, int *);
typedef bool (*CuteQWidgetCall32)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQWidgetCall33)(const void *, QEvent *, int *);
typedef int (*CuteQWidgetCall34)(const void *, int, int *);
typedef void (*CuteQWidgetCall35)(const void *, QPainter *, int *);
typedef void * (*CuteQWidgetCall36)(const void *, QPoint *, int *);
typedef void * (*CuteQWidgetCall37)(const void *, int *);
typedef void (*CuteQWidgetCall38)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQWidgetCall39)(const void *, int, int *);
typedef bool (*CuteQWidgetCall40)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWidgetCall41)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetCall42)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWidget : public QWidget {
public:
  using QWidget::QWidget;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[22] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[40] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWidgetCall0 cuteCall = reinterpret_cast<CuteQWidgetCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWidgetCall1 cuteCall = reinterpret_cast<CuteQWidgetCall1>(taken[1]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWidgetCall2 cuteCall = reinterpret_cast<CuteQWidgetCall2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWidgetCall3 cuteCall = reinterpret_cast<CuteQWidgetCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWidgetCall4 cuteCall = reinterpret_cast<CuteQWidgetCall4>(taken[4]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWidgetCall5 cuteCall = reinterpret_cast<CuteQWidgetCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWidgetCall6 cuteCall = reinterpret_cast<CuteQWidgetCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWidgetCall7 cuteCall = reinterpret_cast<CuteQWidgetCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWidgetCall8 cuteCall = reinterpret_cast<CuteQWidgetCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWidgetCall9 cuteCall = reinterpret_cast<CuteQWidgetCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWidgetCall10 cuteCall = reinterpret_cast<CuteQWidgetCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWidgetCall11 cuteCall = reinterpret_cast<CuteQWidgetCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQWidgetCall12 cuteCall = reinterpret_cast<CuteQWidgetCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQWidgetCall13 cuteCall = reinterpret_cast<CuteQWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQWidgetCall14 cuteCall = reinterpret_cast<CuteQWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQWidgetCall15 cuteCall = reinterpret_cast<CuteQWidgetCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQWidgetCall16 cuteCall = reinterpret_cast<CuteQWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQWidgetCall17 cuteCall = reinterpret_cast<CuteQWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQWidgetCall18 cuteCall = reinterpret_cast<CuteQWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQWidgetCall19 cuteCall = reinterpret_cast<CuteQWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQWidgetCall20 cuteCall = reinterpret_cast<CuteQWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQWidgetCall21 cuteCall = reinterpret_cast<CuteQWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQWidgetCall22 cuteCall = reinterpret_cast<CuteQWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQWidgetCall23 cuteCall = reinterpret_cast<CuteQWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQWidgetCall24 cuteCall = reinterpret_cast<CuteQWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQWidgetCall25 cuteCall = reinterpret_cast<CuteQWidgetCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQWidgetCall26 cuteCall = reinterpret_cast<CuteQWidgetCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQWidgetCall27 cuteCall = reinterpret_cast<CuteQWidgetCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQWidgetCall28 cuteCall = reinterpret_cast<CuteQWidgetCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQWidgetCall29 cuteCall = reinterpret_cast<CuteQWidgetCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQWidgetCall30 cuteCall = reinterpret_cast<CuteQWidgetCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQWidgetCall31 cuteCall = reinterpret_cast<CuteQWidgetCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQWidgetCall32 cuteCall = reinterpret_cast<CuteQWidgetCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQWidgetCall33 cuteCall = reinterpret_cast<CuteQWidgetCall33>(taken[33]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQWidgetCall34 cuteCall = reinterpret_cast<CuteQWidgetCall34>(taken[34]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQWidgetCall35 cuteCall = reinterpret_cast<CuteQWidgetCall35>(taken[35]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQWidgetCall36 cuteCall = reinterpret_cast<CuteQWidgetCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQWidgetCall37 cuteCall = reinterpret_cast<CuteQWidgetCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQWidgetCall38 cuteCall = reinterpret_cast<CuteQWidgetCall38>(taken[38]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQWidgetCall39 cuteCall = reinterpret_cast<CuteQWidgetCall39>(taken[39]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQWidgetCall40 cuteCall = reinterpret_cast<CuteQWidgetCall40>(taken[40]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQWidgetCall41 cuteCall = reinterpret_cast<CuteQWidgetCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQWidgetCall42 cuteCall = reinterpret_cast<CuteQWidgetCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQWidgetCall43 cuteCall = reinterpret_cast<CuteQWidgetCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQWidgetCall44 cuteCall = reinterpret_cast<CuteQWidgetCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQWidgetCall45 cuteCall = reinterpret_cast<CuteQWidgetCall45>(taken[45]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQWidgetCall46 cuteCall = reinterpret_cast<CuteQWidgetCall46>(taken[46]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QWidget::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return QWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QWidget10metaObjectEv(const QWidget *self) {
  return self->metaObject();
}

//  void *QWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QWidget11qt_metacastEPKc(QWidget *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QWidget2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QWidget::tr(s, c, n));
}



//  QWidget::QWidget(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN7QWidgetC1EPS_6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int f) {
  return new CuteQWidget(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQWidget final : public CuteQWidget {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQWidget(CuteEnd end)
      : CuteQWidget(static_cast<QWidget *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQWidget() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QWidget(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQWidget));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QWidget *ritual_cute_place_QWidget(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQWidget(
      reinterpret_cast<CutePlacedQWidget::CuteEnd>(end));
}

//  QWidget::~QWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidgetD1Ev(QWidget *self) {
  delete self;
}

//  int QWidget::devType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget7devTypeEv(const QWidget *self) {
  return self->devType();
}

//  WId QWidget::winId() const
extern "C" Q_DECL_EXPORT
WId ritual_ZNK7QWidget5winIdEv(const QWidget *self) {
  return self->winId();
}

//  void QWidget::createWinId()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11createWinIdEv(QWidget *self) {
  self->createWinId();
}

//  WId QWidget::internalWinId() const
extern "C" Q_DECL_EXPORT
WId ritual_ZNK7QWidget13internalWinIdEv(const QWidget *self) {
  return self->internalWinId();
}

//  WId QWidget::effectiveWinId() const
extern "C" Q_DECL_EXPORT
WId ritual_ZNK7QWidget14effectiveWinIdEv(const QWidget *self) {
  return self->effectiveWinId();
}

//  QStyle *QWidget::style() const
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZNK7QWidget5styleEv(const QWidget *self) {
  return self->style();
}

//  void QWidget::setStyle(QStyle *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget8setStyleEP6QStyle(QWidget *self, QStyle *a0) {
  self->setStyle(a0);
}

#if QT_DEPRECATED_SINCE(6, 1)
//  bool QWidget::isTopLevel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget10isTopLevelEv(const QWidget *self) {
  return self->isTopLevel();
}
#endif  // QT_DEPRECATED_SINCE(6, 1)

//  bool QWidget::isWindow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget8isWindowEv(const QWidget *self) {
  return self->isWindow();
}

//  bool QWidget::isModal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget7isModalEv(const QWidget *self) {
  return self->isModal();
}

//  Qt::WindowModality QWidget::windowModality() const
extern "C" Q_DECL_EXPORT
Qt::WindowModality ritual_ZNK7QWidget14windowModalityEv(
    const QWidget *self) {
  return self->windowModality();
}

//  void QWidget::setWindowModality(Qt::WindowModality windowModality)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setWindowModalityEN2Qt14WindowModalityE(
    QWidget *self,
    Qt::WindowModality windowModality) {
  self->setWindowModality(windowModality);
}

//  bool QWidget::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget9isEnabledEv(const QWidget *self) {
  return self->isEnabled();
}

//  bool QWidget::isEnabledTo(const QWidget *a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget11isEnabledToEPKS_(
    const QWidget *self,
    const QWidget *a0) {
  return self->isEnabledTo(a0);
}

//  void QWidget::setEnabled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10setEnabledEb(QWidget *self, bool a0) {
  self->setEnabled(a0);
}

//  void QWidget::setDisabled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setDisabledEb(QWidget *self, bool a0) {
  self->setDisabled(a0);
}

//  void QWidget::setWindowModified(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setWindowModifiedEb(QWidget *self, bool a0) {
  self->setWindowModified(a0);
}

//  QRect QWidget::frameGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK7QWidget13frameGeometryEv(const QWidget *self) {
  return new QRect(self->frameGeometry());
}

//  const QRect &QWidget::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK7QWidget8geometryEv(const QWidget *self) {
  return new QRect(self->geometry());
}

//  QRect QWidget::normalGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK7QWidget14normalGeometryEv(const QWidget *self) {
  return new QRect(self->normalGeometry());
}

//  int QWidget::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget1xEv(const QWidget *self) {
  return self->x();
}

//  int QWidget::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget1yEv(const QWidget *self) {
  return self->y();
}

//  QPoint QWidget::pos() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget3posEv(const QWidget *self) {
  return new QPoint(self->pos());
}

//  QSize QWidget::frameSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget9frameSizeEv(const QWidget *self) {
  return new QSize(self->frameSize());
}

//  QSize QWidget::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget4sizeEv(const QWidget *self) {
  return new QSize(self->size());
}

//  int QWidget::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget5widthEv(const QWidget *self) {
  return self->width();
}

//  int QWidget::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget6heightEv(const QWidget *self) {
  return self->height();
}

//  QRect QWidget::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK7QWidget4rectEv(const QWidget *self) {
  return new QRect(self->rect());
}

//  QRect QWidget::childrenRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK7QWidget12childrenRectEv(const QWidget *self) {
  return new QRect(self->childrenRect());
}

//  QRegion QWidget::childrenRegion() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK7QWidget14childrenRegionEv(const QWidget *self) {
  return new QRegion(self->childrenRegion());
}

//  QSize QWidget::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget11minimumSizeEv(const QWidget *self) {
  return new QSize(self->minimumSize());
}

//  QSize QWidget::maximumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget11maximumSizeEv(const QWidget *self) {
  return new QSize(self->maximumSize());
}

//  int QWidget::minimumWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget12minimumWidthEv(const QWidget *self) {
  return self->minimumWidth();
}

//  int QWidget::minimumHeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget13minimumHeightEv(const QWidget *self) {
  return self->minimumHeight();
}

//  int QWidget::maximumWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget12maximumWidthEv(const QWidget *self) {
  return self->maximumWidth();
}

//  int QWidget::maximumHeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget13maximumHeightEv(const QWidget *self) {
  return self->maximumHeight();
}

//  void QWidget::setMinimumSize(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setMinimumSizeERK5QSize(
    QWidget *self,
    const QSize *a0) {
  self->setMinimumSize(*a0);
}

//  void QWidget::setMinimumSize(int minw, int minh)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setMinimumSizeEii(
    QWidget *self,
    int minw,
    int minh) {
  self->setMinimumSize(minw, minh);
}

//  void QWidget::setMaximumSize(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setMaximumSizeERK5QSize(
    QWidget *self,
    const QSize *a0) {
  self->setMaximumSize(*a0);
}

//  void QWidget::setMaximumSize(int maxw, int maxh)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setMaximumSizeEii(
    QWidget *self,
    int maxw,
    int maxh) {
  self->setMaximumSize(maxw, maxh);
}

//  void QWidget::setMinimumWidth(int minw)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget15setMinimumWidthEi(QWidget *self, int minw) {
  self->setMinimumWidth(minw);
}

//  void QWidget::setMinimumHeight(int minh)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16setMinimumHeightEi(QWidget *self, int minh) {
  self->setMinimumHeight(minh);
}

//  void QWidget::setMaximumWidth(int maxw)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget15setMaximumWidthEi(QWidget *self, int maxw) {
  self->setMaximumWidth(maxw);
}

//  void QWidget::setMaximumHeight(int maxh)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16setMaximumHeightEi(QWidget *self, int maxh) {
  self->setMaximumHeight(maxh);
}

//  QSize QWidget::sizeIncrement() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget13sizeIncrementEv(const QWidget *self) {
  return new QSize(self->sizeIncrement());
}

//  void QWidget::setSizeIncrement(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16setSizeIncrementERK5QSize(
    QWidget *self,
    const QSize *a0) {
  self->setSizeIncrement(*a0);
}

//  void QWidget::setSizeIncrement(int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16setSizeIncrementEii(QWidget *self, int w, int h) {
  self->setSizeIncrement(w, h);
}

//  QSize QWidget::baseSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget8baseSizeEv(const QWidget *self) {
  return new QSize(self->baseSize());
}

//  void QWidget::setBaseSize(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setBaseSizeERK5QSize(
    QWidget *self,
    const QSize *a0) {
  self->setBaseSize(*a0);
}

//  void QWidget::setBaseSize(int basew, int baseh)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setBaseSizeEii(QWidget *self, int basew, int baseh) {
  self->setBaseSize(basew, baseh);
}

//  void QWidget::setFixedSize(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12setFixedSizeERK5QSize(
    QWidget *self,
    const QSize *a0) {
  self->setFixedSize(*a0);
}

//  void QWidget::setFixedSize(int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12setFixedSizeEii(QWidget *self, int w, int h) {
  self->setFixedSize(w, h);
}

//  void QWidget::setFixedWidth(int w)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setFixedWidthEi(QWidget *self, int w) {
  self->setFixedWidth(w);
}

//  void QWidget::setFixedHeight(int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setFixedHeightEi(QWidget *self, int h) {
  self->setFixedHeight(h);
}

//  QPointF QWidget::mapToGlobal(const QPointF &a0) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QWidget11mapToGlobalERK7QPointF(
    const QWidget *self,
    const QPointF *a0) {
  return new QPointF(self->mapToGlobal(*a0));
}

//  QPoint QWidget::mapToGlobal(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget11mapToGlobalERK6QPoint(
    const QWidget *self,
    const QPoint *a0) {
  return new QPoint(self->mapToGlobal(*a0));
}

//  QPointF QWidget::mapFromGlobal(const QPointF &a0) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QWidget13mapFromGlobalERK7QPointF(
    const QWidget *self,
    const QPointF *a0) {
  return new QPointF(self->mapFromGlobal(*a0));
}

//  QPoint QWidget::mapFromGlobal(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget13mapFromGlobalERK6QPoint(
    const QWidget *self,
    const QPoint *a0) {
  return new QPoint(self->mapFromGlobal(*a0));
}

//  QPointF QWidget::mapToParent(const QPointF &a0) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QWidget11mapToParentERK7QPointF(
    const QWidget *self,
    const QPointF *a0) {
  return new QPointF(self->mapToParent(*a0));
}

//  QPoint QWidget::mapToParent(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget11mapToParentERK6QPoint(
    const QWidget *self,
    const QPoint *a0) {
  return new QPoint(self->mapToParent(*a0));
}

//  QPointF QWidget::mapFromParent(const QPointF &a0) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QWidget13mapFromParentERK7QPointF(
    const QWidget *self,
    const QPointF *a0) {
  return new QPointF(self->mapFromParent(*a0));
}

//  QPoint QWidget::mapFromParent(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget13mapFromParentERK6QPoint(
    const QWidget *self,
    const QPoint *a0) {
  return new QPoint(self->mapFromParent(*a0));
}

//  QPointF QWidget::mapTo(const QWidget *a0, const QPointF &a1) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QWidget5mapToEPKS_RK7QPointF(
    const QWidget *self,
    const QWidget *a0,
    const QPointF *a1) {
  return new QPointF(self->mapTo(a0, *a1));
}

//  QPoint QWidget::mapTo(const QWidget *a0, const QPoint &a1) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget5mapToEPKS_RK6QPoint(
    const QWidget *self,
    const QWidget *a0,
    const QPoint *a1) {
  return new QPoint(self->mapTo(a0, *a1));
}

//  QPointF QWidget::mapFrom(const QWidget *a0, const QPointF &a1) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QWidget7mapFromEPKS_RK7QPointF(
    const QWidget *self,
    const QWidget *a0,
    const QPointF *a1) {
  return new QPointF(self->mapFrom(a0, *a1));
}

//  QPoint QWidget::mapFrom(const QWidget *a0, const QPoint &a1) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QWidget7mapFromEPKS_RK6QPoint(
    const QWidget *self,
    const QWidget *a0,
    const QPoint *a1) {
  return new QPoint(self->mapFrom(a0, *a1));
}

//  QWidget *QWidget::window() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget6windowEv(const QWidget *self) {
  return self->window();
}

//  QWidget *QWidget::nativeParentWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget18nativeParentWidgetEv(const QWidget *self) {
  return self->nativeParentWidget();
}

//  QWidget *QWidget::topLevelWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget14topLevelWidgetEv(const QWidget *self) {
  return self->topLevelWidget();
}

//  const QPalette &QWidget::palette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZNK7QWidget7paletteEv(const QWidget *self) {
  return new QPalette(self->palette());
}

//  void QWidget::setPalette(const QPalette &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10setPaletteERK8QPalette(
    QWidget *self,
    const QPalette *a0) {
  self->setPalette(*a0);
}

//  void QWidget::setBackgroundRole(QPalette::ColorRole a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setBackgroundRoleEN8QPalette9ColorRoleE(
    QWidget *self,
    QPalette::ColorRole a0) {
  self->setBackgroundRole(a0);
}

//  QPalette::ColorRole QWidget::backgroundRole() const
extern "C" Q_DECL_EXPORT
QPalette::ColorRole ritual_ZNK7QWidget14backgroundRoleEv(
    const QWidget *self) {
  return self->backgroundRole();
}

//  void QWidget::setForegroundRole(QPalette::ColorRole a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setForegroundRoleEN8QPalette9ColorRoleE(
    QWidget *self,
    QPalette::ColorRole a0) {
  self->setForegroundRole(a0);
}

//  QPalette::ColorRole QWidget::foregroundRole() const
extern "C" Q_DECL_EXPORT
QPalette::ColorRole ritual_ZNK7QWidget14foregroundRoleEv(
    const QWidget *self) {
  return self->foregroundRole();
}

//  const QFont &QWidget::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK7QWidget4fontEv(const QWidget *self) {
  return new QFont(self->font());
}

//  void QWidget::setFont(const QFont &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7setFontERK5QFont(QWidget *self, const QFont *a0) {
  self->setFont(*a0);
}

//  QFontMetrics QWidget::fontMetrics() const
extern "C" Q_DECL_EXPORT
QFontMetrics *ritual_ZNK7QWidget11fontMetricsEv(const QWidget *self) {
  return new QFontMetrics(self->fontMetrics());
}

//  QFontInfo QWidget::fontInfo() const
extern "C" Q_DECL_EXPORT
QFontInfo *ritual_ZNK7QWidget8fontInfoEv(const QWidget *self) {
  return new QFontInfo(self->fontInfo());
}

#if !defined(QT_NO_CURSOR)
//  QCursor QWidget::cursor() const
extern "C" Q_DECL_EXPORT
QCursor *ritual_ZNK7QWidget6cursorEv(const QWidget *self) {
  return new QCursor(self->cursor());
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QWidget::setCursor(const QCursor &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setCursorERK7QCursor(
    QWidget *self,
    const QCursor *a0) {
  self->setCursor(*a0);
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QWidget::unsetCursor()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11unsetCursorEv(QWidget *self) {
  self->unsetCursor();
}
#endif  // !defined(QT_NO_CURSOR)

//  void QWidget::setMouseTracking(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16setMouseTrackingEb(QWidget *self, bool enable) {
  self->setMouseTracking(enable);
}

//  bool QWidget::hasMouseTracking() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget16hasMouseTrackingEv(const QWidget *self) {
  return self->hasMouseTracking();
}

//  bool QWidget::underMouse() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget10underMouseEv(const QWidget *self) {
  return self->underMouse();
}

//  void QWidget::setTabletTracking(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setTabletTrackingEb(QWidget *self, bool enable) {
  self->setTabletTracking(enable);
}

//  bool QWidget::hasTabletTracking() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget17hasTabletTrackingEv(const QWidget *self) {
  return self->hasTabletTracking();
}

//  void QWidget::setMask(const QBitmap &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7setMaskERK7QBitmap(QWidget *self, const QBitmap *a0) {
  self->setMask(*a0);
}

//  void QWidget::setMask(const QRegion &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7setMaskERK7QRegion(QWidget *self, const QRegion *a0) {
  self->setMask(*a0);
}

//  QRegion QWidget::mask() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK7QWidget4maskEv(const QWidget *self) {
  return new QRegion(self->mask());
}

//  void QWidget::clearMask()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9clearMaskEv(QWidget *self) {
  self->clearMask();
}

//  void QWidget::render(QPaintDevice *target, const QPoint &targetOffset,
//      const QRegion &sourceRegion, RenderFlags renderFlags)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6renderEP12QPaintDeviceRK6QPointRK7QRegion6QFlagsINS_10RenderFlagEE(
    QWidget *self,
    QPaintDevice *target,
    const QPoint *targetOffset,
    const QRegion *sourceRegion,
    int renderFlags) {
  self->render(
      target,
      *targetOffset,
      *sourceRegion,
      QFlags<QWidget::RenderFlag>::fromInt(renderFlags));
}

//  void QWidget::render(QPainter *painter, const QPoint &targetOffset, const
//      QRegion &sourceRegion, RenderFlags renderFlags)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6renderEP8QPainterRK6QPointRK7QRegion6QFlagsINS_10RenderFlagEE(
    QWidget *self,
    QPainter *painter,
    const QPoint *targetOffset,
    const QRegion *sourceRegion,
    int renderFlags) {
  self->render(
      painter,
      *targetOffset,
      *sourceRegion,
      QFlags<QWidget::RenderFlag>::fromInt(renderFlags));
}

//  QPixmap QWidget::grab(const QRect &rectangle)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN7QWidget4grabERK5QRect(
    QWidget *self,
    const QRect *rectangle) {
  return new QPixmap(self->grab(*rectangle));
}

#if QT_CONFIG(graphicseffect)
//  QGraphicsEffect *QWidget::graphicsEffect() const
extern "C" Q_DECL_EXPORT
QGraphicsEffect *ritual_ZNK7QWidget14graphicsEffectEv(const QWidget *self) {
  return self->graphicsEffect();
}
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
//  void QWidget::setGraphicsEffect(QGraphicsEffect *effect)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setGraphicsEffectEP15QGraphicsEffect(
    QWidget *self,
    QGraphicsEffect *effect) {
  self->setGraphicsEffect(effect);
}
#endif  // QT_CONFIG(graphicseffect)

#if !defined(QT_NO_GESTURES)
//  void QWidget::grabGesture(Qt::GestureType type, Qt::GestureFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11grabGestureEN2Qt11GestureTypeE6QFlagsINS0_11GestureFlagEE(
    QWidget *self,
    Qt::GestureType type,
    int flags) {
  self->grabGesture(type, QFlags<Qt::GestureFlag>::fromInt(flags));
}
#endif  // !defined(QT_NO_GESTURES)

#if !defined(QT_NO_GESTURES)
//  void QWidget::ungrabGesture(Qt::GestureType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13ungrabGestureEN2Qt11GestureTypeE(
    QWidget *self,
    Qt::GestureType type) {
  self->ungrabGesture(type);
}
#endif  // !defined(QT_NO_GESTURES)

//  void QWidget::setWindowTitle(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setWindowTitleERK7QString(
    QWidget *self,
    const QString *a0) {
  self->setWindowTitle(*a0);
}

#if !defined(QT_NO_STYLE_STYLESHEET)
//  void QWidget::setStyleSheet(const QString &styleSheet)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setStyleSheetERK7QString(
    QWidget *self,
    const QString *styleSheet) {
  self->setStyleSheet(*styleSheet);
}
#endif  // !defined(QT_NO_STYLE_STYLESHEET)

#if !defined(QT_NO_STYLE_STYLESHEET)
//  QString QWidget::styleSheet() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget10styleSheetEv(const QWidget *self) {
  return new QString(self->styleSheet());
}
#endif  // !defined(QT_NO_STYLE_STYLESHEET)

//  QString QWidget::windowTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget11windowTitleEv(const QWidget *self) {
  return new QString(self->windowTitle());
}

//  void QWidget::setWindowIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setWindowIconERK5QIcon(
    QWidget *self,
    const QIcon *icon) {
  self->setWindowIcon(*icon);
}

//  QIcon QWidget::windowIcon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK7QWidget10windowIconEv(const QWidget *self) {
  return new QIcon(self->windowIcon());
}

//  void QWidget::setWindowIconText(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setWindowIconTextERK7QString(
    QWidget *self,
    const QString *a0) {
  self->setWindowIconText(*a0);
}

//  QString QWidget::windowIconText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget14windowIconTextEv(const QWidget *self) {
  return new QString(self->windowIconText());
}

//  void QWidget::setWindowRole(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setWindowRoleERK7QString(
    QWidget *self,
    const QString *a0) {
  self->setWindowRole(*a0);
}

//  QString QWidget::windowRole() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget10windowRoleEv(const QWidget *self) {
  return new QString(self->windowRole());
}

//  void QWidget::setWindowFilePath(const QString &filePath)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setWindowFilePathERK7QString(
    QWidget *self,
    const QString *filePath) {
  self->setWindowFilePath(*filePath);
}

//  QString QWidget::windowFilePath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget14windowFilePathEv(const QWidget *self) {
  return new QString(self->windowFilePath());
}

//  void QWidget::setWindowOpacity(qreal level)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16setWindowOpacityEd(QWidget *self, qreal level) {
  self->setWindowOpacity(level);
}

//  qreal QWidget::windowOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QWidget13windowOpacityEv(const QWidget *self) {
  return self->windowOpacity();
}

//  bool QWidget::isWindowModified() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget16isWindowModifiedEv(const QWidget *self) {
  return self->isWindowModified();
}

#if QT_CONFIG(tooltip)
//  void QWidget::setToolTip(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10setToolTipERK7QString(
    QWidget *self,
    const QString *a0) {
  self->setToolTip(*a0);
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  QString QWidget::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget7toolTipEv(const QWidget *self) {
  return new QString(self->toolTip());
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  void QWidget::setToolTipDuration(int msec)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget18setToolTipDurationEi(QWidget *self, int msec) {
  self->setToolTipDuration(msec);
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  int QWidget::toolTipDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget15toolTipDurationEv(const QWidget *self) {
  return self->toolTipDuration();
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(statustip)
//  void QWidget::setStatusTip(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12setStatusTipERK7QString(
    QWidget *self,
    const QString *a0) {
  self->setStatusTip(*a0);
}
#endif  // QT_CONFIG(statustip)

#if QT_CONFIG(statustip)
//  QString QWidget::statusTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget9statusTipEv(const QWidget *self) {
  return new QString(self->statusTip());
}
#endif  // QT_CONFIG(statustip)

#if QT_CONFIG(whatsthis)
//  void QWidget::setWhatsThis(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12setWhatsThisERK7QString(
    QWidget *self,
    const QString *a0) {
  self->setWhatsThis(*a0);
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(whatsthis)
//  QString QWidget::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget9whatsThisEv(const QWidget *self) {
  return new QString(self->whatsThis());
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(accessibility)
//  QString QWidget::accessibleName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget14accessibleNameEv(const QWidget *self) {
  return new QString(self->accessibleName());
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  void QWidget::setAccessibleName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setAccessibleNameERK7QString(
    QWidget *self,
    const QString *name) {
  self->setAccessibleName(*name);
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  QString QWidget::accessibleDescription() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget21accessibleDescriptionEv(const QWidget *self) {
  return new QString(self->accessibleDescription());
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  void QWidget::setAccessibleDescription(const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget24setAccessibleDescriptionERK7QString(
    QWidget *self,
    const QString *description) {
  self->setAccessibleDescription(*description);
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  QString QWidget::accessibleIdentifier() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWidget20accessibleIdentifierEv(const QWidget *self) {
  return new QString(self->accessibleIdentifier());
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  void QWidget::setAccessibleIdentifier(const QString &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget23setAccessibleIdentifierERK7QString(
    QWidget *self,
    const QString *identifier) {
  self->setAccessibleIdentifier(*identifier);
}
#endif  // QT_CONFIG(accessibility)

//  void QWidget::setLayoutDirection(Qt::LayoutDirection direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget18setLayoutDirectionEN2Qt15LayoutDirectionE(
    QWidget *self,
    Qt::LayoutDirection direction) {
  self->setLayoutDirection(direction);
}

//  Qt::LayoutDirection QWidget::layoutDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK7QWidget15layoutDirectionEv(
    const QWidget *self) {
  return self->layoutDirection();
}

//  void QWidget::unsetLayoutDirection()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget20unsetLayoutDirectionEv(QWidget *self) {
  self->unsetLayoutDirection();
}

//  void QWidget::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setLocaleERK7QLocale(
    QWidget *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  QLocale QWidget::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK7QWidget6localeEv(const QWidget *self) {
  return new QLocale(self->locale());
}

//  void QWidget::unsetLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11unsetLocaleEv(QWidget *self) {
  self->unsetLocale();
}

//  bool QWidget::isRightToLeft() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget13isRightToLeftEv(const QWidget *self) {
  return self->isRightToLeft();
}

//  bool QWidget::isLeftToRight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget13isLeftToRightEv(const QWidget *self) {
  return self->isLeftToRight();
}

//  void QWidget::setFocus()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget8setFocusEv(QWidget *self) {
  self->setFocus();
}

//  bool QWidget::isActiveWindow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget14isActiveWindowEv(const QWidget *self) {
  return self->isActiveWindow();
}

//  void QWidget::activateWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14activateWindowEv(QWidget *self) {
  self->activateWindow();
}

//  void QWidget::clearFocus()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10clearFocusEv(QWidget *self) {
  self->clearFocus();
}

//  void QWidget::setFocus(Qt::FocusReason reason)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget8setFocusEN2Qt11FocusReasonE(
    QWidget *self,
    Qt::FocusReason reason) {
  self->setFocus(reason);
}

//  Qt::FocusPolicy QWidget::focusPolicy() const
extern "C" Q_DECL_EXPORT
Qt::FocusPolicy ritual_ZNK7QWidget11focusPolicyEv(const QWidget *self) {
  return self->focusPolicy();
}

//  void QWidget::setFocusPolicy(Qt::FocusPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setFocusPolicyEN2Qt11FocusPolicyE(
    QWidget *self,
    Qt::FocusPolicy policy) {
  self->setFocusPolicy(policy);
}

//  bool QWidget::hasFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget8hasFocusEv(const QWidget *self) {
  return self->hasFocus();
}

//  void QWidget::setTabOrder(QWidget *a0, QWidget *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setTabOrderEPS_S0_(QWidget *a0, QWidget *a1) {
  QWidget::setTabOrder(a0, a1);
}

//  void QWidget::setTabOrder(std::initializer_list<QWidget *> widgets)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setTabOrderESt16initializer_listIPS_E(
    const std::initializer_list<QWidget *> *widgets) {
  QWidget::setTabOrder(*widgets);
}

//  void QWidget::setFocusProxy(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setFocusProxyEPS_(QWidget *self, QWidget *a0) {
  self->setFocusProxy(a0);
}

//  QWidget *QWidget::focusProxy() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget10focusProxyEv(const QWidget *self) {
  return self->focusProxy();
}

//  Qt::ContextMenuPolicy QWidget::contextMenuPolicy() const
extern "C" Q_DECL_EXPORT
Qt::ContextMenuPolicy ritual_ZNK7QWidget17contextMenuPolicyEv(
    const QWidget *self) {
  return self->contextMenuPolicy();
}

//  void QWidget::setContextMenuPolicy(Qt::ContextMenuPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget20setContextMenuPolicyEN2Qt17ContextMenuPolicyE(
    QWidget *self,
    Qt::ContextMenuPolicy policy) {
  self->setContextMenuPolicy(policy);
}

//  void QWidget::grabMouse()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9grabMouseEv(QWidget *self) {
  self->grabMouse();
}

#if !defined(QT_NO_CURSOR)
//  void QWidget::grabMouse(const QCursor &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9grabMouseERK7QCursor(
    QWidget *self,
    const QCursor *a0) {
  self->grabMouse(*a0);
}
#endif  // !defined(QT_NO_CURSOR)

//  void QWidget::releaseMouse()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12releaseMouseEv(QWidget *self) {
  self->releaseMouse();
}

//  void QWidget::grabKeyboard()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12grabKeyboardEv(QWidget *self) {
  self->grabKeyboard();
}

//  void QWidget::releaseKeyboard()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget15releaseKeyboardEv(QWidget *self) {
  self->releaseKeyboard();
}

#if !defined(QT_NO_SHORTCUT)
//  int QWidget::grabShortcut(const QKeySequence &key, Qt::ShortcutContext
//      context)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QWidget12grabShortcutERK12QKeySequenceN2Qt15ShortcutContextE(
    QWidget *self,
    const QKeySequence *key,
    Qt::ShortcutContext context) {
  return self->grabShortcut(*key, context);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QWidget::releaseShortcut(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget15releaseShortcutEi(QWidget *self, int id) {
  self->releaseShortcut(id);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QWidget::setShortcutEnabled(int id, bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget18setShortcutEnabledEib(
    QWidget *self,
    int id,
    bool enable) {
  self->setShortcutEnabled(id, enable);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QWidget::setShortcutAutoRepeat(int id, bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget21setShortcutAutoRepeatEib(
    QWidget *self,
    int id,
    bool enable) {
  self->setShortcutAutoRepeat(id, enable);
}
#endif  // !defined(QT_NO_SHORTCUT)

//  QWidget *QWidget::mouseGrabber()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN7QWidget12mouseGrabberEv() {
  return QWidget::mouseGrabber();
}

//  QWidget *QWidget::keyboardGrabber()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN7QWidget15keyboardGrabberEv() {
  return QWidget::keyboardGrabber();
}

//  bool QWidget::updatesEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget14updatesEnabledEv(const QWidget *self) {
  return self->updatesEnabled();
}

//  void QWidget::setUpdatesEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17setUpdatesEnabledEb(QWidget *self, bool enable) {
  self->setUpdatesEnabled(enable);
}

#if QT_CONFIG(graphicsview)
//  QGraphicsProxyWidget *QWidget::graphicsProxyWidget() const
extern "C" Q_DECL_EXPORT
QGraphicsProxyWidget *ritual_ZNK7QWidget19graphicsProxyWidgetEv(
    const QWidget *self) {
  return self->graphicsProxyWidget();
}
#endif  // QT_CONFIG(graphicsview)

//  void QWidget::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6updateEv(QWidget *self) {
  self->update();
}

//  void QWidget::repaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7repaintEv(QWidget *self) {
  self->repaint();
}

//  void QWidget::update(int x, int y, int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6updateEiiii(
    QWidget *self,
    int x,
    int y,
    int w,
    int h) {
  self->update(x, y, w, h);
}

//  void QWidget::update(const QRect &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6updateERK5QRect(QWidget *self, const QRect *a0) {
  self->update(*a0);
}

//  void QWidget::update(const QRegion &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6updateERK7QRegion(QWidget *self, const QRegion *a0) {
  self->update(*a0);
}

//  void QWidget::repaint(int x, int y, int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7repaintEiiii(
    QWidget *self,
    int x,
    int y,
    int w,
    int h) {
  self->repaint(x, y, w, h);
}

//  void QWidget::repaint(const QRect &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7repaintERK5QRect(QWidget *self, const QRect *a0) {
  self->repaint(*a0);
}

//  void QWidget::repaint(const QRegion &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7repaintERK7QRegion(QWidget *self, const QRegion *a0) {
  self->repaint(*a0);
}

//  void QWidget::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10setVisibleEb(QWidget *self, bool visible) {
  self->setVisible(visible);
}

//  void QWidget::setHidden(bool hidden)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setHiddenEb(QWidget *self, bool hidden) {
  self->setHidden(hidden);
}

//  void QWidget::show()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget4showEv(QWidget *self) {
  self->show();
}

//  void QWidget::hide()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget4hideEv(QWidget *self) {
  self->hide();
}

//  void QWidget::showMinimized()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13showMinimizedEv(QWidget *self) {
  self->showMinimized();
}

//  void QWidget::showMaximized()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13showMaximizedEv(QWidget *self) {
  self->showMaximized();
}

//  void QWidget::showFullScreen()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14showFullScreenEv(QWidget *self) {
  self->showFullScreen();
}

//  void QWidget::showNormal()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10showNormalEv(QWidget *self) {
  self->showNormal();
}

//  bool QWidget::close()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget5closeEv(QWidget *self) {
  return self->close();
}

//  void QWidget::raise()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget5raiseEv(QWidget *self) {
  self->raise();
}

//  void QWidget::lower()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget5lowerEv(QWidget *self) {
  self->lower();
}

//  void QWidget::stackUnder(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10stackUnderEPS_(QWidget *self, QWidget *a0) {
  self->stackUnder(a0);
}

//  void QWidget::move(int x, int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget4moveEii(QWidget *self, int x, int y) {
  self->move(x, y);
}

//  void QWidget::move(const QPoint &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget4moveERK6QPoint(QWidget *self, const QPoint *a0) {
  self->move(*a0);
}

//  void QWidget::resize(int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6resizeEii(QWidget *self, int w, int h) {
  self->resize(w, h);
}

//  void QWidget::resize(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6resizeERK5QSize(QWidget *self, const QSize *a0) {
  self->resize(*a0);
}

//  void QWidget::setGeometry(int x, int y, int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setGeometryEiiii(
    QWidget *self,
    int x,
    int y,
    int w,
    int h) {
  self->setGeometry(x, y, w, h);
}

//  void QWidget::setGeometry(const QRect &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11setGeometryERK5QRect(
    QWidget *self,
    const QRect *a0) {
  self->setGeometry(*a0);
}

//  QByteArray QWidget::saveGeometry() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK7QWidget12saveGeometryEv(const QWidget *self) {
  return new QByteArray(self->saveGeometry());
}

//  bool QWidget::restoreGeometry(const QByteArray &geometry)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget15restoreGeometryERK10QByteArray(
    QWidget *self,
    const QByteArray *geometry) {
  return self->restoreGeometry(*geometry);
}

//  void QWidget::adjustSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10adjustSizeEv(QWidget *self) {
  self->adjustSize();
}

//  bool QWidget::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget9isVisibleEv(const QWidget *self) {
  return self->isVisible();
}

//  bool QWidget::isVisibleTo(const QWidget *a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget11isVisibleToEPKS_(
    const QWidget *self,
    const QWidget *a0) {
  return self->isVisibleTo(a0);
}

//  bool QWidget::isHidden() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget8isHiddenEv(const QWidget *self) {
  return self->isHidden();
}

//  bool QWidget::isMinimized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget11isMinimizedEv(const QWidget *self) {
  return self->isMinimized();
}

//  bool QWidget::isMaximized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget11isMaximizedEv(const QWidget *self) {
  return self->isMaximized();
}

//  bool QWidget::isFullScreen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget12isFullScreenEv(const QWidget *self) {
  return self->isFullScreen();
}

//  Qt::WindowStates QWidget::windowState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget11windowStateEv(const QWidget *self) {
  return static_cast<int>(self->windowState().toInt());
}

//  void QWidget::setWindowState(Qt::WindowStates state)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setWindowStateE6QFlagsIN2Qt11WindowStateEE(
    QWidget *self,
    int state) {
  self->setWindowState(QFlags<Qt::WindowState>::fromInt(state));
}

//  void QWidget::overrideWindowState(Qt::WindowStates state)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget19overrideWindowStateE6QFlagsIN2Qt11WindowStateEE(
    QWidget *self,
    int state) {
  self->overrideWindowState(QFlags<Qt::WindowState>::fromInt(state));
}

//  QSize QWidget::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget8sizeHintEv(const QWidget *self) {
  return new QSize(self->sizeHint());
}

//  QSize QWidget::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWidget15minimumSizeHintEv(const QWidget *self) {
  return new QSize(self->minimumSizeHint());
}

//  QSizePolicy QWidget::sizePolicy() const
extern "C" Q_DECL_EXPORT
QSizePolicy *ritual_ZNK7QWidget10sizePolicyEv(const QWidget *self) {
  return new QSizePolicy(self->sizePolicy());
}

//  void QWidget::setSizePolicy(QSizePolicy a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setSizePolicyE11QSizePolicy(
    QWidget *self,
    const QSizePolicy *a0) {
  self->setSizePolicy(*a0);
}

//  void QWidget::setSizePolicy(QSizePolicy::Policy horizontal,
//      QSizePolicy::Policy vertical)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setSizePolicyEN11QSizePolicy6PolicyES1_(
    QWidget *self,
    QSizePolicy::Policy horizontal,
    QSizePolicy::Policy vertical) {
  self->setSizePolicy(horizontal, vertical);
}

//  int QWidget::heightForWidth(int a0) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget14heightForWidthEi(const QWidget *self, int a0) {
  return self->heightForWidth(a0);
}

//  bool QWidget::hasHeightForWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget17hasHeightForWidthEv(const QWidget *self) {
  return self->hasHeightForWidth();
}

//  QRegion QWidget::visibleRegion() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK7QWidget13visibleRegionEv(const QWidget *self) {
  return new QRegion(self->visibleRegion());
}

//  void QWidget::setContentsMargins(int left, int top, int right, int
//      bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget18setContentsMarginsEiiii(
    QWidget *self,
    int left,
    int top,
    int right,
    int bottom) {
  self->setContentsMargins(left, top, right, bottom);
}

//  void QWidget::setContentsMargins(const QMargins &margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget18setContentsMarginsERK8QMargins(
    QWidget *self,
    const QMargins *margins) {
  self->setContentsMargins(*margins);
}

//  QMargins QWidget::contentsMargins() const
extern "C" Q_DECL_EXPORT
QMargins *ritual_ZNK7QWidget15contentsMarginsEv(const QWidget *self) {
  return new QMargins(self->contentsMargins());
}

//  QRect QWidget::contentsRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK7QWidget12contentsRectEv(const QWidget *self) {
  return new QRect(self->contentsRect());
}

//  QLayout *QWidget::layout() const
extern "C" Q_DECL_EXPORT
QLayout *ritual_ZNK7QWidget6layoutEv(const QWidget *self) {
  return self->layout();
}

//  void QWidget::setLayout(QLayout *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setLayoutEP7QLayout(QWidget *self, QLayout *a0) {
  self->setLayout(a0);
}

//  void QWidget::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14updateGeometryEv(QWidget *self) {
  self->updateGeometry();
}

//  void QWidget::setParent(QWidget *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setParentEPS_(QWidget *self, QWidget *parent) {
  self->setParent(parent);
}

//  void QWidget::setParent(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setParentEPS_6QFlagsIN2Qt10WindowTypeEE(
    QWidget *self,
    QWidget *parent,
    int f) {
  self->setParent(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  void QWidget::scroll(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6scrollEii(QWidget *self, int dx, int dy) {
  self->scroll(dx, dy);
}

//  void QWidget::scroll(int dx, int dy, const QRect &a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6scrollEiiRK5QRect(
    QWidget *self,
    int dx,
    int dy,
    const QRect *a2) {
  self->scroll(dx, dy, *a2);
}

//  QWidget *QWidget::focusWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget11focusWidgetEv(const QWidget *self) {
  return self->focusWidget();
}

//  QWidget *QWidget::nextInFocusChain() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget16nextInFocusChainEv(const QWidget *self) {
  return self->nextInFocusChain();
}

//  QWidget *QWidget::previousInFocusChain() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget20previousInFocusChainEv(const QWidget *self) {
  return self->previousInFocusChain();
}

//  bool QWidget::acceptDrops() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget11acceptDropsEv(const QWidget *self) {
  return self->acceptDrops();
}

//  void QWidget::setAcceptDrops(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setAcceptDropsEb(QWidget *self, bool on) {
  self->setAcceptDrops(on);
}

#if !defined(QT_NO_ACTION)
//  void QWidget::addAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9addActionEP7QAction(QWidget *self, QAction *action) {
  self->addAction(action);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QWidget::addActions(const QList<QAction *> &actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10addActionsERK5QListIP7QActionE(
    QWidget *self,
    const QList<QAction *> *actions) {
  self->addActions(*actions);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QWidget::insertActions(QAction *before, const QList<QAction *>
//      &actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13insertActionsEP7QActionRK5QListIS1_E(
    QWidget *self,
    QAction *before,
    const QList<QAction *> *actions) {
  self->insertActions(before, *actions);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QWidget::insertAction(QAction *before, QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12insertActionEP7QActionS1_(
    QWidget *self,
    QAction *before,
    QAction *action) {
  self->insertAction(before, action);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QWidget::removeAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12removeActionEP7QAction(
    QWidget *self,
    QAction *action) {
  self->removeAction(action);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QList<QAction *> QWidget::actions() const
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_ZNK7QWidget7actionsEv(const QWidget *self) {
  return new QList<QAction *>(self->actions());
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QAction *QWidget::addAction(const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK7QString(
    QWidget *self,
    const QString *text) {
  return self->addAction(*text);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QAction *QWidget::addAction(const QIcon &icon, const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK5QIconRK7QString(
    QWidget *self,
    const QIcon *icon,
    const QString *text) {
  return self->addAction(*icon, *text);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QAction *QWidget::addAction(const QString &text, const QObject *receiver,
//      const char *member, Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK7QStringPK7QObjectPKcN2Qt14ConnectionTypeE(
    QWidget *self,
    const QString *text,
    const QObject *receiver,
    const char *member,
    Qt::ConnectionType type) {
  return self->addAction(*text, receiver, member, type);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QAction *QWidget::addAction(const QIcon &icon, const QString &text, const
//      QObject *receiver, const char *member, Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK5QIconRK7QStringPK7QObjectPKcN2Qt14ConnectionTypeE(
    QWidget *self,
    const QIcon *icon,
    const QString *text,
    const QObject *receiver,
    const char *member,
    Qt::ConnectionType type) {
  return self->addAction(*icon, *text, receiver, member, type);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
#if QT_CONFIG(shortcut)
//  QAction *QWidget::addAction(const QString &text, const QKeySequence
//      &shortcut)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK7QStringRK12QKeySequence(
    QWidget *self,
    const QString *text,
    const QKeySequence *shortcut) {
  return self->addAction(*text, *shortcut);
}
#endif  // QT_CONFIG(shortcut)
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
#if QT_CONFIG(shortcut)
//  QAction *QWidget::addAction(const QIcon &icon, const QString &text, const
//      QKeySequence &shortcut)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK5QIconRK7QStringRK12QKeySequence(
    QWidget *self,
    const QIcon *icon,
    const QString *text,
    const QKeySequence *shortcut) {
  return self->addAction(*icon, *text, *shortcut);
}
#endif  // QT_CONFIG(shortcut)
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
#if QT_CONFIG(shortcut)
//  QAction *QWidget::addAction(const QString &text, const QKeySequence
//      &shortcut, const QObject *receiver, const char *member,
//      Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK7QStringRK12QKeySequencePK7QObjectPKcN2Qt14ConnectionTypeE(
    QWidget *self,
    const QString *text,
    const QKeySequence *shortcut,
    const QObject *receiver,
    const char *member,
    Qt::ConnectionType type) {
  return self->addAction(*text, *shortcut, receiver, member, type);
}
#endif  // QT_CONFIG(shortcut)
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
#if QT_CONFIG(shortcut)
//  QAction *QWidget::addAction(const QIcon &icon, const QString &text, const
//      QKeySequence &shortcut, const QObject *receiver, const char *member,
//      Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN7QWidget9addActionERK5QIconRK7QStringRK12QKeySequencePK7QObjectPKcN2Qt14ConnectionTypeE(
    QWidget *self,
    const QIcon *icon,
    const QString *text,
    const QKeySequence *shortcut,
    const QObject *receiver,
    const char *member,
    Qt::ConnectionType type) {
  return self->addAction(*icon, *text, *shortcut, receiver, member, type);
}
#endif  // QT_CONFIG(shortcut)
#endif  // !defined(QT_NO_ACTION)

//  QWidget *QWidget::parentWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget12parentWidgetEv(const QWidget *self) {
  return self->parentWidget();
}

//  void QWidget::setWindowFlags(Qt::WindowFlags type)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14setWindowFlagsE6QFlagsIN2Qt10WindowTypeEE(
    QWidget *self,
    int type) {
  self->setWindowFlags(QFlags<Qt::WindowType>::fromInt(type));
}

//  Qt::WindowFlags QWidget::windowFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget11windowFlagsEv(const QWidget *self) {
  return static_cast<int>(self->windowFlags().toInt());
}

//  void QWidget::setWindowFlag(Qt::WindowType a0, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13setWindowFlagEN2Qt10WindowTypeEb(
    QWidget *self,
    Qt::WindowType a0,
    bool on) {
  self->setWindowFlag(a0, on);
}

//  void QWidget::overrideWindowFlags(Qt::WindowFlags type)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget19overrideWindowFlagsE6QFlagsIN2Qt10WindowTypeEE(
    QWidget *self,
    int type) {
  //  By hand on 2026-12-23 (the ledger's P246): a widget with no parent is a
  //  window, as 'setWindowFlags' has it too. With flags that say otherwise
  //  Qt read through the parent it has not as it was shown.
  if (!self->parentWidget())
    type |= Qt::Window;
  self->overrideWindowFlags(QFlags<Qt::WindowType>::fromInt(type));
}

//  Qt::WindowType QWidget::windowType() const
extern "C" Q_DECL_EXPORT
Qt::WindowType ritual_ZNK7QWidget10windowTypeEv(const QWidget *self) {
  return self->windowType();
}

//  QWidget *QWidget::find(WId a0)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN7QWidget4findEy(WId a0) {
  return QWidget::find(a0);
}

//  QWidget *QWidget::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget7childAtEii(const QWidget *self, int x, int y) {
  return self->childAt(x, y);
}

//  QWidget *QWidget::childAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget7childAtERK6QPoint(
    const QWidget *self,
    const QPoint *p) {
  return self->childAt(*p);
}

//  QWidget *QWidget::childAt(const QPointF &p) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWidget7childAtERK7QPointF(
    const QWidget *self,
    const QPointF *p) {
  return self->childAt(*p);
}

//  void QWidget::setAttribute(Qt::WidgetAttribute a0, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12setAttributeEN2Qt15WidgetAttributeEb(
    QWidget *self,
    Qt::WidgetAttribute a0,
    bool on) {
  self->setAttribute(a0, on);
}

//  bool QWidget::testAttribute(Qt::WidgetAttribute a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget13testAttributeEN2Qt15WidgetAttributeE(
    const QWidget *self,
    Qt::WidgetAttribute a0) {
  return self->testAttribute(a0);
}

//  QPaintEngine *QWidget::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZNK7QWidget11paintEngineEv(const QWidget *self) {
  return self->paintEngine();
}

//  void QWidget::ensurePolished() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QWidget14ensurePolishedEv(const QWidget *self) {
  self->ensurePolished();
}

//  bool QWidget::isAncestorOf(const QWidget *child) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget12isAncestorOfEPKS_(
    const QWidget *self,
    const QWidget *child) {
  return self->isAncestorOf(child);
}

//  bool QWidget::autoFillBackground() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWidget18autoFillBackgroundEv(const QWidget *self) {
  return self->autoFillBackground();
}

//  void QWidget::setAutoFillBackground(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget21setAutoFillBackgroundEb(
    QWidget *self,
    bool enabled) {
  self->setAutoFillBackground(enabled);
}

//  QBackingStore *QWidget::backingStore() const
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_ZNK7QWidget12backingStoreEv(const QWidget *self) {
  return self->backingStore();
}

//  QWindow *QWidget::windowHandle() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK7QWidget12windowHandleEv(const QWidget *self) {
  return self->windowHandle();
}

//  QScreen *QWidget::screen() const
extern "C" Q_DECL_EXPORT
QScreen *ritual_ZNK7QWidget6screenEv(const QWidget *self) {
  return self->screen();
}

//  void QWidget::setScreen(QScreen *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9setScreenEP7QScreen(QWidget *self, QScreen *a0) {
  self->setScreen(a0);
}

//  QWidget *QWidget::createWindowContainer(QWindow *window, QWidget *parent,
//      Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN7QWidget21createWindowContainerEP7QWindowPS_6QFlagsIN2Qt10WindowTypeEE(
    QWindow *window,
    QWidget *parent,
    int flags) {
  return QWidget::createWindowContainer(
      window,
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  void QWidget::windowTitleChanged(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget18windowTitleChangedERK7QString(
    QWidget *self,
    const QString *title) {
  self->windowTitleChanged(*title);
}

//  void QWidget::windowIconChanged(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17windowIconChangedERK5QIcon(
    QWidget *self,
    const QIcon *icon) {
  self->windowIconChanged(*icon);
}

//  void QWidget::windowIconTextChanged(const QString &iconText)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget21windowIconTextChangedERK7QString(
    QWidget *self,
    const QString *iconText) {
  self->windowIconTextChanged(*iconText);
}

//  void QWidget::customContextMenuRequested(const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget26customContextMenuRequestedERK6QPoint(
    QWidget *self,
    const QPoint *pos) {
  self->customContextMenuRequested(*pos);
}

//  bool QWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget5eventEP6QEvent(QWidget *self, QEvent *event) {
  return self->event(event);
}

//  void QWidget::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget15mousePressEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QWidget::mouseReleaseEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget17mouseReleaseEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  void QWidget::mouseMoveEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14mouseMoveEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  self->mouseMoveEvent(event);
}

#if QT_CONFIG(wheelevent)
//  void QWidget::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10wheelEventEP11QWheelEvent(
    QWidget *self,
    QWheelEvent *event) {
  self->wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void QWidget::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13keyPressEventEP9QKeyEvent(
    QWidget *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

//  void QWidget::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget15keyReleaseEventEP9QKeyEvent(
    QWidget *self,
    QKeyEvent *event) {
  self->keyReleaseEvent(event);
}

//  void QWidget::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget12focusInEventEP11QFocusEvent(
    QWidget *self,
    QFocusEvent *event) {
  self->focusInEvent(event);
}

//  void QWidget::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13focusOutEventEP11QFocusEvent(
    QWidget *self,
    QFocusEvent *event) {
  self->focusOutEvent(event);
}

//  void QWidget::enterEvent(QEnterEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10enterEventEP11QEnterEvent(
    QWidget *self,
    QEnterEvent *event) {
  self->enterEvent(event);
}

//  void QWidget::leaveEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10leaveEventEP6QEvent(QWidget *self, QEvent *event) {
  self->leaveEvent(event);
}

//  void QWidget::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10paintEventEP11QPaintEvent(
    QWidget *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  void QWidget::moveEvent(QMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9moveEventEP10QMoveEvent(
    QWidget *self,
    QMoveEvent *event) {
  self->moveEvent(event);
}

//  void QWidget::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11resizeEventEP12QResizeEvent(
    QWidget *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QWidget::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget10closeEventEP11QCloseEvent(
    QWidget *self,
    QCloseEvent *event) {
  self->closeEvent(event);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void QWidget::contextMenuEvent(QContextMenuEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16contextMenuEventEP17QContextMenuEvent(
    QWidget *self,
    QContextMenuEvent *event) {
  self->contextMenuEvent(event);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
//  void QWidget::tabletEvent(QTabletEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11tabletEventEP12QTabletEvent(
    QWidget *self,
    QTabletEvent *event) {
  self->tabletEvent(event);
}
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
//  void QWidget::actionEvent(QActionEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11actionEventEP12QActionEvent(
    QWidget *self,
    QActionEvent *event) {
  self->actionEvent(event);
}
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
//  void QWidget::dragEnterEvent(QDragEnterEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14dragEnterEventEP15QDragEnterEvent(
    QWidget *self,
    QDragEnterEvent *event) {
  self->dragEnterEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QWidget::dragMoveEvent(QDragMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget13dragMoveEventEP14QDragMoveEvent(
    QWidget *self,
    QDragMoveEvent *event) {
  self->dragMoveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent(
    QWidget *self,
    QDragLeaveEvent *event) {
  self->dragLeaveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QWidget::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9dropEventEP10QDropEvent(
    QWidget *self,
    QDropEvent *event) {
  self->dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9showEventEP10QShowEvent(
    QWidget *self,
    QShowEvent *event) {
  self->showEvent(event);
}

//  void QWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget9hideEventEP10QHideEvent(
    QWidget *self,
    QHideEvent *event) {
  self->hideEvent(event);
}

//  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
//      qintptr *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget11nativeEventERK10QByteArrayPvPx(
    QWidget *self,
    const QByteArray *eventType,
    void *message,
    qintptr *result) {
  return self->nativeEvent(*eventType, message, result);
}

//  void QWidget::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget11changeEventEP6QEvent(QWidget *self, QEvent *a0) {
  self->changeEvent(a0);
}

//  int QWidget::metric(PaintDeviceMetric a0) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QWidget *self,
    QPaintDevice::PaintDeviceMetric a0) {
  return self->metric(a0);
}

//  void QWidget::initPainter(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QWidget11initPainterEP8QPainter(
    const QWidget *self,
    QPainter *painter) {
  self->initPainter(painter);
}

//  QPaintDevice *QWidget::redirected(QPoint *offset) const
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_ZNK7QWidget10redirectedEP6QPoint(
    const QWidget *self,
    QPoint *offset) {
  return self->redirected(offset);
}

//  QPainter *QWidget::sharedPainter() const
extern "C" Q_DECL_EXPORT
QPainter *ritual_ZNK7QWidget13sharedPainterEv(const QWidget *self) {
  return self->sharedPainter();
}

//  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16inputMethodEventEP17QInputMethodEvent(
    QWidget *self,
    QInputMethodEvent *a0) {
  self->inputMethodEvent(a0);
}

//  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QWidget *self,
    Qt::InputMethodQuery a0) {
  return new QVariant(self->inputMethodQuery(a0));
}

//  Qt::InputMethodHints QWidget::inputMethodHints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWidget16inputMethodHintsEv(const QWidget *self) {
  return static_cast<int>(self->inputMethodHints().toInt());
}

//  void QWidget::setInputMethodHints(Qt::InputMethodHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget19setInputMethodHintsE6QFlagsIN2Qt15InputMethodHintEE(
    QWidget *self,
    int hints) {
  self->setInputMethodHints(QFlags<Qt::InputMethodHint>::fromInt(hints));
}

//  void QWidget::updateMicroFocus(Qt::InputMethodQuery query)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget16updateMicroFocusEN2Qt16InputMethodQueryE(
    QWidget *self,
    Qt::InputMethodQuery query) {
  self->updateMicroFocus(query);
}

//  void QWidget::create(WId a0, bool initializeWindow, bool
//      destroyOldWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget6createEybb(
    QWidget *self,
    WId a0,
    bool initializeWindow,
    bool destroyOldWindow) {
  self->create(a0, initializeWindow, destroyOldWindow);
}

//  void QWidget::destroy(bool destroyWindow, bool destroySubWindows)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWidget7destroyEbb(
    QWidget *self,
    bool destroyWindow,
    bool destroySubWindows) {
  self->destroy(destroyWindow, destroySubWindows);
}

//  bool QWidget::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget18focusNextPrevChildEb(QWidget *self, bool next) {
  return self->focusNextPrevChild(next);
}

//  bool QWidget::focusNextChild()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget14focusNextChildEv(QWidget *self) {
  return self->focusNextChild();
}

//  bool QWidget::focusPreviousChild()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWidget18focusPreviousChildEv(QWidget *self) {
  return self->focusPreviousChild();
}





//  QWidget as the QPaintDevice it is built on
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_cast_QWidget_QPaintDevice(QWidget *self) {
  return static_cast<QPaintDevice *>(self);
}

//  a Python function taken by a CuteQWidget, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWidget(QWidget *self, const char *key, void *call) {
  return static_cast<CuteQWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QWidget, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWidget() {
  return &QWidget::staticMetaObject;
}

//  int QWidget::devType() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK7QWidget7devTypeEv(const QWidget *self) {
  return self->QWidget::devType();
}

//  void QWidget::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget10setVisibleEb(QWidget *self, bool visible) {
  self->QWidget::setVisible(visible);
}

//  QSize QWidget::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK7QWidget8sizeHintEv(const QWidget *self) {
  return new QSize(self->QWidget::sizeHint());
}

//  QSize QWidget::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK7QWidget15minimumSizeHintEv(const QWidget *self) {
  return new QSize(self->QWidget::minimumSizeHint());
}

//  int QWidget::heightForWidth(int a0) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK7QWidget14heightForWidthEi(const QWidget *self, int a0) {
  return self->QWidget::heightForWidth(a0);
}

//  bool QWidget::hasHeightForWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK7QWidget17hasHeightForWidthEv(const QWidget *self) {
  return self->QWidget::hasHeightForWidth();
}

//  QPaintEngine *QWidget::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_own_ZNK7QWidget11paintEngineEv(const QWidget *self) {
  return self->QWidget::paintEngine();
}

//  bool QWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QWidget5eventEP6QEvent(QWidget *self, QEvent *event) {
  return static_cast<OwnQWidget *>(self)->OwnQWidget::event(event);
}

//  void QWidget::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget15mousePressEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::mousePressEvent(event);
}

//  void QWidget::mouseReleaseEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget17mouseReleaseEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::mouseReleaseEvent(event);
}

//  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::mouseDoubleClickEvent(event);
}

//  void QWidget::mouseMoveEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget14mouseMoveEventEP11QMouseEvent(
    QWidget *self,
    QMouseEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::mouseMoveEvent(event);
}

#if QT_CONFIG(wheelevent)
//  void QWidget::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget10wheelEventEP11QWheelEvent(
    QWidget *self,
    QWheelEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void QWidget::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget13keyPressEventEP9QKeyEvent(
    QWidget *self,
    QKeyEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::keyPressEvent(event);
}

//  void QWidget::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget15keyReleaseEventEP9QKeyEvent(
    QWidget *self,
    QKeyEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::keyReleaseEvent(event);
}

//  void QWidget::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget12focusInEventEP11QFocusEvent(
    QWidget *self,
    QFocusEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::focusInEvent(event);
}

//  void QWidget::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget13focusOutEventEP11QFocusEvent(
    QWidget *self,
    QFocusEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::focusOutEvent(event);
}

//  void QWidget::enterEvent(QEnterEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget10enterEventEP11QEnterEvent(
    QWidget *self,
    QEnterEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::enterEvent(event);
}

//  void QWidget::leaveEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget10leaveEventEP6QEvent(
    QWidget *self,
    QEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::leaveEvent(event);
}

//  void QWidget::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget10paintEventEP11QPaintEvent(
    QWidget *self,
    QPaintEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::paintEvent(event);
}

//  void QWidget::moveEvent(QMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget9moveEventEP10QMoveEvent(
    QWidget *self,
    QMoveEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::moveEvent(event);
}

//  void QWidget::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget11resizeEventEP12QResizeEvent(
    QWidget *self,
    QResizeEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::resizeEvent(event);
}

//  void QWidget::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget10closeEventEP11QCloseEvent(
    QWidget *self,
    QCloseEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::closeEvent(event);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void QWidget::contextMenuEvent(QContextMenuEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget16contextMenuEventEP17QContextMenuEvent(
    QWidget *self,
    QContextMenuEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::contextMenuEvent(event);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
//  void QWidget::tabletEvent(QTabletEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget11tabletEventEP12QTabletEvent(
    QWidget *self,
    QTabletEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::tabletEvent(event);
}
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
//  void QWidget::actionEvent(QActionEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget11actionEventEP12QActionEvent(
    QWidget *self,
    QActionEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::actionEvent(event);
}
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
//  void QWidget::dragEnterEvent(QDragEnterEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget14dragEnterEventEP15QDragEnterEvent(
    QWidget *self,
    QDragEnterEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::dragEnterEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QWidget::dragMoveEvent(QDragMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget13dragMoveEventEP14QDragMoveEvent(
    QWidget *self,
    QDragMoveEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::dragMoveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent(
    QWidget *self,
    QDragLeaveEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::dragLeaveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QWidget::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget9dropEventEP10QDropEvent(
    QWidget *self,
    QDropEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget9showEventEP10QShowEvent(
    QWidget *self,
    QShowEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::showEvent(event);
}

//  void QWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget9hideEventEP10QHideEvent(
    QWidget *self,
    QHideEvent *event) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::hideEvent(event);
}

//  void QWidget::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget11changeEventEP6QEvent(QWidget *self, QEvent *a0) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::changeEvent(a0);
}

//  int QWidget::metric(PaintDeviceMetric a0) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK7QWidget6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QWidget *self,
    QPaintDevice::PaintDeviceMetric a0) {
  return static_cast<const OwnQWidget *>(self)->OwnQWidget::metric(a0);
}

//  void QWidget::initPainter(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK7QWidget11initPainterEP8QPainter(
    const QWidget *self,
    QPainter *painter) {
  static_cast<const OwnQWidget *>(self)->OwnQWidget::initPainter(painter);
}

//  QPaintDevice *QWidget::redirected(QPoint *offset) const
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_own_ZNK7QWidget10redirectedEP6QPoint(
    const QWidget *self,
    QPoint *offset) {
  return static_cast<const OwnQWidget *>(self)->OwnQWidget::redirected(
      offset);
}

//  QPainter *QWidget::sharedPainter() const
extern "C" Q_DECL_EXPORT
QPainter *ritual_own_ZNK7QWidget13sharedPainterEv(const QWidget *self) {
  return static_cast<const OwnQWidget *>(self)->OwnQWidget::sharedPainter();
}

//  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWidget16inputMethodEventEP17QInputMethodEvent(
    QWidget *self,
    QInputMethodEvent *a0) {
  static_cast<OwnQWidget *>(self)->OwnQWidget::inputMethodEvent(a0);
}

//  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QWidget *self,
    Qt::InputMethodQuery a0) {
  return new QVariant(self->QWidget::inputMethodQuery(a0));
}

//  bool QWidget::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QWidget18focusNextPrevChildEb(QWidget *self, bool next) {
  return static_cast<OwnQWidget *>(self)->OwnQWidget::focusNextPrevChild(
      next);
}

//  QList<QWidget *>::QList()
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_list_make_QWidget_ptr() {
  return new QList<QWidget *>();
}

//  void QList<QWidget *>::append(const QWidget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWidget_ptr(QList<QWidget *> *self, QWidget *element) {
  self->append(element);
}

//  qsizetype QList<QWidget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWidget_ptr(const QList<QWidget *> *self) {
  return self->size();
}

//  const QWidget * &QList<QWidget *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_list_at_QWidget_ptr(
    const QList<QWidget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWidget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWidget_ptr(QList<QWidget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  Added by hand on 2026-11-30: the rituals of QMap<int, QWidget *>, which
//  the cute class calls; written as the generator writes those of other
//  maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QWidget *>: QMap<int, QWidget *>()
extern "C" Q_DECL_EXPORT
QMap<int, QWidget *> *ritual_map_make_QMap_int_QWidget_ptr() {
  return new QMap<int, QWidget *>();
}

//  QMap<int, QWidget *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QWidget_ptr(
    QMap<int, QWidget *> *self,
    int key,
    QWidget *value) {
  self->insert(key, value);
}

//  QMap<int, QWidget *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QWidget_ptr(
    const QMap<int, QWidget *> *self) {
  return self->size();
}

//  QMap<int, QWidget *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QWidget_ptr(
    const QMap<int, QWidget *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QWidget *>: the value at a place
extern "C" Q_DECL_EXPORT
QWidget *ritual_map_value_QMap_int_QWidget_ptr(
    const QMap<int, QWidget *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<int, QWidget *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QWidget_ptr(
    const QMap<int, QWidget *> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QWidget *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_map_get_QMap_int_QWidget_ptr(
    const QMap<int, QWidget *> *self,
    int key) {
  return self->value(key);
}

//  QMap<int, QWidget *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QWidget_ptr(QMap<int, QWidget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QWidget *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QWidget *> *ritual_qset_make_QWidget_ptr() {
  return new QSet<QWidget *>();
}

//  void QSet<QWidget *>::insert(const QWidget * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QWidget_ptr(QSet<QWidget *> *self, QWidget *element) {
  self->insert(element);
}

//  qsizetype QSet<QWidget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QWidget_ptr(const QSet<QWidget *> *self) {
  return self->size();
}

//  const QWidget * &QSet<QWidget *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_qset_at_QWidget_ptr(
    const QSet<QWidget *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QWidget *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QWidget_ptr(QSet<QWidget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qhash.h>

//  QHash<QWidget *, QRect>: QHash<QWidget *, QRect>()
extern "C" Q_DECL_EXPORT
QHash<QWidget *, QRect> *ritual_map_make_QHash_QWidget_ptr_QRect() {
  return new QHash<QWidget *, QRect>();
}

//  QHash<QWidget *, QRect>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QWidget_ptr_QRect(
    QHash<QWidget *, QRect> *self,
    QWidget *key,
    const QRect *value) {
  self->insert(key, *value);
}

//  QHash<QWidget *, QRect>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QWidget_ptr_QRect(
    const QHash<QWidget *, QRect> *self) {
  return self->size();
}

//  QHash<QWidget *, QRect>: the key at a place
extern "C" Q_DECL_EXPORT
QWidget *ritual_map_key_QHash_QWidget_ptr_QRect(
    const QHash<QWidget *, QRect> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QWidget *, QRect>: the value at a place
extern "C" Q_DECL_EXPORT
QRect *ritual_map_value_QHash_QWidget_ptr_QRect(
    const QHash<QWidget *, QRect> *self,
    long long index) {
  return new QRect(*std::next(self->constBegin(), index));
}

//  QHash<QWidget *, QRect>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QWidget_ptr_QRect(
    const QHash<QWidget *, QRect> *self,
    QWidget *key) {
  return self->contains(key);
}

//  QHash<QWidget *, QRect>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QRect *ritual_map_get_QHash_QWidget_ptr_QRect(
    const QHash<QWidget *, QRect> *self,
    QWidget *key) {
  return new QRect(self->value(key));
}

//  QHash<QWidget *, QRect>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QWidget_ptr_QRect(QHash<QWidget *, QRect> *self) {
  delete self;
}

//  QHash<QAction *, QWidget *>: QHash<QAction *, QWidget *>()
extern "C" Q_DECL_EXPORT
QHash<QAction *, QWidget *> *ritual_map_make_QHash_QAction_ptr_QWidget_ptr() {
  return new QHash<QAction *, QWidget *>();
}

//  QHash<QAction *, QWidget *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QAction_ptr_QWidget_ptr(
    QHash<QAction *, QWidget *> *self,
    QAction *key,
    QWidget *value) {
  self->insert(key, value);
}

//  QHash<QAction *, QWidget *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QAction_ptr_QWidget_ptr(
    const QHash<QAction *, QWidget *> *self) {
  return self->size();
}

//  QHash<QAction *, QWidget *>: the key at a place
extern "C" Q_DECL_EXPORT
QAction *ritual_map_key_QHash_QAction_ptr_QWidget_ptr(
    const QHash<QAction *, QWidget *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QAction *, QWidget *>: the value at a place
extern "C" Q_DECL_EXPORT
QWidget *ritual_map_value_QHash_QAction_ptr_QWidget_ptr(
    const QHash<QAction *, QWidget *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QAction *, QWidget *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QAction_ptr_QWidget_ptr(
    const QHash<QAction *, QWidget *> *self,
    QAction *key) {
  return self->contains(key);
}

//  QHash<QAction *, QWidget *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_map_get_QHash_QAction_ptr_QWidget_ptr(
    const QHash<QAction *, QWidget *> *self,
    QAction *key) {
  return self->value(key);
}

//  QHash<QAction *, QWidget *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QAction_ptr_QWidget_ptr(
    QHash<QAction *, QWidget *> *self) {
  delete self;
}

//  QHash<QWidget *, QPersistentModelIndex>: QHash<QWidget *,
//      QPersistentModelIndex>()
extern "C" Q_DECL_EXPORT
QHash<QWidget *, QPersistentModelIndex> *ritual_map_make_QHash_QWidget_ptr_QPersistentModelIndex() {
  return new QHash<QWidget *, QPersistentModelIndex>();
}

//  QHash<QWidget *, QPersistentModelIndex>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QWidget_ptr_QPersistentModelIndex(
    QHash<QWidget *, QPersistentModelIndex> *self,
    QWidget *key,
    const QPersistentModelIndex *value) {
  self->insert(key, *value);
}

//  QHash<QWidget *, QPersistentModelIndex>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QWidget_ptr_QPersistentModelIndex(
    const QHash<QWidget *, QPersistentModelIndex> *self) {
  return self->size();
}

//  QHash<QWidget *, QPersistentModelIndex>: the key at a place
extern "C" Q_DECL_EXPORT
QWidget *ritual_map_key_QHash_QWidget_ptr_QPersistentModelIndex(
    const QHash<QWidget *, QPersistentModelIndex> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QWidget *, QPersistentModelIndex>: the value at a place
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_map_value_QHash_QWidget_ptr_QPersistentModelIndex(
    const QHash<QWidget *, QPersistentModelIndex> *self,
    long long index) {
  return new QPersistentModelIndex(*std::next(self->constBegin(), index));
}

//  QHash<QWidget *, QPersistentModelIndex>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QWidget_ptr_QPersistentModelIndex(
    const QHash<QWidget *, QPersistentModelIndex> *self,
    QWidget *key) {
  return self->contains(key);
}

//  QHash<QWidget *, QPersistentModelIndex>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_map_get_QHash_QWidget_ptr_QPersistentModelIndex(
    const QHash<QWidget *, QPersistentModelIndex> *self,
    QWidget *key) {
  return new QPersistentModelIndex(self->value(key));
}

//  QHash<QWidget *, QPersistentModelIndex>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QWidget_ptr_QPersistentModelIndex(
    QHash<QWidget *, QPersistentModelIndex> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
//      qintptr *result)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QWidget11nativeEventERK10QByteArrayPvPx(
    QWidget *self,
    const QByteArray *eventType,
    void *message,
    qintptr *result) {
  return static_cast<OwnQWidget *>(self)->OwnQWidget::nativeEvent(
      *eventType,
      message,
      result);
}

//  the QMetaType of QList<QWidget *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QWidget *>>());
}

//  the QMetaSequence of QList<QWidget *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWidget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWidget *>>());
}

//  the QMetaType of QSet<QWidget *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QWidget *>>());
}

//  the QMetaSequence of QSet<QWidget *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QWidget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QWidget *>>());
}

//  the QMetaAssociation of QSet<QWidget *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QWidget_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QWidget *>>());
}

//  the QMetaType of QHash<QWidget *, QRect>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QWidget_ptr_QRect() {
  return new QMetaType(QMetaType::fromType<QHash<QWidget *, QRect>>());
}

//  the QMetaAssociation of QHash<QWidget *, QRect>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QWidget_ptr_QRect() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QWidget *, QRect>>());
}

//  the QMetaType of QHash<QAction *, QWidget *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QAction_ptr_QWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QAction *, QWidget *>>());
}

//  the QMetaAssociation of QHash<QAction *, QWidget *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QAction_ptr_QWidget_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QAction *, QWidget *>>());
}

//  the QMetaType of QMap<int, QWidget *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<int, QWidget *>>());
}

//  the QMetaAssociation of QMap<int, QWidget *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QWidget_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QWidget *>>());
}

//  the QMetaType of QHash<QWidget *, QPersistentModelIndex>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QWidget_ptr_QPersistentModelIndex() {
  return new QMetaType(QMetaType::fromType<QHash<QWidget *, QPersistentModelIndex>>());
}

//  the QMetaAssociation of QHash<QWidget *, QPersistentModelIndex>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QWidget_ptr_QPersistentModelIndex() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QWidget *, QPersistentModelIndex>>());
}

//  An address of a QWidget and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQWidget {
  QWidget *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQWidget &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QWidget() {
  return new QMetaType(QMetaType::fromType<CuteSaidQWidget>());
}
