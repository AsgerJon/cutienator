//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtoolbox.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
#include <QtWidgets/qtoolbox.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QToolBox may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQToolBox : QToolBox {
  using QToolBox::event;
  using QToolBox::itemInserted;
  using QToolBox::itemRemoved;
  using QToolBox::showEvent;
  using QToolBox::changeEvent;
};

//  A QToolBox that Python can take functions over in. Every QToolBox
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(toolbox)
typedef bool (*CuteQToolBoxCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(toolbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(toolbox)
typedef void (*CuteQToolBoxCall1)(const void *, int, int *);
#endif  // QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
typedef void (*CuteQToolBoxCall2)(const void *, int, int *);
#endif  // QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
typedef void (*CuteQToolBoxCall3)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
typedef void (*CuteQToolBoxCall4)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(toolbox)
typedef const QSize * (*CuteQToolBoxCall5)(const void *, int *);
typedef void (*CuteQToolBoxCall6)(const void *, QPaintEvent *, int *);
typedef void (*CuteQToolBoxCall7)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQToolBoxCall8)(const void *, int *);
typedef void (*CuteQToolBoxCall9)(const void *, bool, int *);
typedef const QSize * (*CuteQToolBoxCall10)(const void *, int *);
typedef int (*CuteQToolBoxCall11)(const void *, int, int *);
typedef bool (*CuteQToolBoxCall12)(const void *, int *);
typedef void * (*CuteQToolBoxCall13)(const void *, int *);
typedef void (*CuteQToolBoxCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQToolBoxCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQToolBoxCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQToolBoxCall17)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQToolBoxCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQToolBoxCall19)(const void *, QKeyEvent *, int *);
typedef void (*CuteQToolBoxCall20)(const void *, QKeyEvent *, int *);
typedef void (*CuteQToolBoxCall21)(const void *, QFocusEvent *, int *);
typedef void (*CuteQToolBoxCall22)(const void *, QFocusEvent *, int *);
typedef void (*CuteQToolBoxCall23)(const void *, QEnterEvent *, int *);
typedef void (*CuteQToolBoxCall24)(const void *, QEvent *, int *);
typedef void (*CuteQToolBoxCall25)(const void *, QMoveEvent *, int *);
typedef void (*CuteQToolBoxCall26)(const void *, QResizeEvent *, int *);
typedef void (*CuteQToolBoxCall27)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQToolBoxCall28)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQToolBoxCall29)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQToolBoxCall30)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBoxCall31)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBoxCall32)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBoxCall33)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBoxCall34)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQToolBoxCall35)(const void *, QHideEvent *, int *);
typedef bool (*CuteQToolBoxCall36)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQToolBoxCall37)(const void *, int, int *);
typedef void (*CuteQToolBoxCall38)(const void *, QPainter *, int *);
typedef void * (*CuteQToolBoxCall39)(const void *, QPoint *, int *);
typedef void * (*CuteQToolBoxCall40)(const void *, int *);
typedef void (*CuteQToolBoxCall41)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQToolBoxCall42)(const void *, int, int *);
typedef bool (*CuteQToolBoxCall43)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQToolBoxCall44)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBoxCall45)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBoxCall46)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBoxCall47)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBoxCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBoxCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQToolBox : public QToolBox {
public:
  using QToolBox::QToolBox;
  void *taken[50] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(toolbox)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(toolbox)
    if (!std::strcmp(key, "_ZN8QToolBox12itemInsertedEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
    if (!std::strcmp(key, "_ZN8QToolBox11itemRemovedEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbox)
#if QT_CONFIG(toolbox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbox)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[27] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[35] = call;
      return true;
    }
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

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(toolbox)
  //  bool QToolBox::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQToolBoxCall0 cuteCall = reinterpret_cast<CuteQToolBoxCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QToolBox::event(e);
  }
#endif  // QT_CONFIG(toolbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(toolbox)
  //  void QToolBox::itemInserted(int index)
  void itemInserted(int index) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQToolBoxCall1 cuteCall = reinterpret_cast<CuteQToolBoxCall1>(taken[1]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    QToolBox::itemInserted(index);
  }
#endif  // QT_CONFIG(toolbox)

#if QT_CONFIG(toolbox)
  //  void QToolBox::itemRemoved(int index)
  void itemRemoved(int index) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQToolBoxCall2 cuteCall = reinterpret_cast<CuteQToolBoxCall2>(taken[2]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    QToolBox::itemRemoved(index);
  }
#endif  // QT_CONFIG(toolbox)

#if QT_CONFIG(toolbox)
  //  void QToolBox::showEvent(QShowEvent *e)
  void showEvent(QShowEvent *e) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQToolBoxCall3 cuteCall = reinterpret_cast<CuteQToolBoxCall3>(taken[3]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QToolBox::showEvent(e);
  }
#endif  // QT_CONFIG(toolbox)

#if QT_CONFIG(toolbox)
  //  void QToolBox::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQToolBoxCall4 cuteCall = reinterpret_cast<CuteQToolBoxCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QToolBox::changeEvent(a0);
  }
#endif  // QT_CONFIG(toolbox)

  //  QSize QFrame::sizeHint() const
  QSize sizeHint() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQToolBoxCall5 cuteCall = reinterpret_cast<CuteQToolBoxCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFrame::sizeHint();
  }

  //  void QFrame::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQToolBoxCall6 cuteCall = reinterpret_cast<CuteQToolBoxCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::paintEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQToolBoxCall7 cuteCall = reinterpret_cast<CuteQToolBoxCall7>(taken[7]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQToolBoxCall8 cuteCall = reinterpret_cast<CuteQToolBoxCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQToolBoxCall9 cuteCall = reinterpret_cast<CuteQToolBoxCall9>(taken[9]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQToolBoxCall10 cuteCall = reinterpret_cast<CuteQToolBoxCall10>(taken[10]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQToolBoxCall11 cuteCall = reinterpret_cast<CuteQToolBoxCall11>(taken[11]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQToolBoxCall12 cuteCall = reinterpret_cast<CuteQToolBoxCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQToolBoxCall13 cuteCall = reinterpret_cast<CuteQToolBoxCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQToolBoxCall14 cuteCall = reinterpret_cast<CuteQToolBoxCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQToolBoxCall15 cuteCall = reinterpret_cast<CuteQToolBoxCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQToolBoxCall16 cuteCall = reinterpret_cast<CuteQToolBoxCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQToolBoxCall17 cuteCall = reinterpret_cast<CuteQToolBoxCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQToolBoxCall18 cuteCall = reinterpret_cast<CuteQToolBoxCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQToolBoxCall19 cuteCall = reinterpret_cast<CuteQToolBoxCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQToolBoxCall20 cuteCall = reinterpret_cast<CuteQToolBoxCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQToolBoxCall21 cuteCall = reinterpret_cast<CuteQToolBoxCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQToolBoxCall22 cuteCall = reinterpret_cast<CuteQToolBoxCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQToolBoxCall23 cuteCall = reinterpret_cast<CuteQToolBoxCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQToolBoxCall24 cuteCall = reinterpret_cast<CuteQToolBoxCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQToolBoxCall25 cuteCall = reinterpret_cast<CuteQToolBoxCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQToolBoxCall26 cuteCall = reinterpret_cast<CuteQToolBoxCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQToolBoxCall27 cuteCall = reinterpret_cast<CuteQToolBoxCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQToolBoxCall28 cuteCall = reinterpret_cast<CuteQToolBoxCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQToolBoxCall29 cuteCall = reinterpret_cast<CuteQToolBoxCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQToolBoxCall30 cuteCall = reinterpret_cast<CuteQToolBoxCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQToolBoxCall31 cuteCall = reinterpret_cast<CuteQToolBoxCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQToolBoxCall32 cuteCall = reinterpret_cast<CuteQToolBoxCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQToolBoxCall33 cuteCall = reinterpret_cast<CuteQToolBoxCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQToolBoxCall34 cuteCall = reinterpret_cast<CuteQToolBoxCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQToolBoxCall35 cuteCall = reinterpret_cast<CuteQToolBoxCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQToolBoxCall36 cuteCall = reinterpret_cast<CuteQToolBoxCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQToolBoxCall37 cuteCall = reinterpret_cast<CuteQToolBoxCall37>(taken[37]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQToolBoxCall38 cuteCall = reinterpret_cast<CuteQToolBoxCall38>(taken[38]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQToolBoxCall39 cuteCall = reinterpret_cast<CuteQToolBoxCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQToolBoxCall40 cuteCall = reinterpret_cast<CuteQToolBoxCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQToolBoxCall41 cuteCall = reinterpret_cast<CuteQToolBoxCall41>(taken[41]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQToolBoxCall42 cuteCall = reinterpret_cast<CuteQToolBoxCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQToolBoxCall43 cuteCall = reinterpret_cast<CuteQToolBoxCall43>(taken[43]);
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
      CuteQToolBoxCall44 cuteCall = reinterpret_cast<CuteQToolBoxCall44>(taken[44]);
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
      CuteQToolBoxCall45 cuteCall = reinterpret_cast<CuteQToolBoxCall45>(taken[45]);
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
      CuteQToolBoxCall46 cuteCall = reinterpret_cast<CuteQToolBoxCall46>(taken[46]);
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
      CuteQToolBoxCall47 cuteCall = reinterpret_cast<CuteQToolBoxCall47>(taken[47]);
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
      CuteQToolBoxCall48 cuteCall = reinterpret_cast<CuteQToolBoxCall48>(taken[48]);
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
      CuteQToolBoxCall49 cuteCall = reinterpret_cast<CuteQToolBoxCall49>(taken[49]);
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
    return cuteClassMeta ? cuteClassMeta : QToolBox::metaObject();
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
    return QToolBox::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QToolBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QToolBox10metaObjectEv(const QToolBox *self) {
  return self->metaObject();
}

//  void *QToolBox::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QToolBox11qt_metacastEPKc(QToolBox *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QToolBox::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QToolBox11qt_metacallEN11QMetaObject4CallEiPPv(
    QToolBox *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QToolBox::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QToolBox2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QToolBox::tr(s, c, n));
}

