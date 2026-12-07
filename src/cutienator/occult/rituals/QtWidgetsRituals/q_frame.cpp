//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qframe.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qframe.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QFrame may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFrame : QFrame {
  using QFrame::event;
  using QFrame::paintEvent;
  using QFrame::changeEvent;
  using QFrame::initStyleOption;
};

//  A QFrame that Python can take functions over in. Every QFrame
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSize * (*CuteQFrameCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFrameCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQFrameCall2)(const void *, QPaintEvent *, int *);
typedef void (*CuteQFrameCall3)(const void *, QEvent *, int *);
typedef void (*CuteQFrameCall4)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQFrameCall5)(const void *, int *);
typedef void (*CuteQFrameCall6)(const void *, bool, int *);
typedef const QSize * (*CuteQFrameCall7)(const void *, int *);
typedef int (*CuteQFrameCall8)(const void *, int, int *);
typedef bool (*CuteQFrameCall9)(const void *, int *);
typedef void * (*CuteQFrameCall10)(const void *, int *);
typedef void (*CuteQFrameCall11)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFrameCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFrameCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFrameCall14)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQFrameCall15)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQFrameCall16)(const void *, QKeyEvent *, int *);
typedef void (*CuteQFrameCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQFrameCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQFrameCall19)(const void *, QFocusEvent *, int *);
typedef void (*CuteQFrameCall20)(const void *, QEnterEvent *, int *);
typedef void (*CuteQFrameCall21)(const void *, QEvent *, int *);
typedef void (*CuteQFrameCall22)(const void *, QMoveEvent *, int *);
typedef void (*CuteQFrameCall23)(const void *, QResizeEvent *, int *);
typedef void (*CuteQFrameCall24)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQFrameCall25)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQFrameCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQFrameCall27)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFrameCall28)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFrameCall29)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFrameCall30)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFrameCall31)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQFrameCall32)(const void *, QShowEvent *, int *);
typedef void (*CuteQFrameCall33)(const void *, QHideEvent *, int *);
typedef bool (*CuteQFrameCall34)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQFrameCall35)(const void *, int, int *);
typedef void (*CuteQFrameCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQFrameCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQFrameCall38)(const void *, int *);
typedef void (*CuteQFrameCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQFrameCall40)(const void *, int, int *);
typedef bool (*CuteQFrameCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFrameCall42)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFrameCall43)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFrameCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFrameCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFrameCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFrameCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFrame : public QFrame {
public:
  using QFrame::QFrame;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[24] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[41] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSize QFrame::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFrameCall0 cuteCall = reinterpret_cast<CuteQFrameCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFrame::sizeHint();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QFrame::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFrameCall1 cuteCall = reinterpret_cast<CuteQFrameCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFrame::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QFrame::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFrameCall2 cuteCall = reinterpret_cast<CuteQFrameCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::paintEvent(a0);
  }

  //  void QFrame::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFrameCall3 cuteCall = reinterpret_cast<CuteQFrameCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFrameCall4 cuteCall = reinterpret_cast<CuteQFrameCall4>(taken[4]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFrameCall5 cuteCall = reinterpret_cast<CuteQFrameCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFrameCall6 cuteCall = reinterpret_cast<CuteQFrameCall6>(taken[6]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFrameCall7 cuteCall = reinterpret_cast<CuteQFrameCall7>(taken[7]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFrameCall8 cuteCall = reinterpret_cast<CuteQFrameCall8>(taken[8]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFrameCall9 cuteCall = reinterpret_cast<CuteQFrameCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFrameCall10 cuteCall = reinterpret_cast<CuteQFrameCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFrameCall11 cuteCall = reinterpret_cast<CuteQFrameCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFrameCall12 cuteCall = reinterpret_cast<CuteQFrameCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFrameCall13 cuteCall = reinterpret_cast<CuteQFrameCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFrameCall14 cuteCall = reinterpret_cast<CuteQFrameCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFrameCall15 cuteCall = reinterpret_cast<CuteQFrameCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFrameCall16 cuteCall = reinterpret_cast<CuteQFrameCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFrameCall17 cuteCall = reinterpret_cast<CuteQFrameCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFrameCall18 cuteCall = reinterpret_cast<CuteQFrameCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQFrameCall19 cuteCall = reinterpret_cast<CuteQFrameCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQFrameCall20 cuteCall = reinterpret_cast<CuteQFrameCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFrameCall21 cuteCall = reinterpret_cast<CuteQFrameCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFrameCall22 cuteCall = reinterpret_cast<CuteQFrameCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFrameCall23 cuteCall = reinterpret_cast<CuteQFrameCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQFrameCall24 cuteCall = reinterpret_cast<CuteQFrameCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQFrameCall25 cuteCall = reinterpret_cast<CuteQFrameCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFrameCall26 cuteCall = reinterpret_cast<CuteQFrameCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFrameCall27 cuteCall = reinterpret_cast<CuteQFrameCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQFrameCall28 cuteCall = reinterpret_cast<CuteQFrameCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQFrameCall29 cuteCall = reinterpret_cast<CuteQFrameCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQFrameCall30 cuteCall = reinterpret_cast<CuteQFrameCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQFrameCall31 cuteCall = reinterpret_cast<CuteQFrameCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQFrameCall32 cuteCall = reinterpret_cast<CuteQFrameCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQFrameCall33 cuteCall = reinterpret_cast<CuteQFrameCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQFrameCall34 cuteCall = reinterpret_cast<CuteQFrameCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQFrameCall35 cuteCall = reinterpret_cast<CuteQFrameCall35>(taken[35]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQFrameCall36 cuteCall = reinterpret_cast<CuteQFrameCall36>(taken[36]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQFrameCall37 cuteCall = reinterpret_cast<CuteQFrameCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQFrameCall38 cuteCall = reinterpret_cast<CuteQFrameCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQFrameCall39 cuteCall = reinterpret_cast<CuteQFrameCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQFrameCall40 cuteCall = reinterpret_cast<CuteQFrameCall40>(taken[40]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQFrameCall41 cuteCall = reinterpret_cast<CuteQFrameCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQFrameCall42 cuteCall = reinterpret_cast<CuteQFrameCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQFrameCall43 cuteCall = reinterpret_cast<CuteQFrameCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQFrameCall44 cuteCall = reinterpret_cast<CuteQFrameCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQFrameCall45 cuteCall = reinterpret_cast<CuteQFrameCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQFrameCall46 cuteCall = reinterpret_cast<CuteQFrameCall46>(taken[46]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQFrameCall47 cuteCall = reinterpret_cast<CuteQFrameCall47>(taken[47]);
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
    return cuteClassMeta ? cuteClassMeta : QFrame::metaObject();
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
    return QFrame::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QFrame::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK6QFrame10metaObjectEv(const QFrame *self) {
  return self->metaObject();
}

