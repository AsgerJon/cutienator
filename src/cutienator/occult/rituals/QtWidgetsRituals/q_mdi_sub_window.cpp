//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qmdisubwindow.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/qmdisubwindow.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QMdiSubWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQMdiSubWindow : QMdiSubWindow {
  using QMdiSubWindow::eventFilter;
  using QMdiSubWindow::event;
  using QMdiSubWindow::showEvent;
  using QMdiSubWindow::hideEvent;
  using QMdiSubWindow::changeEvent;
  using QMdiSubWindow::closeEvent;
  using QMdiSubWindow::leaveEvent;
  using QMdiSubWindow::resizeEvent;
  using QMdiSubWindow::timerEvent;
  using QMdiSubWindow::moveEvent;
  using QMdiSubWindow::paintEvent;
  using QMdiSubWindow::mousePressEvent;
  using QMdiSubWindow::mouseDoubleClickEvent;
  using QMdiSubWindow::mouseReleaseEvent;
  using QMdiSubWindow::mouseMoveEvent;
  using QMdiSubWindow::keyPressEvent;
  using QMdiSubWindow::contextMenuEvent;
  using QMdiSubWindow::focusInEvent;
  using QMdiSubWindow::focusOutEvent;
  using QMdiSubWindow::childEvent;
};

//  A QMdiSubWindow that Python can take functions over in. Every QMdiSubWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(mdiarea)
typedef const QSize * (*CuteQMdiSubWindowCall0)(const void *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef const QSize * (*CuteQMdiSubWindowCall1)(const void *, int *);
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
typedef bool (*CuteQMdiSubWindowCall2)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
typedef bool (*CuteQMdiSubWindowCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall4)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall5)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall6)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall7)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall8)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall9)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall10)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall11)(const void *, QMoveEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall12)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall13)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall14)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall15)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall16)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall17)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall18)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall19)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall20)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdiSubWindowCall21)(const void *, QChildEvent *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQMdiSubWindowCall22)(const void *, int *);
typedef void (*CuteQMdiSubWindowCall23)(const void *, bool, int *);
typedef int (*CuteQMdiSubWindowCall24)(const void *, int, int *);
typedef bool (*CuteQMdiSubWindowCall25)(const void *, int *);
typedef void * (*CuteQMdiSubWindowCall26)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQMdiSubWindowCall27)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQMdiSubWindowCall28)(const void *, QKeyEvent *, int *);
typedef void (*CuteQMdiSubWindowCall29)(const void *, QEnterEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQMdiSubWindowCall30)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQMdiSubWindowCall31)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMdiSubWindowCall32)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMdiSubWindowCall33)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMdiSubWindowCall34)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMdiSubWindowCall35)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQMdiSubWindowCall36)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQMdiSubWindowCall37)(const void *, int, int *);
typedef void (*CuteQMdiSubWindowCall38)(const void *, QPainter *, int *);
typedef void * (*CuteQMdiSubWindowCall39)(const void *, QPoint *, int *);
typedef void * (*CuteQMdiSubWindowCall40)(const void *, int *);
typedef void (*CuteQMdiSubWindowCall41)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQMdiSubWindowCall42)(const void *, int, int *);
typedef bool (*CuteQMdiSubWindowCall43)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMdiSubWindowCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMdiSubWindowCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMdiSubWindowCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMdiSubWindow : public QMdiSubWindow {
public:
  using QMdiSubWindow::QMdiSubWindow;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[26] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[29] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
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

#if QT_CONFIG(mdiarea)
  //  QSize QMdiSubWindow::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall0 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMdiSubWindow::sizeHint();
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  QSize QMdiSubWindow::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall1 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMdiSubWindow::minimumSizeHint();
  }
