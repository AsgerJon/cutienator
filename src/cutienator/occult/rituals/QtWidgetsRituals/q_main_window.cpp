//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qmainwindow.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(mainwindow)
#if QT_CONFIG(mainwindow)
#include <QtWidgets/qmainwindow.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#if QT_CONFIG(dockwidget)
#include <QtWidgets/qdockwidget.h>
#endif
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QMainWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQMainWindow : QMainWindow {
  using QMainWindow::contextMenuEvent;
  using QMainWindow::event;
};

//  A QMainWindow that Python can take functions over in. Every QMainWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(mainwindow)
#if QT_CONFIG(menu)
typedef void * (*CuteQMainWindowCall0)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(mainwindow)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mainwindow)
typedef void (*CuteQMainWindowCall1)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(mainwindow)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mainwindow)
typedef bool (*CuteQMainWindowCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(mainwindow)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQMainWindowCall3)(const void *, int *);
typedef void (*CuteQMainWindowCall4)(const void *, bool, int *);
typedef const QSize * (*CuteQMainWindowCall5)(const void *, int *);
typedef const QSize * (*CuteQMainWindowCall6)(const void *, int *);
typedef int (*CuteQMainWindowCall7)(const void *, int, int *);
typedef bool (*CuteQMainWindowCall8)(const void *, int *);
typedef void * (*CuteQMainWindowCall9)(const void *, int *);
typedef void (*CuteQMainWindowCall10)(const void *, QMouseEvent *, int *);
typedef void (*CuteQMainWindowCall11)(const void *, QMouseEvent *, int *);
typedef void (*CuteQMainWindowCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQMainWindowCall13)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQMainWindowCall14)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQMainWindowCall15)(const void *, QKeyEvent *, int *);
typedef void (*CuteQMainWindowCall16)(const void *, QKeyEvent *, int *);
typedef void (*CuteQMainWindowCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQMainWindowCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQMainWindowCall19)(const void *, QEnterEvent *, int *);
typedef void (*CuteQMainWindowCall20)(const void *, QEvent *, int *);
typedef void (*CuteQMainWindowCall21)(const void *, QPaintEvent *, int *);
typedef void (*CuteQMainWindowCall22)(const void *, QMoveEvent *, int *);
typedef void (*CuteQMainWindowCall23)(const void *, QResizeEvent *, int *);
typedef void (*CuteQMainWindowCall24)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQMainWindowCall25)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQMainWindowCall26)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMainWindowCall27)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMainWindowCall28)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMainWindowCall29)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMainWindowCall30)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQMainWindowCall31)(const void *, QShowEvent *, int *);
typedef void (*CuteQMainWindowCall32)(const void *, QHideEvent *, int *);
typedef bool (*CuteQMainWindowCall33)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQMainWindowCall34)(const void *, QEvent *, int *);
typedef int (*CuteQMainWindowCall35)(const void *, int, int *);
typedef void (*CuteQMainWindowCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQMainWindowCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQMainWindowCall38)(const void *, int *);
typedef void (*CuteQMainWindowCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQMainWindowCall40)(const void *, int, int *);
typedef bool (*CuteQMainWindowCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMainWindowCall42)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMainWindowCall43)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMainWindowCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMainWindowCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMainWindowCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMainWindowCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMainWindow : public QMainWindow {
public:
  using QMainWindow::QMainWindow;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(mainwindow)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN11QMainWindow15createPopupMenuEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(mainwindow)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mainwindow)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(mainwindow)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mainwindow)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(mainwindow)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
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
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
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

#if QT_CONFIG(mainwindow)
#if QT_CONFIG(menu)
  //  QMenu *QMainWindow::createPopupMenu()
  QMenu *createPopupMenu() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMainWindowCall0 cuteCall = reinterpret_cast<CuteQMainWindowCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QMenu *>(cuteGiven);
    }
    return QMainWindow::createPopupMenu();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(mainwindow)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mainwindow)
  //  void QMainWindow::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMainWindowCall1 cuteCall = reinterpret_cast<CuteQMainWindowCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QMainWindow::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(mainwindow)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mainwindow)
  //  bool QMainWindow::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMainWindowCall2 cuteCall = reinterpret_cast<CuteQMainWindowCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMainWindow::event(event);
  }
