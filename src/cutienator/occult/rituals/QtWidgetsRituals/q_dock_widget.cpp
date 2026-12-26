//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qdockwidget.h, Qt 6.12.0. Changes made here are lost, save the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
#include <QtWidgets/qdockwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Only a class built on QDockWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDockWidget : QDockWidget {
  using QDockWidget::changeEvent;
  using QDockWidget::closeEvent;
  using QDockWidget::paintEvent;
  using QDockWidget::event;
  using QDockWidget::initStyleOption;
};

//  A QDockWidget that Python can take functions over in. Every QDockWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dockwidget)
typedef void (*CuteQDockWidgetCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
typedef void (*CuteQDockWidgetCall1)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
typedef void (*CuteQDockWidgetCall2)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(dockwidget)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dockwidget)
typedef bool (*CuteQDockWidgetCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(dockwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dockwidget)
typedef void (*CuteQDockWidgetCall4)(const void *, QStyleOptionDockWidget *, int *);
#endif  // QT_CONFIG(dockwidget)
typedef int (*CuteQDockWidgetCall5)(const void *, int *);
typedef void (*CuteQDockWidgetCall6)(const void *, bool, int *);
typedef const QSize * (*CuteQDockWidgetCall7)(const void *, int *);
typedef const QSize * (*CuteQDockWidgetCall8)(const void *, int *);
typedef int (*CuteQDockWidgetCall9)(const void *, int, int *);
typedef bool (*CuteQDockWidgetCall10)(const void *, int *);
typedef void * (*CuteQDockWidgetCall11)(const void *, int *);
typedef void (*CuteQDockWidgetCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDockWidgetCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDockWidgetCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDockWidgetCall15)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQDockWidgetCall16)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQDockWidgetCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDockWidgetCall18)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDockWidgetCall19)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDockWidgetCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDockWidgetCall21)(const void *, QEnterEvent *, int *);
typedef void (*CuteQDockWidgetCall22)(const void *, QEvent *, int *);
typedef void (*CuteQDockWidgetCall23)(const void *, QMoveEvent *, int *);
typedef void (*CuteQDockWidgetCall24)(const void *, QResizeEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQDockWidgetCall25)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQDockWidgetCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQDockWidgetCall27)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDockWidgetCall28)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDockWidgetCall29)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDockWidgetCall30)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDockWidgetCall31)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQDockWidgetCall32)(const void *, QShowEvent *, int *);
typedef void (*CuteQDockWidgetCall33)(const void *, QHideEvent *, int *);
typedef bool (*CuteQDockWidgetCall34)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQDockWidgetCall35)(const void *, int, int *);
typedef void (*CuteQDockWidgetCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQDockWidgetCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQDockWidgetCall38)(const void *, int *);
typedef void (*CuteQDockWidgetCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQDockWidgetCall40)(const void *, int, int *);
typedef bool (*CuteQDockWidgetCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDockWidgetCall42)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDockWidgetCall43)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDockWidgetCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDockWidgetCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDockWidgetCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDockWidgetCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDockWidget : public QDockWidget {
public:
  using QDockWidget::QDockWidget;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dockwidget)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dockwidget)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dockwidget)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dockwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dockwidget)
    if (!std::strcmp(key, "_ZNK11QDockWidget15initStyleOptionEP22QStyleOptionDockWidget")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dockwidget)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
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
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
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

#if QT_CONFIG(dockwidget)
  //  void QDockWidget::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall0 cuteCall = reinterpret_cast<CuteQDockWidgetCall0>(taken[0]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDockWidget::changeEvent(event);
  }
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
  //  void QDockWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall1 cuteCall = reinterpret_cast<CuteQDockWidgetCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDockWidget::closeEvent(event);
  }
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
  //  void QDockWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall2 cuteCall = reinterpret_cast<CuteQDockWidgetCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDockWidget::paintEvent(event);
  }
#endif  // QT_CONFIG(dockwidget)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dockwidget)
  //  bool QDockWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall3 cuteCall = reinterpret_cast<CuteQDockWidgetCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDockWidget::event(event);
  }
#endif  // QT_CONFIG(dockwidget)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(dockwidget)
  //  void QDockWidget::initStyleOption(QStyleOptionDockWidget *option)
  //      const
  void initStyleOption(QStyleOptionDockWidget *option) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall4 cuteCall = reinterpret_cast<CuteQDockWidgetCall4>(taken[4]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QDockWidget::initStyleOption(option);
  }