//  QToolBox::QToolBox(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QToolBox *ritual_ZN8QToolBoxC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int f) {
  return new CuteQToolBox(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  QToolBox::~QToolBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBoxD1Ev(QToolBox *self) {
  delete self;
}

//  int QToolBox::addItem(QWidget *widget, const QString &text)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QToolBox7addItemEP7QWidgetRK7QString(
    QToolBox *self,
    QWidget *widget,
    const QString *text) {
  return self->addItem(widget, *text);
}

//  int QToolBox::addItem(QWidget *widget, const QIcon &icon, const QString
//      &text)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QToolBox7addItemEP7QWidgetRK5QIconRK7QString(
    QToolBox *self,
    QWidget *widget,
    const QIcon *icon,
    const QString *text) {
  return self->addItem(widget, *icon, *text);
}

//  int QToolBox::insertItem(int index, QWidget *widget, const QString &text)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QToolBox10insertItemEiP7QWidgetRK7QString(
    QToolBox *self,
    int index,
    QWidget *widget,
    const QString *text) {
  return self->insertItem(index, widget, *text);
}

//  int QToolBox::insertItem(int index, QWidget *widget, const QIcon &icon,
//      const QString &text)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QToolBox10insertItemEiP7QWidgetRK5QIconRK7QString(
    QToolBox *self,
    int index,
    QWidget *widget,
    const QIcon *icon,
    const QString *text) {
  return self->insertItem(index, widget, *icon, *text);
}