#endif  // QT_CONFIG(mainwindow)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMainWindowCall3 cuteCall = reinterpret_cast<CuteQMainWindowCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMainWindowCall4 cuteCall = reinterpret_cast<CuteQMainWindowCall4>(taken[4]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMainWindowCall5 cuteCall = reinterpret_cast<CuteQMainWindowCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMainWindowCall6 cuteCall = reinterpret_cast<CuteQMainWindowCall6>(taken[6]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQMainWindowCall7 cuteCall = reinterpret_cast<CuteQMainWindowCall7>(taken[7]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQMainWindowCall8 cuteCall = reinterpret_cast<CuteQMainWindowCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQMainWindowCall9 cuteCall = reinterpret_cast<CuteQMainWindowCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQMainWindowCall10 cuteCall = reinterpret_cast<CuteQMainWindowCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQMainWindowCall11 cuteCall = reinterpret_cast<CuteQMainWindowCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQMainWindowCall12 cuteCall = reinterpret_cast<CuteQMainWindowCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQMainWindowCall13 cuteCall = reinterpret_cast<CuteQMainWindowCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQMainWindowCall14 cuteCall = reinterpret_cast<CuteQMainWindowCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQMainWindowCall15 cuteCall = reinterpret_cast<CuteQMainWindowCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQMainWindowCall16 cuteCall = reinterpret_cast<CuteQMainWindowCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQMainWindowCall17 cuteCall = reinterpret_cast<CuteQMainWindowCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQMainWindowCall18 cuteCall = reinterpret_cast<CuteQMainWindowCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQMainWindowCall19 cuteCall = reinterpret_cast<CuteQMainWindowCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQMainWindowCall20 cuteCall = reinterpret_cast<CuteQMainWindowCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQMainWindowCall21 cuteCall = reinterpret_cast<CuteQMainWindowCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQMainWindowCall22 cuteCall = reinterpret_cast<CuteQMainWindowCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQMainWindowCall23 cuteCall = reinterpret_cast<CuteQMainWindowCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQMainWindowCall24 cuteCall = reinterpret_cast<CuteQMainWindowCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQMainWindowCall25 cuteCall = reinterpret_cast<CuteQMainWindowCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQMainWindowCall26 cuteCall = reinterpret_cast<CuteQMainWindowCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQMainWindowCall27 cuteCall = reinterpret_cast<CuteQMainWindowCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQMainWindowCall28 cuteCall = reinterpret_cast<CuteQMainWindowCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQMainWindowCall29 cuteCall = reinterpret_cast<CuteQMainWindowCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQMainWindowCall30 cuteCall = reinterpret_cast<CuteQMainWindowCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQMainWindowCall31 cuteCall = reinterpret_cast<CuteQMainWindowCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQMainWindowCall32 cuteCall = reinterpret_cast<CuteQMainWindowCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQMainWindowCall33 cuteCall = reinterpret_cast<CuteQMainWindowCall33>(taken[33]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQMainWindowCall34 cuteCall = reinterpret_cast<CuteQMainWindowCall34>(taken[34]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQMainWindowCall35 cuteCall = reinterpret_cast<CuteQMainWindowCall35>(taken[35]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQMainWindowCall36 cuteCall = reinterpret_cast<CuteQMainWindowCall36>(taken[36]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQMainWindowCall37 cuteCall = reinterpret_cast<CuteQMainWindowCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQMainWindowCall38 cuteCall = reinterpret_cast<CuteQMainWindowCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQMainWindowCall39 cuteCall = reinterpret_cast<CuteQMainWindowCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQMainWindowCall40 cuteCall = reinterpret_cast<CuteQMainWindowCall40>(taken[40]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQMainWindowCall41 cuteCall = reinterpret_cast<CuteQMainWindowCall41>(taken[41]);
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
      CuteQMainWindowCall42 cuteCall = reinterpret_cast<CuteQMainWindowCall42>(taken[42]);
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
      CuteQMainWindowCall43 cuteCall = reinterpret_cast<CuteQMainWindowCall43>(taken[43]);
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
      CuteQMainWindowCall44 cuteCall = reinterpret_cast<CuteQMainWindowCall44>(taken[44]);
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
      CuteQMainWindowCall45 cuteCall = reinterpret_cast<CuteQMainWindowCall45>(taken[45]);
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
      CuteQMainWindowCall46 cuteCall = reinterpret_cast<CuteQMainWindowCall46>(taken[46]);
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
      CuteQMainWindowCall47 cuteCall = reinterpret_cast<CuteQMainWindowCall47>(taken[47]);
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
    return cuteClassMeta ? cuteClassMeta : QMainWindow::metaObject();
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
    return QMainWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMainWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QMainWindow10metaObjectEv(
    const QMainWindow *self) {
  return self->metaObject();
}