#endif  // QT_CONFIG(dockwidget)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall5 cuteCall = reinterpret_cast<CuteQDockWidgetCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall6 cuteCall = reinterpret_cast<CuteQDockWidgetCall6>(taken[6]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall7 cuteCall = reinterpret_cast<CuteQDockWidgetCall7>(taken[7]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall8 cuteCall = reinterpret_cast<CuteQDockWidgetCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall9 cuteCall = reinterpret_cast<CuteQDockWidgetCall9>(taken[9]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall10 cuteCall = reinterpret_cast<CuteQDockWidgetCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall11 cuteCall = reinterpret_cast<CuteQDockWidgetCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall12 cuteCall = reinterpret_cast<CuteQDockWidgetCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall13 cuteCall = reinterpret_cast<CuteQDockWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall14 cuteCall = reinterpret_cast<CuteQDockWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall15 cuteCall = reinterpret_cast<CuteQDockWidgetCall15>(taken[15]);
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
      CuteQDockWidgetCall16 cuteCall = reinterpret_cast<CuteQDockWidgetCall16>(taken[16]);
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
      CuteQDockWidgetCall17 cuteCall = reinterpret_cast<CuteQDockWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall18 cuteCall = reinterpret_cast<CuteQDockWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall19 cuteCall = reinterpret_cast<CuteQDockWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall20 cuteCall = reinterpret_cast<CuteQDockWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall21 cuteCall = reinterpret_cast<CuteQDockWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall22 cuteCall = reinterpret_cast<CuteQDockWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall23 cuteCall = reinterpret_cast<CuteQDockWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall24 cuteCall = reinterpret_cast<CuteQDockWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall25 cuteCall = reinterpret_cast<CuteQDockWidgetCall25>(taken[25]);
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
      CuteQDockWidgetCall26 cuteCall = reinterpret_cast<CuteQDockWidgetCall26>(taken[26]);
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
      CuteQDockWidgetCall27 cuteCall = reinterpret_cast<CuteQDockWidgetCall27>(taken[27]);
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
      CuteQDockWidgetCall28 cuteCall = reinterpret_cast<CuteQDockWidgetCall28>(taken[28]);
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
      CuteQDockWidgetCall29 cuteCall = reinterpret_cast<CuteQDockWidgetCall29>(taken[29]);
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
      CuteQDockWidgetCall30 cuteCall = reinterpret_cast<CuteQDockWidgetCall30>(taken[30]);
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
      CuteQDockWidgetCall31 cuteCall = reinterpret_cast<CuteQDockWidgetCall31>(taken[31]);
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
      CuteQDockWidgetCall32 cuteCall = reinterpret_cast<CuteQDockWidgetCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall33 cuteCall = reinterpret_cast<CuteQDockWidgetCall33>(taken[33]);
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
      CuteQDockWidgetCall34 cuteCall = reinterpret_cast<CuteQDockWidgetCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall35 cuteCall = reinterpret_cast<CuteQDockWidgetCall35>(taken[35]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall36 cuteCall = reinterpret_cast<CuteQDockWidgetCall36>(taken[36]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall37 cuteCall = reinterpret_cast<CuteQDockWidgetCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall38 cuteCall = reinterpret_cast<CuteQDockWidgetCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall39 cuteCall = reinterpret_cast<CuteQDockWidgetCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall40 cuteCall = reinterpret_cast<CuteQDockWidgetCall40>(taken[40]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDockWidgetCall41 cuteCall = reinterpret_cast<CuteQDockWidgetCall41>(taken[41]);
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
      CuteQDockWidgetCall42 cuteCall = reinterpret_cast<CuteQDockWidgetCall42>(taken[42]);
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
      CuteQDockWidgetCall43 cuteCall = reinterpret_cast<CuteQDockWidgetCall43>(taken[43]);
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
      CuteQDockWidgetCall44 cuteCall = reinterpret_cast<CuteQDockWidgetCall44>(taken[44]);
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
      CuteQDockWidgetCall45 cuteCall = reinterpret_cast<CuteQDockWidgetCall45>(taken[45]);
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
      CuteQDockWidgetCall46 cuteCall = reinterpret_cast<CuteQDockWidgetCall46>(taken[46]);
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
      CuteQDockWidgetCall47 cuteCall = reinterpret_cast<CuteQDockWidgetCall47>(taken[47]);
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
    return cuteClassMeta ? cuteClassMeta : QDockWidget::metaObject();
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
    return QDockWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDockWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QDockWidget10metaObjectEv(
    const QDockWidget *self) {
  return self->metaObject();
}

//  void *QDockWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QDockWidget11qt_metacastEPKc(
    QDockWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDockWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QDockWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QDockWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDockWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QDockWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDockWidget::tr(s, c, n));
}

//  QDockWidget::QDockWidget(const QString &title, QWidget *parent,
//      Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QDockWidget *ritual_ZN11QDockWidgetC1ERK7QStringP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    const QString *title,
    QWidget *parent,
    int flags) {
  return new CuteQDockWidget(
      *title,
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  QDockWidget::QDockWidget(QWidget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QDockWidget *ritual_ZN11QDockWidgetC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new CuteQDockWidget(parent, QFlags<Qt::WindowType>::fromInt(flags));
}

//  QDockWidget::~QDockWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidgetD1Ev(QDockWidget *self) {
  delete self;
}

//  QWidget *QDockWidget::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK11QDockWidget6widgetEv(const QDockWidget *self) {
  return self->widget();
}