//  void *QFrame::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QFrame11qt_metacastEPKc(QFrame *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QFrame::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QFrame11qt_metacallEN11QMetaObject4CallEiPPv(
    QFrame *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QFrame::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QFrame2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QFrame::tr(s, c, n));
}

//  QFrame::QFrame(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QFrame *ritual_ZN6QFrameC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int f) {
  return new CuteQFrame(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  QFrame::~QFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrameD1Ev(QFrame *self) {
  delete self;
}

//  int QFrame::frameStyle() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QFrame10frameStyleEv(const QFrame *self) {
  return self->frameStyle();
}

//  void QFrame::setFrameStyle(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame13setFrameStyleEi(QFrame *self, int a0) {
  self->setFrameStyle(a0);
}

//  int QFrame::frameWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QFrame10frameWidthEv(const QFrame *self) {
  return self->frameWidth();
}

//  QSize QFrame::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK6QFrame8sizeHintEv(const QFrame *self) {
  return new QSize(self->sizeHint());
}

//  Shape QFrame::frameShape() const
extern "C" Q_DECL_EXPORT
QFrame::Shape ritual_ZNK6QFrame10frameShapeEv(const QFrame *self) {
  return self->frameShape();
}

//  void QFrame::setFrameShape(Shape a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame13setFrameShapeENS_5ShapeE(
    QFrame *self,
    QFrame::Shape a0) {
  self->setFrameShape(a0);
}