//  void QToolBox::removeItem(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox10removeItemEi(QToolBox *self, int index) {
  self->removeItem(index);
}

//  void QToolBox::setItemEnabled(int index, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox14setItemEnabledEib(
    QToolBox *self,
    int index,
    bool enabled) {
  self->setItemEnabled(index, enabled);
}

//  bool QToolBox::isItemEnabled(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QToolBox13isItemEnabledEi(const QToolBox *self, int index) {
  return self->isItemEnabled(index);
}

//  void QToolBox::setItemText(int index, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox11setItemTextEiRK7QString(
    QToolBox *self,
    int index,
    const QString *text) {
  self->setItemText(index, *text);
}

//  QString QToolBox::itemText(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QToolBox8itemTextEi(const QToolBox *self, int index) {
  return new QString(self->itemText(index));
}

//  void QToolBox::setItemIcon(int index, const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox11setItemIconEiRK5QIcon(
    QToolBox *self,
    int index,
    const QIcon *icon) {
  self->setItemIcon(index, *icon);
}

//  QIcon QToolBox::itemIcon(int index) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK8QToolBox8itemIconEi(const QToolBox *self, int index) {
  return new QIcon(self->itemIcon(index));
}

#if QT_CONFIG(tooltip)
//  void QToolBox::setItemToolTip(int index, const QString &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox14setItemToolTipEiRK7QString(
    QToolBox *self,
    int index,
    const QString *toolTip) {
  self->setItemToolTip(index, *toolTip);
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  QString QToolBox::itemToolTip(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QToolBox11itemToolTipEi(
    const QToolBox *self,
    int index) {
  return new QString(self->itemToolTip(index));
}
#endif  // QT_CONFIG(tooltip)

//  int QToolBox::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QToolBox12currentIndexEv(const QToolBox *self) {
  return self->currentIndex();
}

//  QWidget *QToolBox::currentWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK8QToolBox13currentWidgetEv(const QToolBox *self) {
  return self->currentWidget();
}

