//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimediaWidgets/qvideowidget.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtMultimediaWidgets/qvideowidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QVideoWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQVideoWidget : QVideoWidget {
  using QVideoWidget::event;
  using QVideoWidget::showEvent;
  using QVideoWidget::hideEvent;
  using QVideoWidget::resizeEvent;
  using QVideoWidget::moveEvent;
};

//  A QVideoWidget that Python can take functions over in. Every QVideoWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSize * (*CuteQVideoWidgetCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVideoWidgetCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoWidgetCall2)(const void *, QShowEvent *, int *);
typedef void (*CuteQVideoWidgetCall3)(const void *, QHideEvent *, int *);
typedef void (*CuteQVideoWidgetCall4)(const void *, QResizeEvent *, int *);
typedef void (*CuteQVideoWidgetCall5)(const void *, QMoveEvent *, int *);
typedef int (*CuteQVideoWidgetCall6)(const void *, int *);
typedef void (*CuteQVideoWidgetCall7)(const void *, bool, int *);
typedef const QSize * (*CuteQVideoWidgetCall8)(const void *, int *);
typedef int (*CuteQVideoWidgetCall9)(const void *, int, int *);
typedef bool (*CuteQVideoWidgetCall10)(const void *, int *);
typedef void * (*CuteQVideoWidgetCall11)(const void *, int *);
typedef void (*CuteQVideoWidgetCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQVideoWidgetCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQVideoWidgetCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQVideoWidgetCall15)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQVideoWidgetCall16)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQVideoWidgetCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQVideoWidgetCall18)(const void *, QKeyEvent *, int *);
typedef void (*CuteQVideoWidgetCall19)(const void *, QFocusEvent *, int *);
typedef void (*CuteQVideoWidgetCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQVideoWidgetCall21)(const void *, QEnterEvent *, int *);
typedef void (*CuteQVideoWidgetCall22)(const void *, QEvent *, int *);
typedef void (*CuteQVideoWidgetCall23)(const void *, QPaintEvent *, int *);
typedef void (*CuteQVideoWidgetCall24)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQVideoWidgetCall25)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQVideoWidgetCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQVideoWidgetCall27)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQVideoWidgetCall28)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQVideoWidgetCall29)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQVideoWidgetCall30)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQVideoWidgetCall31)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQVideoWidgetCall32)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQVideoWidgetCall33)(const void *, QEvent *, int *);
typedef int (*CuteQVideoWidgetCall34)(const void *, int, int *);
typedef void (*CuteQVideoWidgetCall35)(const void *, QPainter *, int *);
typedef void * (*CuteQVideoWidgetCall36)(const void *, QPoint *, int *);
typedef void * (*CuteQVideoWidgetCall37)(const void *, int *);
typedef void (*CuteQVideoWidgetCall38)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQVideoWidgetCall39)(const void *, int, int *);
typedef bool (*CuteQVideoWidgetCall40)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVideoWidgetCall41)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoWidgetCall42)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoWidgetCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoWidgetCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoWidgetCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoWidgetCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVideoWidget : public QVideoWidget {
public:
  using QVideoWidget::QVideoWidget;
  void *taken[47] = {};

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
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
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

  //  QSize QVideoWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall0 cuteCall = reinterpret_cast<CuteQVideoWidgetCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVideoWidget::sizeHint();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QVideoWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall1 cuteCall = reinterpret_cast<CuteQVideoWidgetCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVideoWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QVideoWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall2 cuteCall = reinterpret_cast<CuteQVideoWidgetCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QVideoWidget::showEvent(event);
  }

  //  void QVideoWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall3 cuteCall = reinterpret_cast<CuteQVideoWidgetCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QVideoWidget::hideEvent(event);
  }

  //  void QVideoWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall4 cuteCall = reinterpret_cast<CuteQVideoWidgetCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QVideoWidget::resizeEvent(event);
  }

  //  void QVideoWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall5 cuteCall = reinterpret_cast<CuteQVideoWidgetCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QVideoWidget::moveEvent(event);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall6 cuteCall = reinterpret_cast<CuteQVideoWidgetCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall7 cuteCall = reinterpret_cast<CuteQVideoWidgetCall7>(taken[7]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall8 cuteCall = reinterpret_cast<CuteQVideoWidgetCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall9 cuteCall = reinterpret_cast<CuteQVideoWidgetCall9>(taken[9]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall10 cuteCall = reinterpret_cast<CuteQVideoWidgetCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall11 cuteCall = reinterpret_cast<CuteQVideoWidgetCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall12 cuteCall = reinterpret_cast<CuteQVideoWidgetCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall13 cuteCall = reinterpret_cast<CuteQVideoWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall14 cuteCall = reinterpret_cast<CuteQVideoWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall15 cuteCall = reinterpret_cast<CuteQVideoWidgetCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall16 cuteCall = reinterpret_cast<CuteQVideoWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall17 cuteCall = reinterpret_cast<CuteQVideoWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall18 cuteCall = reinterpret_cast<CuteQVideoWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall19 cuteCall = reinterpret_cast<CuteQVideoWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall20 cuteCall = reinterpret_cast<CuteQVideoWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall21 cuteCall = reinterpret_cast<CuteQVideoWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall22 cuteCall = reinterpret_cast<CuteQVideoWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall23 cuteCall = reinterpret_cast<CuteQVideoWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall24 cuteCall = reinterpret_cast<CuteQVideoWidgetCall24>(taken[24]);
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
      CuteQVideoWidgetCall25 cuteCall = reinterpret_cast<CuteQVideoWidgetCall25>(taken[25]);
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
      CuteQVideoWidgetCall26 cuteCall = reinterpret_cast<CuteQVideoWidgetCall26>(taken[26]);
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
      CuteQVideoWidgetCall27 cuteCall = reinterpret_cast<CuteQVideoWidgetCall27>(taken[27]);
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
      CuteQVideoWidgetCall28 cuteCall = reinterpret_cast<CuteQVideoWidgetCall28>(taken[28]);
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
      CuteQVideoWidgetCall29 cuteCall = reinterpret_cast<CuteQVideoWidgetCall29>(taken[29]);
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
      CuteQVideoWidgetCall30 cuteCall = reinterpret_cast<CuteQVideoWidgetCall30>(taken[30]);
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
      CuteQVideoWidgetCall31 cuteCall = reinterpret_cast<CuteQVideoWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall32 cuteCall = reinterpret_cast<CuteQVideoWidgetCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall33 cuteCall = reinterpret_cast<CuteQVideoWidgetCall33>(taken[33]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall34 cuteCall = reinterpret_cast<CuteQVideoWidgetCall34>(taken[34]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall35 cuteCall = reinterpret_cast<CuteQVideoWidgetCall35>(taken[35]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall36 cuteCall = reinterpret_cast<CuteQVideoWidgetCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall37 cuteCall = reinterpret_cast<CuteQVideoWidgetCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall38 cuteCall = reinterpret_cast<CuteQVideoWidgetCall38>(taken[38]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall39 cuteCall = reinterpret_cast<CuteQVideoWidgetCall39>(taken[39]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQVideoWidgetCall40 cuteCall = reinterpret_cast<CuteQVideoWidgetCall40>(taken[40]);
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
      CuteQVideoWidgetCall41 cuteCall = reinterpret_cast<CuteQVideoWidgetCall41>(taken[41]);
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
      CuteQVideoWidgetCall42 cuteCall = reinterpret_cast<CuteQVideoWidgetCall42>(taken[42]);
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
      CuteQVideoWidgetCall43 cuteCall = reinterpret_cast<CuteQVideoWidgetCall43>(taken[43]);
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
      CuteQVideoWidgetCall44 cuteCall = reinterpret_cast<CuteQVideoWidgetCall44>(taken[44]);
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
      CuteQVideoWidgetCall45 cuteCall = reinterpret_cast<CuteQVideoWidgetCall45>(taken[45]);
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
      CuteQVideoWidgetCall46 cuteCall = reinterpret_cast<CuteQVideoWidgetCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : QVideoWidget::metaObject();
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
    return QVideoWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVideoWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QVideoWidget10metaObjectEv(
    const QVideoWidget *self) {
  return self->metaObject();
}

//  void *QVideoWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QVideoWidget11qt_metacastEPKc(
    QVideoWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVideoWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QVideoWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QVideoWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVideoWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QVideoWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVideoWidget::tr(s, c, n));
}

//  QVideoWidget::QVideoWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QVideoWidget *ritual_ZN12QVideoWidgetC1EP7QWidget(QWidget *parent) {
  return new CuteQVideoWidget(parent);
}

//  QVideoWidget::~QVideoWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidgetD1Ev(QVideoWidget *self) {
  delete self;
}

//  QVideoSink *QVideoWidget::videoSink() const
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_ZNK12QVideoWidget9videoSinkEv(const QVideoWidget *self) {
  return self->videoSink();
}

//  Qt::AspectRatioMode QVideoWidget::aspectRatioMode() const
extern "C" Q_DECL_EXPORT
Qt::AspectRatioMode ritual_ZNK12QVideoWidget15aspectRatioModeEv(
    const QVideoWidget *self) {
  return self->aspectRatioMode();
}

//  QSize QVideoWidget::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QVideoWidget8sizeHintEv(const QVideoWidget *self) {
  return new QSize(self->sizeHint());
}