//  void *QMainWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QMainWindow11qt_metacastEPKc(
    QMainWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMainWindow::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QMainWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QMainWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMainWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QMainWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMainWindow::tr(s, c, n));
}

//  QMainWindow::QMainWindow(QWidget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QMainWindow *ritual_ZN11QMainWindowC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new CuteQMainWindow(parent, QFlags<Qt::WindowType>::fromInt(flags));
}

//  QMainWindow::~QMainWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindowD1Ev(QMainWindow *self) {
  delete self;
}

//  QSize QMainWindow::iconSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK11QMainWindow8iconSizeEv(const QMainWindow *self) {
  return new QSize(self->iconSize());
}

//  void QMainWindow::setIconSize(const QSize &iconSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow11setIconSizeERK5QSize(
    QMainWindow *self,
    const QSize *iconSize) {
  self->setIconSize(*iconSize);
}

//  Qt::ToolButtonStyle QMainWindow::toolButtonStyle() const
extern "C" Q_DECL_EXPORT
Qt::ToolButtonStyle ritual_ZNK11QMainWindow15toolButtonStyleEv(
    const QMainWindow *self) {
  return self->toolButtonStyle();
}

//  void QMainWindow::setToolButtonStyle(Qt::ToolButtonStyle toolButtonStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow18setToolButtonStyleEN2Qt15ToolButtonStyleE(
    QMainWindow *self,
    Qt::ToolButtonStyle toolButtonStyle) {
  self->setToolButtonStyle(toolButtonStyle);
}

#if QT_CONFIG(dockwidget)
//  bool QMainWindow::isAnimated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMainWindow10isAnimatedEv(const QMainWindow *self) {
  return self->isAnimated();
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  bool QMainWindow::isDockNestingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMainWindow20isDockNestingEnabledEv(
    const QMainWindow *self) {
  return self->isDockNestingEnabled();
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(tabbar)
//  bool QMainWindow::documentMode() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMainWindow12documentModeEv(const QMainWindow *self) {
  return self->documentMode();
}
#endif  // QT_CONFIG(tabbar)

#if QT_CONFIG(tabbar)
//  void QMainWindow::setDocumentMode(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow15setDocumentModeEb(
    QMainWindow *self,
    bool enabled) {
  self->setDocumentMode(enabled);
}
#endif  // QT_CONFIG(tabbar)

#if QT_CONFIG(tabwidget)
//  QTabWidget::TabShape QMainWindow::tabShape() const
extern "C" Q_DECL_EXPORT
QTabWidget::TabShape ritual_ZNK11QMainWindow8tabShapeEv(
    const QMainWindow *self) {
  return self->tabShape();
}
#endif  // QT_CONFIG(tabwidget)