#endif  // QT_CONFIG(mdiarea)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
  //  bool QMdiSubWindow::eventFilter(QObject *object, QEvent *event)
  bool eventFilter(QObject *object, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall2 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, object, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMdiSubWindow::eventFilter(object, event);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
  //  bool QMdiSubWindow::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall3 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMdiSubWindow::event(event);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::showEvent(QShowEvent *showEvent)
  void showEvent(QShowEvent *showEvent) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall4 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall4>(taken[4]);
      cuteCall(this, showEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::showEvent(showEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::hideEvent(QHideEvent *hideEvent)
  void hideEvent(QHideEvent *hideEvent) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall5 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall5>(taken[5]);
      cuteCall(this, hideEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::hideEvent(hideEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::changeEvent(QEvent *changeEvent)
  void changeEvent(QEvent *changeEvent) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall6 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall6>(taken[6]);
      cuteCall(this, changeEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::changeEvent(changeEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::closeEvent(QCloseEvent *closeEvent)
  void closeEvent(QCloseEvent *closeEvent) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall7 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall7>(taken[7]);
      cuteCall(this, closeEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::closeEvent(closeEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::leaveEvent(QEvent *leaveEvent)
  void leaveEvent(QEvent *leaveEvent) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall8 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall8>(taken[8]);
      cuteCall(this, leaveEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::leaveEvent(leaveEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::resizeEvent(QResizeEvent *resizeEvent)
  void resizeEvent(QResizeEvent *resizeEvent) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall9 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall9>(taken[9]);
      cuteCall(this, resizeEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::resizeEvent(resizeEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::timerEvent(QTimerEvent *timerEvent)
  void timerEvent(QTimerEvent *timerEvent) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall10 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall10>(taken[10]);
      cuteCall(this, timerEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::timerEvent(timerEvent);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::moveEvent(QMoveEvent *moveEvent)
  void moveEvent(QMoveEvent *moveEvent) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall11 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall11>(taken[11]);
      cuteCall(this, moveEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::moveEvent(moveEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::paintEvent(QPaintEvent *paintEvent)
  void paintEvent(QPaintEvent *paintEvent) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall12 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall12>(taken[12]);
      cuteCall(this, paintEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::paintEvent(paintEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::mousePressEvent(QMouseEvent *mouseEvent)
  void mousePressEvent(QMouseEvent *mouseEvent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall13 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall13>(taken[13]);
      cuteCall(this, mouseEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::mousePressEvent(mouseEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::mouseDoubleClickEvent(QMouseEvent *mouseEvent)
  void mouseDoubleClickEvent(QMouseEvent *mouseEvent) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall14 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall14>(taken[14]);
      cuteCall(this, mouseEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::mouseDoubleClickEvent(mouseEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::mouseReleaseEvent(QMouseEvent *mouseEvent)
  void mouseReleaseEvent(QMouseEvent *mouseEvent) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall15 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall15>(taken[15]);
      cuteCall(this, mouseEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::mouseReleaseEvent(mouseEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::mouseMoveEvent(QMouseEvent *mouseEvent)
  void mouseMoveEvent(QMouseEvent *mouseEvent) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall16 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall16>(taken[16]);
      cuteCall(this, mouseEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::mouseMoveEvent(mouseEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::keyPressEvent(QKeyEvent *keyEvent)
  void keyPressEvent(QKeyEvent *keyEvent) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall17 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall17>(taken[17]);
      cuteCall(this, keyEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::keyPressEvent(keyEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::contextMenuEvent(QContextMenuEvent
  //      *contextMenuEvent)
  void contextMenuEvent(QContextMenuEvent *contextMenuEvent) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall18 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall18>(taken[18]);
      cuteCall(this, contextMenuEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::contextMenuEvent(contextMenuEvent);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::focusInEvent(QFocusEvent *focusInEvent)
  void focusInEvent(QFocusEvent *focusInEvent) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall19 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall19>(taken[19]);
      cuteCall(this, focusInEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::focusInEvent(focusInEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::focusOutEvent(QFocusEvent *focusOutEvent)
  void focusOutEvent(QFocusEvent *focusOutEvent) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall20 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall20>(taken[20]);
      cuteCall(this, focusOutEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::focusOutEvent(focusOutEvent);
  }
#endif  // QT_CONFIG(mdiarea)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(mdiarea)
  //  void QMdiSubWindow::childEvent(QChildEvent *childEvent)
  void childEvent(QChildEvent *childEvent) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall21 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall21>(taken[21]);
      cuteCall(this, childEvent, &cuteHandled);
      if (cuteHandled) return;
    }
    QMdiSubWindow::childEvent(childEvent);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall22 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall22>(taken[22]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall23 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall23>(taken[23]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall24 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall24>(taken[24]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall25 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall26 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall26>(taken[26]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall27 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall28 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall29 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall30 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall31 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall32 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall33 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall34 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall35 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall36 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall37 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall37>(taken[37]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall38 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall38>(taken[38]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall39 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall40 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall41 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall41>(taken[41]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall42 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall43 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQMdiSubWindowCall44 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall44>(taken[44]);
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
      CuteQMdiSubWindowCall45 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall45>(taken[45]);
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
      CuteQMdiSubWindowCall46 cuteCall = reinterpret_cast<CuteQMdiSubWindowCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : QMdiSubWindow::metaObject();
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
    return QMdiSubWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMdiSubWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QMdiSubWindow10metaObjectEv(
    const QMdiSubWindow *self) {
  return self->metaObject();
}

//  void *QMdiSubWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QMdiSubWindow11qt_metacastEPKc(
    QMdiSubWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMdiSubWindow::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QMdiSubWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QMdiSubWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMdiSubWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QMdiSubWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMdiSubWindow::tr(s, c, n));
}

//  QMdiSubWindow::QMdiSubWindow(QWidget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QMdiSubWindow *ritual_ZN13QMdiSubWindowC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new CuteQMdiSubWindow(
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  QMdiSubWindow::~QMdiSubWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindowD1Ev(QMdiSubWindow *self) {
  delete self;
}

//  QSize QMdiSubWindow::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QMdiSubWindow8sizeHintEv(const QMdiSubWindow *self) {
  return new QSize(self->sizeHint());
}

//  QSize QMdiSubWindow::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QMdiSubWindow15minimumSizeHintEv(
    const QMdiSubWindow *self) {
  return new QSize(self->minimumSizeHint());
}

//  void QMdiSubWindow::setWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow9setWidgetEP7QWidget(
    QMdiSubWindow *self,
    QWidget *widget) {
  self->setWidget(widget);
}

//  QWidget *QMdiSubWindow::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK13QMdiSubWindow6widgetEv(const QMdiSubWindow *self) {
  return self->widget();
}

//  QWidget *QMdiSubWindow::maximizedButtonsWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK13QMdiSubWindow22maximizedButtonsWidgetEv(
    const QMdiSubWindow *self) {
  return self->maximizedButtonsWidget();
}

//  QWidget *QMdiSubWindow::maximizedSystemMenuIconWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK13QMdiSubWindow29maximizedSystemMenuIconWidgetEv(
    const QMdiSubWindow *self) {
  return self->maximizedSystemMenuIconWidget();
}

//  bool QMdiSubWindow::isShaded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QMdiSubWindow8isShadedEv(const QMdiSubWindow *self) {
  return self->isShaded();
}

//  void QMdiSubWindow::setOption(SubWindowOption option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow9setOptionENS_15SubWindowOptionEb(
    QMdiSubWindow *self,
    QMdiSubWindow::SubWindowOption option,
    bool on) {
  self->setOption(option, on);
}

//  bool QMdiSubWindow::testOption(SubWindowOption a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QMdiSubWindow10testOptionENS_15SubWindowOptionE(
    const QMdiSubWindow *self,
    QMdiSubWindow::SubWindowOption a0) {
  return self->testOption(a0);
}

//  void QMdiSubWindow::setKeyboardSingleStep(int step)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow21setKeyboardSingleStepEi(
    QMdiSubWindow *self,
    int step) {
  self->setKeyboardSingleStep(step);
}

//  int QMdiSubWindow::keyboardSingleStep() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QMdiSubWindow18keyboardSingleStepEv(
    const QMdiSubWindow *self) {
  return self->keyboardSingleStep();
}

//  void QMdiSubWindow::setKeyboardPageStep(int step)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow19setKeyboardPageStepEi(
    QMdiSubWindow *self,
    int step) {
  self->setKeyboardPageStep(step);
}

//  int QMdiSubWindow::keyboardPageStep() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QMdiSubWindow16keyboardPageStepEv(
    const QMdiSubWindow *self) {
  return self->keyboardPageStep();
}

#if QT_CONFIG(menu)
//  void QMdiSubWindow::setSystemMenu(QMenu *systemMenu)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow13setSystemMenuEP5QMenu(
    QMdiSubWindow *self,
    QMenu *systemMenu) {
  self->setSystemMenu(systemMenu);
}
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
//  QMenu *QMdiSubWindow::systemMenu() const
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZNK13QMdiSubWindow10systemMenuEv(const QMdiSubWindow *self) {
  return self->systemMenu();
}
#endif  // QT_CONFIG(menu)

//  QMdiArea *QMdiSubWindow::mdiArea() const
extern "C" Q_DECL_EXPORT
QMdiArea *ritual_ZNK13QMdiSubWindow7mdiAreaEv(const QMdiSubWindow *self) {
  return self->mdiArea();
}

//  void QMdiSubWindow::windowStateChanged(Qt::WindowStates oldState,
//      Qt::WindowStates newState)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow18windowStateChangedE6QFlagsIN2Qt11WindowStateEES3_(
    QMdiSubWindow *self,
    int oldState,
    int newState) {
  self->windowStateChanged(
      QFlags<Qt::WindowState>::fromInt(oldState),
      QFlags<Qt::WindowState>::fromInt(newState));
}

//  void QMdiSubWindow::aboutToActivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow15aboutToActivateEv(QMdiSubWindow *self) {
  self->aboutToActivate();
}

#if QT_CONFIG(menu)
//  void QMdiSubWindow::showSystemMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow14showSystemMenuEv(QMdiSubWindow *self) {
  self->showSystemMenu();
}
#endif  // QT_CONFIG(menu)

//  void QMdiSubWindow::showShaded()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow10showShadedEv(QMdiSubWindow *self) {
  self->showShaded();
}

//  bool QMdiSubWindow::eventFilter(QObject *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QMdiSubWindow11eventFilterEP7QObjectP6QEvent(
    QMdiSubWindow *self,
    QObject *object,
    QEvent *event) {
  return self->eventFilter(object, event);
}

//  bool QMdiSubWindow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QMdiSubWindow5eventEP6QEvent(
    QMdiSubWindow *self,
    QEvent *event) {
  return self->event(event);
}

//  void QMdiSubWindow::showEvent(QShowEvent *showEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow9showEventEP10QShowEvent(
    QMdiSubWindow *self,
    QShowEvent *showEvent) {
  self->showEvent(showEvent);
}

//  void QMdiSubWindow::hideEvent(QHideEvent *hideEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow9hideEventEP10QHideEvent(
    QMdiSubWindow *self,
    QHideEvent *hideEvent) {
  self->hideEvent(hideEvent);
}

//  void QMdiSubWindow::changeEvent(QEvent *changeEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow11changeEventEP6QEvent(
    QMdiSubWindow *self,
    QEvent *changeEvent) {
  self->changeEvent(changeEvent);
}

//  void QMdiSubWindow::closeEvent(QCloseEvent *closeEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow10closeEventEP11QCloseEvent(
    QMdiSubWindow *self,
    QCloseEvent *closeEvent) {
  self->closeEvent(closeEvent);
}

//  void QMdiSubWindow::leaveEvent(QEvent *leaveEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow10leaveEventEP6QEvent(
    QMdiSubWindow *self,
    QEvent *leaveEvent) {
  self->leaveEvent(leaveEvent);
}

//  void QMdiSubWindow::resizeEvent(QResizeEvent *resizeEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow11resizeEventEP12QResizeEvent(
    QMdiSubWindow *self,
    QResizeEvent *resizeEvent) {
  self->resizeEvent(resizeEvent);
}

//  void QMdiSubWindow::timerEvent(QTimerEvent *timerEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow10timerEventEP11QTimerEvent(
    QMdiSubWindow *self,
    QTimerEvent *timerEvent) {
  self->timerEvent(timerEvent);
}

//  void QMdiSubWindow::moveEvent(QMoveEvent *moveEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow9moveEventEP10QMoveEvent(
    QMdiSubWindow *self,
    QMoveEvent *moveEvent) {
  self->moveEvent(moveEvent);
}

//  void QMdiSubWindow::paintEvent(QPaintEvent *paintEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow10paintEventEP11QPaintEvent(
    QMdiSubWindow *self,
    QPaintEvent *paintEvent) {
  self->paintEvent(paintEvent);
}

//  void QMdiSubWindow::mousePressEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow15mousePressEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  self->mousePressEvent(mouseEvent);
}

//  void QMdiSubWindow::mouseDoubleClickEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow21mouseDoubleClickEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  self->mouseDoubleClickEvent(mouseEvent);
}

//  void QMdiSubWindow::mouseReleaseEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow17mouseReleaseEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  self->mouseReleaseEvent(mouseEvent);
}

//  void QMdiSubWindow::mouseMoveEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow14mouseMoveEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  self->mouseMoveEvent(mouseEvent);
}

//  void QMdiSubWindow::keyPressEvent(QKeyEvent *keyEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow13keyPressEventEP9QKeyEvent(
    QMdiSubWindow *self,
    QKeyEvent *keyEvent) {
  self->keyPressEvent(keyEvent);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void QMdiSubWindow::contextMenuEvent(QContextMenuEvent *contextMenuEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow16contextMenuEventEP17QContextMenuEvent(
    QMdiSubWindow *self,
    QContextMenuEvent *contextMenuEvent) {
  self->contextMenuEvent(contextMenuEvent);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  void QMdiSubWindow::focusInEvent(QFocusEvent *focusInEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow12focusInEventEP11QFocusEvent(
    QMdiSubWindow *self,
    QFocusEvent *focusInEvent) {
  self->focusInEvent(focusInEvent);
}

//  void QMdiSubWindow::focusOutEvent(QFocusEvent *focusOutEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow13focusOutEventEP11QFocusEvent(
    QMdiSubWindow *self,
    QFocusEvent *focusOutEvent) {
  self->focusOutEvent(focusOutEvent);
}

//  void QMdiSubWindow::childEvent(QChildEvent *childEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMdiSubWindow10childEventEP11QChildEvent(
    QMdiSubWindow *self,
    QChildEvent *childEvent) {
  self->childEvent(childEvent);
}

//  QMdiSubWindowPrivate *QMdiSubWindow::d_func()
extern "C" Q_DECL_EXPORT
QMdiSubWindowPrivate *ritual_ZN13QMdiSubWindow6d_funcEv(
    QMdiSubWindow *self) {
  return self->d_func();
}

//  const QMdiSubWindowPrivate *QMdiSubWindow::d_func() const
extern "C" Q_DECL_EXPORT
const QMdiSubWindowPrivate *ritual_ZNK13QMdiSubWindow6d_funcEv(
    const QMdiSubWindow *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQMdiSubWindow, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMdiSubWindow(
    QMdiSubWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMdiSubWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QMdiSubWindow, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMdiSubWindow() {
  return &QMdiSubWindow::staticMetaObject;
}

//  QSize QMdiSubWindow::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QMdiSubWindow8sizeHintEv(const QMdiSubWindow *self) {
  return new QSize(self->QMdiSubWindow::sizeHint());
}

//  QSize QMdiSubWindow::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QMdiSubWindow15minimumSizeHintEv(
    const QMdiSubWindow *self) {
  return new QSize(self->QMdiSubWindow::minimumSizeHint());
}

//  bool QMdiSubWindow::eventFilter(QObject *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QMdiSubWindow11eventFilterEP7QObjectP6QEvent(
    QMdiSubWindow *self,
    QObject *object,
    QEvent *event) {
  return static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::eventFilter(
      object,
      event);
}

//  bool QMdiSubWindow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QMdiSubWindow5eventEP6QEvent(
    QMdiSubWindow *self,
    QEvent *event) {
  return static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::event(
      event);
}

//  void QMdiSubWindow::showEvent(QShowEvent *showEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow9showEventEP10QShowEvent(
    QMdiSubWindow *self,
    QShowEvent *showEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::showEvent(
      showEvent);
}

//  void QMdiSubWindow::hideEvent(QHideEvent *hideEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow9hideEventEP10QHideEvent(
    QMdiSubWindow *self,
    QHideEvent *hideEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::hideEvent(
      hideEvent);
}

//  void QMdiSubWindow::changeEvent(QEvent *changeEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow11changeEventEP6QEvent(
    QMdiSubWindow *self,
    QEvent *changeEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::changeEvent(
      changeEvent);
}