//  void QVideoWidget::setFullScreen(bool fullScreen)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget13setFullScreenEb(
    QVideoWidget *self,
    bool fullScreen) {
  self->setFullScreen(fullScreen);
}

//  void QVideoWidget::setAspectRatioMode(Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget18setAspectRatioModeEN2Qt15AspectRatioModeE(
    QVideoWidget *self,
    Qt::AspectRatioMode mode) {
  self->setAspectRatioMode(mode);
}

//  void QVideoWidget::fullScreenChanged(bool fullScreen)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget17fullScreenChangedEb(
    QVideoWidget *self,
    bool fullScreen) {
  self->fullScreenChanged(fullScreen);
}

//  void QVideoWidget::aspectRatioModeChanged(Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget22aspectRatioModeChangedEN2Qt15AspectRatioModeE(
    QVideoWidget *self,
    Qt::AspectRatioMode mode) {
  self->aspectRatioModeChanged(mode);
}

//  bool QVideoWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QVideoWidget5eventEP6QEvent(
    QVideoWidget *self,
    QEvent *event) {
  return self->event(event);
}

//  void QVideoWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget9showEventEP10QShowEvent(
    QVideoWidget *self,
    QShowEvent *event) {
  self->showEvent(event);
}

//  void QVideoWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget9hideEventEP10QHideEvent(
    QVideoWidget *self,
    QHideEvent *event) {
  self->hideEvent(event);
}