//  void QDockWidget::setWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget9setWidgetEP7QWidget(
    QDockWidget *self,
    QWidget *widget) {
  self->setWidget(widget);
}

//  void QDockWidget::setFeatures(DockWidgetFeatures features)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget11setFeaturesE6QFlagsINS_17DockWidgetFeatureEE(
    QDockWidget *self,
    int features) {
  self->setFeatures(
      QFlags<QDockWidget::DockWidgetFeature>::fromInt(features));
}

//  DockWidgetFeatures QDockWidget::features() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QDockWidget8featuresEv(const QDockWidget *self) {
  return static_cast<int>(self->features().toInt());
}

//  void QDockWidget::setFloating(bool floating)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget11setFloatingEb(
    QDockWidget *self,
    bool floating) {
  self->setFloating(floating);
}

//  bool QDockWidget::isFloating() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QDockWidget10isFloatingEv(const QDockWidget *self) {
  return self->isFloating();
}

//  void QDockWidget::setAllowedAreas(Qt::DockWidgetAreas areas)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget15setAllowedAreasE6QFlagsIN2Qt14DockWidgetAreaEE(
    QDockWidget *self,
    int areas) {
  self->setAllowedAreas(QFlags<Qt::DockWidgetArea>::fromInt(areas));
}

//  Qt::DockWidgetAreas QDockWidget::allowedAreas() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QDockWidget12allowedAreasEv(const QDockWidget *self) {
  return static_cast<int>(self->allowedAreas().toInt());
}

//  void QDockWidget::setTitleBarWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget17setTitleBarWidgetEP7QWidget(
    QDockWidget *self,
    QWidget *widget) {
  self->setTitleBarWidget(widget);
}

//  QWidget *QDockWidget::titleBarWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK11QDockWidget14titleBarWidgetEv(const QDockWidget *self) {
  return self->titleBarWidget();
}

//  void QDockWidget::setDockLocation(Qt::DockWidgetArea area)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget15setDockLocationEN2Qt14DockWidgetAreaE(
    QDockWidget *self,
    Qt::DockWidgetArea area) {
  self->setDockLocation(area);
}

//  Qt::DockWidgetArea QDockWidget::dockLocation() const
extern "C" Q_DECL_EXPORT
Qt::DockWidgetArea ritual_ZNK11QDockWidget12dockLocationEv(
    const QDockWidget *self) {
  return self->dockLocation();
}

//  bool QDockWidget::isAreaAllowed(Qt::DockWidgetArea area) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QDockWidget13isAreaAllowedEN2Qt14DockWidgetAreaE(
    const QDockWidget *self,
    Qt::DockWidgetArea area) {
  return self->isAreaAllowed(area);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QDockWidget *dockWidget)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugPK11QDockWidget(
    const QDebug *dbg,
    const QDockWidget *dockWidget) {
  return new QDebug(operator<<(*dbg, dockWidget));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_ACTION)
//  QAction *QDockWidget::toggleViewAction() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK11QDockWidget16toggleViewActionEv(
    const QDockWidget *self) {
  return self->toggleViewAction();
}
#endif  // !defined(QT_NO_ACTION)

//  void QDockWidget::featuresChanged(QDockWidget::DockWidgetFeatures
//      features)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget15featuresChangedE6QFlagsINS_17DockWidgetFeatureEE(
    QDockWidget *self,
    int features) {
  self->featuresChanged(
      QFlags<QDockWidget::DockWidgetFeature>::fromInt(features));
}