//  Shadow QFrame::frameShadow() const
extern "C" Q_DECL_EXPORT
QFrame::Shadow ritual_ZNK6QFrame11frameShadowEv(const QFrame *self) {
  return self->frameShadow();
}

//  void QFrame::setFrameShadow(Shadow a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame14setFrameShadowENS_6ShadowE(
    QFrame *self,
    QFrame::Shadow a0) {
  self->setFrameShadow(a0);
}

//  int QFrame::lineWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QFrame9lineWidthEv(const QFrame *self) {
  return self->lineWidth();
}

//  void QFrame::setLineWidth(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame12setLineWidthEi(QFrame *self, int a0) {
  self->setLineWidth(a0);
}

//  int QFrame::midLineWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QFrame12midLineWidthEv(const QFrame *self) {
  return self->midLineWidth();
}

//  void QFrame::setMidLineWidth(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame15setMidLineWidthEi(QFrame *self, int a0) {
  self->setMidLineWidth(a0);
}

//  QRect QFrame::frameRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK6QFrame9frameRectEv(const QFrame *self) {
  return new QRect(self->frameRect());
}

//  void QFrame::setFrameRect(const QRect &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame12setFrameRectERK5QRect(QFrame *self, const QRect *a0) {
  self->setFrameRect(*a0);
}

//  bool QFrame::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QFrame5eventEP6QEvent(QFrame *self, QEvent *e) {
  return self->event(e);
}

//  void QFrame::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame10paintEventEP11QPaintEvent(
    QFrame *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QFrame::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame11changeEventEP6QEvent(QFrame *self, QEvent *a0) {
  self->changeEvent(a0);
}

//  void QFrame::drawFrame(QPainter *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QFrame9drawFrameEP8QPainter(QFrame *self, QPainter *a0) {
  self->drawFrame(a0);
}

//  QFrame::QFrame(QFramePrivate &dd, QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QFrame *ritual_ZN6QFrameC1ER13QFramePrivateP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QFramePrivate *dd,
    QWidget *parent,
    int f) {
  return new CuteQFrame(*dd, parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  void QFrame::initStyleOption(QStyleOptionFrame *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame(
    const QFrame *self,
    QStyleOptionFrame *option) {
  self->initStyleOption(option);
}

//  QFramePrivate *QFrame::d_func()
extern "C" Q_DECL_EXPORT
QFramePrivate *ritual_ZN6QFrame6d_funcEv(QFrame *self) {
  return self->d_func();
}

//  const QFramePrivate *QFrame::d_func() const
extern "C" Q_DECL_EXPORT
const QFramePrivate *ritual_ZNK6QFrame6d_funcEv(const QFrame *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQFrame, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFrame(QFrame *self, const char *key, void *call) {
  return static_cast<CuteQFrame *>(self)->take(key, call);
}

//  the method list moc wrote for QFrame, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFrame() {
  return &QFrame::staticMetaObject;
}

//  QSize QFrame::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK6QFrame8sizeHintEv(const QFrame *self) {
  return new QSize(self->QFrame::sizeHint());
}

//  bool QFrame::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN6QFrame5eventEP6QEvent(QFrame *self, QEvent *e) {
  return static_cast<OwnQFrame *>(self)->OwnQFrame::event(e);
}

//  void QFrame::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QFrame10paintEventEP11QPaintEvent(
    QFrame *self,
    QPaintEvent *a0) {
  static_cast<OwnQFrame *>(self)->OwnQFrame::paintEvent(a0);
}

//  void QFrame::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QFrame11changeEventEP6QEvent(QFrame *self, QEvent *a0) {
  static_cast<OwnQFrame *>(self)->OwnQFrame::changeEvent(a0);
}

//  void QFrame::initStyleOption(QStyleOptionFrame *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame(
    const QFrame *self,
    QStyleOptionFrame *option) {
  static_cast<const OwnQFrame *>(self)->OwnQFrame::initStyleOption(option);
}