//  QWidget *QToolBox::widget(int index) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK8QToolBox6widgetEi(const QToolBox *self, int index) {
  return self->widget(index);
}

//  int QToolBox::indexOf(const QWidget *widget) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QToolBox7indexOfEPK7QWidget(
    const QToolBox *self,
    const QWidget *widget) {
  return self->indexOf(widget);
}

//  int QToolBox::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QToolBox5countEv(const QToolBox *self) {
  return self->count();
}

//  void QToolBox::setCurrentIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox15setCurrentIndexEi(QToolBox *self, int index) {
  self->setCurrentIndex(index);
}

//  void QToolBox::setCurrentWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox16setCurrentWidgetEP7QWidget(
    QToolBox *self,
    QWidget *widget) {
  self->setCurrentWidget(widget);
}

//  void QToolBox::currentChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox14currentChangedEi(QToolBox *self, int index) {
  self->currentChanged(index);
}

//  bool QToolBox::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QToolBox5eventEP6QEvent(QToolBox *self, QEvent *e) {
  return self->event(e);
}

//  void QToolBox::itemInserted(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox12itemInsertedEi(QToolBox *self, int index) {
  self->itemInserted(index);
}

//  void QToolBox::itemRemoved(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox11itemRemovedEi(QToolBox *self, int index) {
  self->itemRemoved(index);
}

//  void QToolBox::showEvent(QShowEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox9showEventEP10QShowEvent(
    QToolBox *self,
    QShowEvent *e) {
  self->showEvent(e);
}

//  void QToolBox::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolBox11changeEventEP6QEvent(QToolBox *self, QEvent *a0) {
  self->changeEvent(a0);
}

//  QToolBoxPrivate *QToolBox::d_func()
extern "C" Q_DECL_EXPORT
QToolBoxPrivate *ritual_ZN8QToolBox6d_funcEv(QToolBox *self) {
  return self->d_func();
}

//  const QToolBoxPrivate *QToolBox::d_func() const
extern "C" Q_DECL_EXPORT
const QToolBoxPrivate *ritual_ZNK8QToolBox6d_funcEv(const QToolBox *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQToolBox, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QToolBox(QToolBox *self, const char *key, void *call) {
  return static_cast<CuteQToolBox *>(self)->take(key, call);
}

//  the method list moc wrote for QToolBox, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QToolBox() {
  return &QToolBox::staticMetaObject;
}

//  bool QToolBox::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QToolBox5eventEP6QEvent(QToolBox *self, QEvent *e) {
  return static_cast<OwnQToolBox *>(self)->OwnQToolBox::event(e);
}

//  void QToolBox::itemInserted(int index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QToolBox12itemInsertedEi(QToolBox *self, int index) {
  static_cast<OwnQToolBox *>(self)->OwnQToolBox::itemInserted(index);
}

//  void QToolBox::itemRemoved(int index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QToolBox11itemRemovedEi(QToolBox *self, int index) {
  static_cast<OwnQToolBox *>(self)->OwnQToolBox::itemRemoved(index);
}

//  void QToolBox::showEvent(QShowEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QToolBox9showEventEP10QShowEvent(
    QToolBox *self,
    QShowEvent *e) {
  static_cast<OwnQToolBox *>(self)->OwnQToolBox::showEvent(e);
}

//  void QToolBox::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QToolBox11changeEventEP6QEvent(
    QToolBox *self,
    QEvent *a0) {
  static_cast<OwnQToolBox *>(self)->OwnQToolBox::changeEvent(a0);
}

#endif  // QT_CONFIG(toolbox)
#endif  // QT_CONFIG(toolbox)