#if QT_CONFIG(tabwidget)
//  void QMainWindow::setTabShape(QTabWidget::TabShape tabShape)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow11setTabShapeEN10QTabWidget8TabShapeE(
    QMainWindow *self,
    QTabWidget::TabShape tabShape) {
  self->setTabShape(tabShape);
}
#endif  // QT_CONFIG(tabwidget)

#if QT_CONFIG(tabwidget)
//  QTabWidget::TabPosition QMainWindow::tabPosition(Qt::DockWidgetArea area)
//      const
extern "C" Q_DECL_EXPORT
QTabWidget::TabPosition ritual_ZNK11QMainWindow11tabPositionEN2Qt14DockWidgetAreaE(
    const QMainWindow *self,
    Qt::DockWidgetArea area) {
  return self->tabPosition(area);
}
#endif  // QT_CONFIG(tabwidget)

#if QT_CONFIG(tabwidget)
//  void QMainWindow::setTabPosition(Qt::DockWidgetAreas areas,
//      QTabWidget::TabPosition tabPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow14setTabPositionE6QFlagsIN2Qt14DockWidgetAreaEEN10QTabWidget11TabPositionE(
    QMainWindow *self,
    int areas,
    QTabWidget::TabPosition tabPosition) {
  self->setTabPosition(
      QFlags<Qt::DockWidgetArea>::fromInt(areas),
      tabPosition);
}
#endif  // QT_CONFIG(tabwidget)

//  void QMainWindow::setDockOptions(DockOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow14setDockOptionsE6QFlagsINS_10DockOptionEE(
    QMainWindow *self,
    int options) {
  self->setDockOptions(QFlags<QMainWindow::DockOption>::fromInt(options));
}

//  DockOptions QMainWindow::dockOptions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMainWindow11dockOptionsEv(const QMainWindow *self) {
  return static_cast<int>(self->dockOptions().toInt());
}

//  bool QMainWindow::isSeparator(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMainWindow11isSeparatorERK6QPoint(
    const QMainWindow *self,
    const QPoint *pos) {
  return self->isSeparator(*pos);
}

#if QT_CONFIG(menubar)
//  QMenuBar *QMainWindow::menuBar() const
extern "C" Q_DECL_EXPORT
QMenuBar *ritual_ZNK11QMainWindow7menuBarEv(const QMainWindow *self) {
  return self->menuBar();
}
#endif  // QT_CONFIG(menubar)

#if QT_CONFIG(menubar)
//  void QMainWindow::setMenuBar(QMenuBar *menubar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow10setMenuBarEP8QMenuBar(
    QMainWindow *self,
    QMenuBar *menubar) {
  self->setMenuBar(menubar);
}
#endif  // QT_CONFIG(menubar)

#if QT_CONFIG(menubar)
//  QWidget *QMainWindow::menuWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK11QMainWindow10menuWidgetEv(const QMainWindow *self) {
  return self->menuWidget();
}
#endif  // QT_CONFIG(menubar)

#if QT_CONFIG(menubar)
//  void QMainWindow::setMenuWidget(QWidget *menubar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow13setMenuWidgetEP7QWidget(
    QMainWindow *self,
    QWidget *menubar) {
  self->setMenuWidget(menubar);
}
#endif  // QT_CONFIG(menubar)

#if QT_CONFIG(statusbar)
//  QStatusBar *QMainWindow::statusBar() const
extern "C" Q_DECL_EXPORT
QStatusBar *ritual_ZNK11QMainWindow9statusBarEv(const QMainWindow *self) {
  return self->statusBar();
}
#endif  // QT_CONFIG(statusbar)

#if QT_CONFIG(statusbar)
//  void QMainWindow::setStatusBar(QStatusBar *statusbar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow12setStatusBarEP10QStatusBar(
    QMainWindow *self,
    QStatusBar *statusbar) {
  self->setStatusBar(statusbar);
}
#endif  // QT_CONFIG(statusbar)

//  QWidget *QMainWindow::centralWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK11QMainWindow13centralWidgetEv(const QMainWindow *self) {
  return self->centralWidget();
}