//  void QVideoWidget::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget11resizeEventEP12QResizeEvent(
    QVideoWidget *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QVideoWidget::moveEvent(QMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVideoWidget9moveEventEP10QMoveEvent(
    QVideoWidget *self,
    QMoveEvent *event) {
  self->moveEvent(event);
}

//  QVideoWidgetPrivate *QVideoWidget::d_func()
extern "C" Q_DECL_EXPORT
QVideoWidgetPrivate *ritual_ZN12QVideoWidget6d_funcEv(QVideoWidget *self) {
  return self->d_func();
}

//  const QVideoWidgetPrivate *QVideoWidget::d_func() const
extern "C" Q_DECL_EXPORT
const QVideoWidgetPrivate *ritual_ZNK12QVideoWidget6d_funcEv(
    const QVideoWidget *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQVideoWidget, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVideoWidget(
    QVideoWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVideoWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QVideoWidget, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVideoWidget() {
  return &QVideoWidget::staticMetaObject;
}

//  QSize QVideoWidget::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK12QVideoWidget8sizeHintEv(const QVideoWidget *self) {
  return new QSize(self->QVideoWidget::sizeHint());
}

//  bool QVideoWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QVideoWidget5eventEP6QEvent(
    QVideoWidget *self,
    QEvent *event) {
  return static_cast<OwnQVideoWidget *>(self)->OwnQVideoWidget::event(event);
}

//  void QVideoWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QVideoWidget9showEventEP10QShowEvent(
    QVideoWidget *self,
    QShowEvent *event) {
  static_cast<OwnQVideoWidget *>(self)->OwnQVideoWidget::showEvent(event);
}

//  void QVideoWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QVideoWidget9hideEventEP10QHideEvent(
    QVideoWidget *self,
    QHideEvent *event) {
  static_cast<OwnQVideoWidget *>(self)->OwnQVideoWidget::hideEvent(event);
}

//  void QVideoWidget::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QVideoWidget11resizeEventEP12QResizeEvent(
    QVideoWidget *self,
    QResizeEvent *event) {
  static_cast<OwnQVideoWidget *>(self)->OwnQVideoWidget::resizeEvent(event);
}

//  void QVideoWidget::moveEvent(QMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QVideoWidget9moveEventEP10QMoveEvent(
    QVideoWidget *self,
    QMoveEvent *event) {
  static_cast<OwnQVideoWidget *>(self)->OwnQVideoWidget::moveEvent(event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVideoWidgetPrivate * QVideoWidget::d_ptr
extern "C" Q_DECL_EXPORT
QVideoWidgetPrivate *ritual_get_12QVideoWidget5d_ptr(QVideoWidget *self) {
  return self->d_ptr;
}

//  writes the data member QVideoWidgetPrivate * QVideoWidget::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_12QVideoWidget5d_ptr(
    QVideoWidget *self,
    QVideoWidgetPrivate *value) {
  self->d_ptr = value;
}