//  void QMdiSubWindow::closeEvent(QCloseEvent *closeEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow10closeEventEP11QCloseEvent(
    QMdiSubWindow *self,
    QCloseEvent *closeEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::closeEvent(
      closeEvent);
}

//  void QMdiSubWindow::leaveEvent(QEvent *leaveEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow10leaveEventEP6QEvent(
    QMdiSubWindow *self,
    QEvent *leaveEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::leaveEvent(
      leaveEvent);
}

//  void QMdiSubWindow::resizeEvent(QResizeEvent *resizeEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow11resizeEventEP12QResizeEvent(
    QMdiSubWindow *self,
    QResizeEvent *resizeEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::resizeEvent(
      resizeEvent);
}

//  void QMdiSubWindow::timerEvent(QTimerEvent *timerEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow10timerEventEP11QTimerEvent(
    QMdiSubWindow *self,
    QTimerEvent *timerEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::timerEvent(
      timerEvent);
}

//  void QMdiSubWindow::moveEvent(QMoveEvent *moveEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow9moveEventEP10QMoveEvent(
    QMdiSubWindow *self,
    QMoveEvent *moveEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::moveEvent(
      moveEvent);
}

//  void QMdiSubWindow::paintEvent(QPaintEvent *paintEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow10paintEventEP11QPaintEvent(
    QMdiSubWindow *self,
    QPaintEvent *paintEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::paintEvent(
      paintEvent);
}