//  void QMainWindow::setCentralWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow16setCentralWidgetEP7QWidget(
    QMainWindow *self,
    QWidget *widget) {
  self->setCentralWidget(widget);
}

//  QWidget *QMainWindow::takeCentralWidget()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN11QMainWindow17takeCentralWidgetEv(QMainWindow *self) {
  return self->takeCentralWidget();
}

#if QT_CONFIG(dockwidget)
//  void QMainWindow::setCorner(Qt::Corner corner, Qt::DockWidgetArea area)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow9setCornerEN2Qt6CornerENS0_14DockWidgetAreaE(
    QMainWindow *self,
    Qt::Corner corner,
    Qt::DockWidgetArea area) {
  self->setCorner(corner, area);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  Qt::DockWidgetArea QMainWindow::corner(Qt::Corner corner) const
extern "C" Q_DECL_EXPORT
Qt::DockWidgetArea ritual_ZNK11QMainWindow6cornerEN2Qt6CornerE(
    const QMainWindow *self,
    Qt::Corner corner) {
  return self->corner(corner);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(toolbar)
//  void QMainWindow::addToolBarBreak(Qt::ToolBarArea area)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow15addToolBarBreakEN2Qt11ToolBarAreaE(
    QMainWindow *self,
    Qt::ToolBarArea area) {
  self->addToolBarBreak(area);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  void QMainWindow::insertToolBarBreak(QToolBar *before)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow18insertToolBarBreakEP8QToolBar(
    QMainWindow *self,
    QToolBar *before) {
  self->insertToolBarBreak(before);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  void QMainWindow::addToolBar(Qt::ToolBarArea area, QToolBar *toolbar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow10addToolBarEN2Qt11ToolBarAreaEP8QToolBar(
    QMainWindow *self,
    Qt::ToolBarArea area,
    QToolBar *toolbar) {
  self->addToolBar(area, toolbar);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  void QMainWindow::addToolBar(QToolBar *toolbar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow10addToolBarEP8QToolBar(
    QMainWindow *self,
    QToolBar *toolbar) {
  self->addToolBar(toolbar);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  QToolBar *QMainWindow::addToolBar(const QString &title)
extern "C" Q_DECL_EXPORT
QToolBar *ritual_ZN11QMainWindow10addToolBarERK7QString(
    QMainWindow *self,
    const QString *title) {
  return self->addToolBar(*title);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  void QMainWindow::insertToolBar(QToolBar *before, QToolBar *toolbar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow13insertToolBarEP8QToolBarS1_(
    QMainWindow *self,
    QToolBar *before,
    QToolBar *toolbar) {
  self->insertToolBar(before, toolbar);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  void QMainWindow::removeToolBar(QToolBar *toolbar)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow13removeToolBarEP8QToolBar(
    QMainWindow *self,
    QToolBar *toolbar) {
  self->removeToolBar(toolbar);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  void QMainWindow::removeToolBarBreak(QToolBar *before)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow18removeToolBarBreakEP8QToolBar(
    QMainWindow *self,
    QToolBar *before) {
  self->removeToolBarBreak(before);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  bool QMainWindow::unifiedTitleAndToolBarOnMac() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMainWindow27unifiedTitleAndToolBarOnMacEv(
    const QMainWindow *self) {
  return self->unifiedTitleAndToolBarOnMac();
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  Qt::ToolBarArea QMainWindow::toolBarArea(const QToolBar *toolbar) const
extern "C" Q_DECL_EXPORT
Qt::ToolBarArea ritual_ZNK11QMainWindow11toolBarAreaEPK8QToolBar(
    const QMainWindow *self,
    const QToolBar *toolbar) {
  return self->toolBarArea(toolbar);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
//  bool QMainWindow::toolBarBreak(QToolBar *toolbar) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMainWindow12toolBarBreakEP8QToolBar(
    const QMainWindow *self,
    QToolBar *toolbar) {
  return self->toolBarBreak(toolbar);
}
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::addDockWidget(Qt::DockWidgetArea area, QDockWidget
//      *dockwidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow13addDockWidgetEN2Qt14DockWidgetAreaEP11QDockWidget(
    QMainWindow *self,
    Qt::DockWidgetArea area,
    QDockWidget *dockwidget) {
  self->addDockWidget(area, dockwidget);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::addDockWidget(Qt::DockWidgetArea area, QDockWidget
//      *dockwidget, Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow13addDockWidgetEN2Qt14DockWidgetAreaEP11QDockWidgetNS0_11OrientationE(
    QMainWindow *self,
    Qt::DockWidgetArea area,
    QDockWidget *dockwidget,
    Qt::Orientation orientation) {
  self->addDockWidget(area, dockwidget, orientation);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::splitDockWidget(QDockWidget *after, QDockWidget
//      *dockwidget, Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow15splitDockWidgetEP11QDockWidgetS1_N2Qt11OrientationE(
    QMainWindow *self,
    QDockWidget *after,
    QDockWidget *dockwidget,
    Qt::Orientation orientation) {
  self->splitDockWidget(after, dockwidget, orientation);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(tabbar)
//  void QMainWindow::tabifyDockWidget(QDockWidget *first, QDockWidget
//      *second)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow16tabifyDockWidgetEP11QDockWidgetS1_(
    QMainWindow *self,
    QDockWidget *first,
    QDockWidget *second) {
  self->tabifyDockWidget(first, second);
}
#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(tabbar)
//  QList<QDockWidget *> QMainWindow::tabifiedDockWidgets(QDockWidget
//      *dockwidget) const
extern "C" Q_DECL_EXPORT
QList<QDockWidget *> *ritual_ZNK11QMainWindow19tabifiedDockWidgetsEP11QDockWidget(
    const QMainWindow *self,
    QDockWidget *dockwidget) {
  return new QList<QDockWidget *>(self->tabifiedDockWidgets(dockwidget));
}
#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::removeDockWidget(QDockWidget *dockwidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow16removeDockWidgetEP11QDockWidget(
    QMainWindow *self,
    QDockWidget *dockwidget) {
  self->removeDockWidget(dockwidget);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  bool QMainWindow::restoreDockWidget(QDockWidget *dockwidget)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMainWindow17restoreDockWidgetEP11QDockWidget(
    QMainWindow *self,
    QDockWidget *dockwidget) {
  return self->restoreDockWidget(dockwidget);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  Qt::DockWidgetArea QMainWindow::dockWidgetArea(QDockWidget *dockwidget)
//      const
extern "C" Q_DECL_EXPORT
Qt::DockWidgetArea ritual_ZNK11QMainWindow14dockWidgetAreaEP11QDockWidget(
    const QMainWindow *self,
    QDockWidget *dockwidget) {
  return self->dockWidgetArea(dockwidget);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::resizeDocks(const QList<QDockWidget *> &docks, const
//      QList<int> &sizes, Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow11resizeDocksERK5QListIP11QDockWidgetERKS0_IiEN2Qt11OrientationE(
    QMainWindow *self,
    const QList<QDockWidget *> *docks,
    const QList<int> *sizes,
    Qt::Orientation orientation) {
  self->resizeDocks(*docks, *sizes, orientation);
}
#endif  // QT_CONFIG(dockwidget)

//  QByteArray QMainWindow::saveState(int version) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QMainWindow9saveStateEi(
    const QMainWindow *self,
    int version) {
  return new QByteArray(self->saveState(version));
}

//  bool QMainWindow::restoreState(const QByteArray &state, int version)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMainWindow12restoreStateERK10QByteArrayi(
    QMainWindow *self,
    const QByteArray *state,
    int version) {
  return self->restoreState(*state, version);
}

#if QT_CONFIG(menu)
//  QMenu *QMainWindow::createPopupMenu()
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN11QMainWindow15createPopupMenuEv(QMainWindow *self) {
  return self->createPopupMenu();
}
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::setAnimated(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow11setAnimatedEb(QMainWindow *self, bool enabled) {
  self->setAnimated(enabled);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(dockwidget)
//  void QMainWindow::setDockNestingEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow21setDockNestingEnabledEb(
    QMainWindow *self,
    bool enabled) {
  self->setDockNestingEnabled(enabled);
}
#endif  // QT_CONFIG(dockwidget)

#if QT_CONFIG(toolbar)
//  void QMainWindow::setUnifiedTitleAndToolBarOnMac(bool set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow30setUnifiedTitleAndToolBarOnMacEb(
    QMainWindow *self,
    bool set) {
  self->setUnifiedTitleAndToolBarOnMac(set);
}
#endif  // QT_CONFIG(toolbar)

//  void QMainWindow::iconSizeChanged(const QSize &iconSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow15iconSizeChangedERK5QSize(
    QMainWindow *self,
    const QSize *iconSize) {
  self->iconSizeChanged(*iconSize);
}

//  void QMainWindow::toolButtonStyleChanged(Qt::ToolButtonStyle
//      toolButtonStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow22toolButtonStyleChangedEN2Qt15ToolButtonStyleE(
    QMainWindow *self,
    Qt::ToolButtonStyle toolButtonStyle) {
  self->toolButtonStyleChanged(toolButtonStyle);
}

#if QT_CONFIG(dockwidget)
//  void QMainWindow::tabifiedDockWidgetActivated(QDockWidget *dockWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow27tabifiedDockWidgetActivatedEP11QDockWidget(
    QMainWindow *self,
    QDockWidget *dockWidget) {
  self->tabifiedDockWidgetActivated(dockWidget);
}
#endif  // QT_CONFIG(dockwidget)

#if !defined(QT_NO_CONTEXTMENU)
//  void QMainWindow::contextMenuEvent(QContextMenuEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMainWindow16contextMenuEventEP17QContextMenuEvent(
    QMainWindow *self,
    QContextMenuEvent *event) {
  self->contextMenuEvent(event);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  bool QMainWindow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMainWindow5eventEP6QEvent(
    QMainWindow *self,
    QEvent *event) {
  return self->event(event);
}

//  QMainWindowPrivate *QMainWindow::d_func()
extern "C" Q_DECL_EXPORT
QMainWindowPrivate *ritual_ZN11QMainWindow6d_funcEv(QMainWindow *self) {
  return self->d_func();
}

//  const QMainWindowPrivate *QMainWindow::d_func() const
extern "C" Q_DECL_EXPORT
const QMainWindowPrivate *ritual_ZNK11QMainWindow6d_funcEv(
    const QMainWindow *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQMainWindow, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMainWindow(
    QMainWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMainWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QMainWindow, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMainWindow() {
  return &QMainWindow::staticMetaObject;
}

#if QT_CONFIG(menu)
//  QMenu *QMainWindow::createPopupMenu()
extern "C" Q_DECL_EXPORT
QMenu *ritual_own_ZN11QMainWindow15createPopupMenuEv(QMainWindow *self) {
  return self->QMainWindow::createPopupMenu();
}
#endif  // QT_CONFIG(menu)

#if !defined(QT_NO_CONTEXTMENU)
//  void QMainWindow::contextMenuEvent(QContextMenuEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QMainWindow16contextMenuEventEP17QContextMenuEvent(
    QMainWindow *self,
    QContextMenuEvent *event) {
  static_cast<OwnQMainWindow *>(self)->OwnQMainWindow::contextMenuEvent(
      event);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  bool QMainWindow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QMainWindow5eventEP6QEvent(
    QMainWindow *self,
    QEvent *event) {
  return static_cast<OwnQMainWindow *>(self)->OwnQMainWindow::event(event);
}

#endif  // QT_CONFIG(mainwindow)
#endif  // QT_CONFIG(mainwindow)