//  void QDockWidget::topLevelChanged(bool topLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget15topLevelChangedEb(
    QDockWidget *self,
    bool topLevel) {
  self->topLevelChanged(topLevel);
}

//  void QDockWidget::allowedAreasChanged(Qt::DockWidgetAreas allowedAreas)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget19allowedAreasChangedE6QFlagsIN2Qt14DockWidgetAreaEE(
    QDockWidget *self,
    int allowedAreas) {
  self->allowedAreasChanged(
      QFlags<Qt::DockWidgetArea>::fromInt(allowedAreas));
}

//  void QDockWidget::visibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget17visibilityChangedEb(
    QDockWidget *self,
    bool visible) {
  self->visibilityChanged(visible);
}

//  void QDockWidget::dockLocationChanged(Qt::DockWidgetArea area)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget19dockLocationChangedEN2Qt14DockWidgetAreaE(
    QDockWidget *self,
    Qt::DockWidgetArea area) {
  self->dockLocationChanged(area);
}

//  void QDockWidget::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget11changeEventEP6QEvent(
    QDockWidget *self,
    QEvent *event) {
  self->changeEvent(event);
}

//  void QDockWidget::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget10closeEventEP11QCloseEvent(
    QDockWidget *self,
    QCloseEvent *event) {
  self->closeEvent(event);
}

//  void QDockWidget::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDockWidget10paintEventEP11QPaintEvent(
    QDockWidget *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  bool QDockWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QDockWidget5eventEP6QEvent(
    QDockWidget *self,
    QEvent *event) {
  return self->event(event);
}

//  void QDockWidget::initStyleOption(QStyleOptionDockWidget *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QDockWidget15initStyleOptionEP22QStyleOptionDockWidget(
    const QDockWidget *self,
    QStyleOptionDockWidget *option) {
  self->initStyleOption(option);
}

//  a Python function taken by a CuteQDockWidget, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDockWidget(
    QDockWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDockWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QDockWidget, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDockWidget() {
  return &QDockWidget::staticMetaObject;
}

//  void QDockWidget::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QDockWidget11changeEventEP6QEvent(
    QDockWidget *self,
    QEvent *event) {
  static_cast<OwnQDockWidget *>(self)->OwnQDockWidget::changeEvent(event);
}

//  void QDockWidget::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QDockWidget10closeEventEP11QCloseEvent(
    QDockWidget *self,
    QCloseEvent *event) {
  static_cast<OwnQDockWidget *>(self)->OwnQDockWidget::closeEvent(event);
}

//  void QDockWidget::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QDockWidget10paintEventEP11QPaintEvent(
    QDockWidget *self,
    QPaintEvent *event) {
  static_cast<OwnQDockWidget *>(self)->OwnQDockWidget::paintEvent(event);
}

//  bool QDockWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QDockWidget5eventEP6QEvent(
    QDockWidget *self,
    QEvent *event) {
  return static_cast<OwnQDockWidget *>(self)->OwnQDockWidget::event(event);
}

//  void QDockWidget::initStyleOption(QStyleOptionDockWidget *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK11QDockWidget15initStyleOptionEP22QStyleOptionDockWidget(
    const QDockWidget *self,
    QStyleOptionDockWidget *option) {
  static_cast<const OwnQDockWidget *>(self)->OwnQDockWidget::initStyleOption(
      option);
}

//  QList<QDockWidget *>::QList()
extern "C" Q_DECL_EXPORT
QList<QDockWidget *> *ritual_list_make_QDockWidget_ptr() {
  return new QList<QDockWidget *>();
}

//  void QList<QDockWidget *>::append(const QDockWidget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDockWidget_ptr(
    QList<QDockWidget *> *self,
    QDockWidget *element) {
  self->append(element);
}

//  qsizetype QList<QDockWidget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDockWidget_ptr(
    const QList<QDockWidget *> *self) {
  return self->size();
}

//  const QDockWidget * &QList<QDockWidget *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDockWidget *ritual_list_at_QDockWidget_ptr(
    const QList<QDockWidget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QDockWidget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDockWidget_ptr(QList<QDockWidget *> *self) {
  delete self;
}

//  the QMetaType of QList<QDockWidget *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDockWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QDockWidget *>>());
}

//  the QMetaSequence of QList<QDockWidget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDockWidget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDockWidget *>>());
}

//  An address of a QDockWidget and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQDockWidget {
  QDockWidget *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQDockWidget &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QDockWidget() {
  return new QMetaType(QMetaType::fromType<CuteSaidQDockWidget>());
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)