//  void QMdiSubWindow::mousePressEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow15mousePressEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::mousePressEvent(
      mouseEvent);
}

//  void QMdiSubWindow::mouseDoubleClickEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow21mouseDoubleClickEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::mouseDoubleClickEvent(
      mouseEvent);
}

//  void QMdiSubWindow::mouseReleaseEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow17mouseReleaseEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::mouseReleaseEvent(
      mouseEvent);
}

//  void QMdiSubWindow::mouseMoveEvent(QMouseEvent *mouseEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow14mouseMoveEventEP11QMouseEvent(
    QMdiSubWindow *self,
    QMouseEvent *mouseEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::mouseMoveEvent(
      mouseEvent);
}

//  void QMdiSubWindow::keyPressEvent(QKeyEvent *keyEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow13keyPressEventEP9QKeyEvent(
    QMdiSubWindow *self,
    QKeyEvent *keyEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::keyPressEvent(
      keyEvent);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void QMdiSubWindow::contextMenuEvent(QContextMenuEvent *contextMenuEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow16contextMenuEventEP17QContextMenuEvent(
    QMdiSubWindow *self,
    QContextMenuEvent *contextMenuEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::contextMenuEvent(
      contextMenuEvent);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  void QMdiSubWindow::focusInEvent(QFocusEvent *focusInEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow12focusInEventEP11QFocusEvent(
    QMdiSubWindow *self,
    QFocusEvent *focusInEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::focusInEvent(
      focusInEvent);
}

//  void QMdiSubWindow::focusOutEvent(QFocusEvent *focusOutEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow13focusOutEventEP11QFocusEvent(
    QMdiSubWindow *self,
    QFocusEvent *focusOutEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::focusOutEvent(
      focusOutEvent);
}

//  void QMdiSubWindow::childEvent(QChildEvent *childEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMdiSubWindow10childEventEP11QChildEvent(
    QMdiSubWindow *self,
    QChildEvent *childEvent) {
  static_cast<OwnQMdiSubWindow *>(self)->OwnQMdiSubWindow::childEvent(
      childEvent);
}

//  QList<QMdiSubWindow *>::QList()
extern "C" Q_DECL_EXPORT
QList<QMdiSubWindow *> *ritual_list_make_QMdiSubWindow_ptr() {
  return new QList<QMdiSubWindow *>();
}

//  void QList<QMdiSubWindow *>::append(const QMdiSubWindow * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMdiSubWindow_ptr(
    QList<QMdiSubWindow *> *self,
    QMdiSubWindow *element) {
  self->append(element);
}

//  qsizetype QList<QMdiSubWindow *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMdiSubWindow_ptr(
    const QList<QMdiSubWindow *> *self) {
  return self->size();
}

//  const QMdiSubWindow * &QList<QMdiSubWindow *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMdiSubWindow *ritual_list_at_QMdiSubWindow_ptr(
    const QList<QMdiSubWindow *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QMdiSubWindow *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMdiSubWindow_ptr(QList<QMdiSubWindow *> *self) {
  delete self;
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  the QMetaType of QList<QMdiSubWindow *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMdiSubWindow_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QMdiSubWindow *>>());
}

//  the QMetaSequence of QList<QMdiSubWindow *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMdiSubWindow_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMdiSubWindow *>>());
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
