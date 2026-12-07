//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qabstractbutton.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
#include <QtWidgets/qabstractbutton.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#endif
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QAbstractButton may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractButton : QAbstractButton {
  using QAbstractButton::hitButton;
  using QAbstractButton::checkStateSet;
  using QAbstractButton::nextCheckState;
  using QAbstractButton::event;
  using QAbstractButton::keyPressEvent;
  using QAbstractButton::keyReleaseEvent;
  using QAbstractButton::mousePressEvent;
  using QAbstractButton::mouseReleaseEvent;
  using QAbstractButton::mouseMoveEvent;
  using QAbstractButton::focusInEvent;
  using QAbstractButton::focusOutEvent;
  using QAbstractButton::changeEvent;
  using QAbstractButton::timerEvent;
};

//  A QAbstractButton that Python can take functions over in. Every QAbstractButton
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall0)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef bool (*CuteQAbstractButtonCall1)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall2)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall3)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
typedef bool (*CuteQAbstractButtonCall4)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall5)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall6)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall7)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall8)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall9)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall10)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall11)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall12)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAbstractButtonCall13)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQAbstractButtonCall14)(const void *, int *);
typedef void (*CuteQAbstractButtonCall15)(const void *, bool, int *);
typedef const QSize * (*CuteQAbstractButtonCall16)(const void *, int *);
typedef const QSize * (*CuteQAbstractButtonCall17)(const void *, int *);
typedef int (*CuteQAbstractButtonCall18)(const void *, int, int *);
typedef bool (*CuteQAbstractButtonCall19)(const void *, int *);
typedef void * (*CuteQAbstractButtonCall20)(const void *, int *);
typedef void (*CuteQAbstractButtonCall21)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQAbstractButtonCall22)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQAbstractButtonCall23)(const void *, QEnterEvent *, int *);
typedef void (*CuteQAbstractButtonCall24)(const void *, QEvent *, int *);
typedef void (*CuteQAbstractButtonCall25)(const void *, QMoveEvent *, int *);
typedef void (*CuteQAbstractButtonCall26)(const void *, QResizeEvent *, int *);
typedef void (*CuteQAbstractButtonCall27)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQAbstractButtonCall28)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQAbstractButtonCall29)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQAbstractButtonCall30)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractButtonCall31)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractButtonCall32)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractButtonCall33)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractButtonCall34)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractButtonCall35)(const void *, QShowEvent *, int *);
typedef void (*CuteQAbstractButtonCall36)(const void *, QHideEvent *, int *);
typedef bool (*CuteQAbstractButtonCall37)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQAbstractButtonCall38)(const void *, int, int *);
typedef void (*CuteQAbstractButtonCall39)(const void *, QPainter *, int *);
typedef void * (*CuteQAbstractButtonCall40)(const void *, QPoint *, int *);
typedef void * (*CuteQAbstractButtonCall41)(const void *, int *);
typedef void (*CuteQAbstractButtonCall42)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQAbstractButtonCall43)(const void *, int, int *);
typedef bool (*CuteQAbstractButtonCall44)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractButtonCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractButtonCall46)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractButtonCall47)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractButtonCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractButtonCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractButton : public QAbstractButton {
public:
  using QAbstractButton::QAbstractButton;
  void *taken[50] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK15QAbstractButton9hitButtonERK6QPoint")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN15QAbstractButton13checkStateSetEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN15QAbstractButton14nextCheckStateEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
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
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[44] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall0 cuteCall = reinterpret_cast<CuteQAbstractButtonCall0>(taken[0]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  bool QAbstractButton::hitButton(const QPoint &pos) const
  bool hitButton(const QPoint &pos) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall1 cuteCall = reinterpret_cast<CuteQAbstractButtonCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractButton::hitButton(pos);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::checkStateSet()
  void checkStateSet() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall2 cuteCall = reinterpret_cast<CuteQAbstractButtonCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::checkStateSet();
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::nextCheckState()
  void nextCheckState() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall3 cuteCall = reinterpret_cast<CuteQAbstractButtonCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::nextCheckState();
  }
#endif  // QT_CONFIG(abstractbutton)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
  //  bool QAbstractButton::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall4 cuteCall = reinterpret_cast<CuteQAbstractButtonCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractButton::event(e);
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::keyPressEvent(QKeyEvent *e)
  void keyPressEvent(QKeyEvent *e) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall5 cuteCall = reinterpret_cast<CuteQAbstractButtonCall5>(taken[5]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::keyPressEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::keyReleaseEvent(QKeyEvent *e)
  void keyReleaseEvent(QKeyEvent *e) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall6 cuteCall = reinterpret_cast<CuteQAbstractButtonCall6>(taken[6]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::keyReleaseEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mousePressEvent(QMouseEvent *e)
  void mousePressEvent(QMouseEvent *e) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall7 cuteCall = reinterpret_cast<CuteQAbstractButtonCall7>(taken[7]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mousePressEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall8 cuteCall = reinterpret_cast<CuteQAbstractButtonCall8>(taken[8]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mouseReleaseEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mouseMoveEvent(QMouseEvent *e)
  void mouseMoveEvent(QMouseEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall9 cuteCall = reinterpret_cast<CuteQAbstractButtonCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mouseMoveEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::focusInEvent(QFocusEvent *e)
  void focusInEvent(QFocusEvent *e) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall10 cuteCall = reinterpret_cast<CuteQAbstractButtonCall10>(taken[10]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::focusInEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::focusOutEvent(QFocusEvent *e)
  void focusOutEvent(QFocusEvent *e) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall11 cuteCall = reinterpret_cast<CuteQAbstractButtonCall11>(taken[11]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::focusOutEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall12 cuteCall = reinterpret_cast<CuteQAbstractButtonCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::changeEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::timerEvent(QTimerEvent *e)
  void timerEvent(QTimerEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall13 cuteCall = reinterpret_cast<CuteQAbstractButtonCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::timerEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall14 cuteCall = reinterpret_cast<CuteQAbstractButtonCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall15 cuteCall = reinterpret_cast<CuteQAbstractButtonCall15>(taken[15]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall16 cuteCall = reinterpret_cast<CuteQAbstractButtonCall16>(taken[16]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall17 cuteCall = reinterpret_cast<CuteQAbstractButtonCall17>(taken[17]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall18 cuteCall = reinterpret_cast<CuteQAbstractButtonCall18>(taken[18]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall19 cuteCall = reinterpret_cast<CuteQAbstractButtonCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall20 cuteCall = reinterpret_cast<CuteQAbstractButtonCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall21 cuteCall = reinterpret_cast<CuteQAbstractButtonCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall22 cuteCall = reinterpret_cast<CuteQAbstractButtonCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall23 cuteCall = reinterpret_cast<CuteQAbstractButtonCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall24 cuteCall = reinterpret_cast<CuteQAbstractButtonCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall25 cuteCall = reinterpret_cast<CuteQAbstractButtonCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall26 cuteCall = reinterpret_cast<CuteQAbstractButtonCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall27 cuteCall = reinterpret_cast<CuteQAbstractButtonCall27>(taken[27]);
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
      CuteQAbstractButtonCall28 cuteCall = reinterpret_cast<CuteQAbstractButtonCall28>(taken[28]);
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
      CuteQAbstractButtonCall29 cuteCall = reinterpret_cast<CuteQAbstractButtonCall29>(taken[29]);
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
      CuteQAbstractButtonCall30 cuteCall = reinterpret_cast<CuteQAbstractButtonCall30>(taken[30]);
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
      CuteQAbstractButtonCall31 cuteCall = reinterpret_cast<CuteQAbstractButtonCall31>(taken[31]);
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
      CuteQAbstractButtonCall32 cuteCall = reinterpret_cast<CuteQAbstractButtonCall32>(taken[32]);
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
      CuteQAbstractButtonCall33 cuteCall = reinterpret_cast<CuteQAbstractButtonCall33>(taken[33]);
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
      CuteQAbstractButtonCall34 cuteCall = reinterpret_cast<CuteQAbstractButtonCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall35 cuteCall = reinterpret_cast<CuteQAbstractButtonCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall36 cuteCall = reinterpret_cast<CuteQAbstractButtonCall36>(taken[36]);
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
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall37 cuteCall = reinterpret_cast<CuteQAbstractButtonCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall38 cuteCall = reinterpret_cast<CuteQAbstractButtonCall38>(taken[38]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall39 cuteCall = reinterpret_cast<CuteQAbstractButtonCall39>(taken[39]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall40 cuteCall = reinterpret_cast<CuteQAbstractButtonCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall41 cuteCall = reinterpret_cast<CuteQAbstractButtonCall41>(taken[41]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall42 cuteCall = reinterpret_cast<CuteQAbstractButtonCall42>(taken[42]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall43 cuteCall = reinterpret_cast<CuteQAbstractButtonCall43>(taken[43]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall44 cuteCall = reinterpret_cast<CuteQAbstractButtonCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall45 cuteCall = reinterpret_cast<CuteQAbstractButtonCall45>(taken[45]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQAbstractButtonCall46 cuteCall = reinterpret_cast<CuteQAbstractButtonCall46>(taken[46]);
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
      CuteQAbstractButtonCall47 cuteCall = reinterpret_cast<CuteQAbstractButtonCall47>(taken[47]);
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
      CuteQAbstractButtonCall48 cuteCall = reinterpret_cast<CuteQAbstractButtonCall48>(taken[48]);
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
      CuteQAbstractButtonCall49 cuteCall = reinterpret_cast<CuteQAbstractButtonCall49>(taken[49]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractButton::metaObject();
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
    return QAbstractButton::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractButton::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QAbstractButton10metaObjectEv(
    const QAbstractButton *self) {
  return self->metaObject();
}

//  void *QAbstractButton::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QAbstractButton11qt_metacastEPKc(
    QAbstractButton *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractButton::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QAbstractButton11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractButton *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractButton::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QAbstractButton2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractButton::tr(s, c, n));
}

//  QAbstractButton::QAbstractButton(QWidget *parent)
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_ZN15QAbstractButtonC1EP7QWidget(QWidget *parent) {
  return new CuteQAbstractButton(parent);
}

//  QAbstractButton::~QAbstractButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButtonD1Ev(QAbstractButton *self) {
  delete self;
}

//  void QAbstractButton::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton7setTextERK7QString(
    QAbstractButton *self,
    const QString *text) {
  self->setText(*text);
}

//  QString QAbstractButton::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractButton4textEv(const QAbstractButton *self) {
  return new QString(self->text());
}

//  void QAbstractButton::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton7setIconERK5QIcon(
    QAbstractButton *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  QIcon QAbstractButton::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK15QAbstractButton4iconEv(const QAbstractButton *self) {
  return new QIcon(self->icon());
}

//  QSize QAbstractButton::iconSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QAbstractButton8iconSizeEv(const QAbstractButton *self) {
  return new QSize(self->iconSize());
}

#if !defined(QT_NO_SHORTCUT)
//  void QAbstractButton::setShortcut(const QKeySequence &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton11setShortcutERK12QKeySequence(
    QAbstractButton *self,
    const QKeySequence *key) {
  self->setShortcut(*key);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  QKeySequence QAbstractButton::shortcut() const
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZNK15QAbstractButton8shortcutEv(
    const QAbstractButton *self) {
  return new QKeySequence(self->shortcut());
}
#endif  // !defined(QT_NO_SHORTCUT)

//  void QAbstractButton::setCheckable(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton12setCheckableEb(
    QAbstractButton *self,
    bool a0) {
  self->setCheckable(a0);
}

//  bool QAbstractButton::isCheckable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractButton11isCheckableEv(
    const QAbstractButton *self) {
  return self->isCheckable();
}

//  bool QAbstractButton::isChecked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractButton9isCheckedEv(const QAbstractButton *self) {
  return self->isChecked();
}

//  void QAbstractButton::setDown(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton7setDownEb(QAbstractButton *self, bool a0) {
  self->setDown(a0);
}

//  bool QAbstractButton::isDown() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractButton6isDownEv(const QAbstractButton *self) {
  return self->isDown();
}

//  void QAbstractButton::setAutoRepeat(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton13setAutoRepeatEb(
    QAbstractButton *self,
    bool a0) {
  self->setAutoRepeat(a0);
}

//  bool QAbstractButton::autoRepeat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractButton10autoRepeatEv(const QAbstractButton *self) {
  return self->autoRepeat();
}

//  void QAbstractButton::setAutoRepeatDelay(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton18setAutoRepeatDelayEi(
    QAbstractButton *self,
    int a0) {
  self->setAutoRepeatDelay(a0);
}

//  int QAbstractButton::autoRepeatDelay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractButton15autoRepeatDelayEv(
    const QAbstractButton *self) {
  return self->autoRepeatDelay();
}

//  void QAbstractButton::setAutoRepeatInterval(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton21setAutoRepeatIntervalEi(
    QAbstractButton *self,
    int a0) {
  self->setAutoRepeatInterval(a0);
}

//  int QAbstractButton::autoRepeatInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractButton18autoRepeatIntervalEv(
    const QAbstractButton *self) {
  return self->autoRepeatInterval();
}

//  void QAbstractButton::setAutoExclusive(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton16setAutoExclusiveEb(
    QAbstractButton *self,
    bool a0) {
  self->setAutoExclusive(a0);
}

//  bool QAbstractButton::autoExclusive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractButton13autoExclusiveEv(
    const QAbstractButton *self) {
  return self->autoExclusive();
}

#if QT_CONFIG(buttongroup)
//  QButtonGroup *QAbstractButton::group() const
extern "C" Q_DECL_EXPORT
QButtonGroup *ritual_ZNK15QAbstractButton5groupEv(
    const QAbstractButton *self) {
  return self->group();
}
#endif  // QT_CONFIG(buttongroup)

//  void QAbstractButton::setIconSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton11setIconSizeERK5QSize(
    QAbstractButton *self,
    const QSize *size) {
  self->setIconSize(*size);
}

//  void QAbstractButton::animateClick()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton12animateClickEv(QAbstractButton *self) {
  self->animateClick();
}

//  void QAbstractButton::click()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton5clickEv(QAbstractButton *self) {
  self->click();
}

//  void QAbstractButton::toggle()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton6toggleEv(QAbstractButton *self) {
  self->toggle();
}

//  void QAbstractButton::setChecked(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton10setCheckedEb(
    QAbstractButton *self,
    bool a0) {
  self->setChecked(a0);
}

//  void QAbstractButton::pressed()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton7pressedEv(QAbstractButton *self) {
  self->pressed();
}

//  void QAbstractButton::released()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton8releasedEv(QAbstractButton *self) {
  self->released();
}

//  void QAbstractButton::clicked(bool checked)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton7clickedEb(
    QAbstractButton *self,
    bool checked) {
  self->clicked(checked);
}

//  void QAbstractButton::toggled(bool checked)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton7toggledEb(
    QAbstractButton *self,
    bool checked) {
  self->toggled(checked);
}

//  void QAbstractButton::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton10paintEventEP11QPaintEvent(
    QAbstractButton *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  bool QAbstractButton::hitButton(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractButton9hitButtonERK6QPoint(
    const QAbstractButton *self,
    const QPoint *pos) {
  return self->hitButton(*pos);
}

//  void QAbstractButton::checkStateSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton13checkStateSetEv(QAbstractButton *self) {
  self->checkStateSet();
}

//  void QAbstractButton::nextCheckState()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton14nextCheckStateEv(QAbstractButton *self) {
  self->nextCheckState();
}

//  bool QAbstractButton::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QAbstractButton5eventEP6QEvent(
    QAbstractButton *self,
    QEvent *e) {
  return self->event(e);
}

//  void QAbstractButton::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton13keyPressEventEP9QKeyEvent(
    QAbstractButton *self,
    QKeyEvent *e) {
  self->keyPressEvent(e);
}

//  void QAbstractButton::keyReleaseEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton15keyReleaseEventEP9QKeyEvent(
    QAbstractButton *self,
    QKeyEvent *e) {
  self->keyReleaseEvent(e);
}

//  void QAbstractButton::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton15mousePressEventEP11QMouseEvent(
    QAbstractButton *self,
    QMouseEvent *e) {
  self->mousePressEvent(e);
}

//  void QAbstractButton::mouseReleaseEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton17mouseReleaseEventEP11QMouseEvent(
    QAbstractButton *self,
    QMouseEvent *e) {
  self->mouseReleaseEvent(e);
}

//  void QAbstractButton::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton14mouseMoveEventEP11QMouseEvent(
    QAbstractButton *self,
    QMouseEvent *e) {
  self->mouseMoveEvent(e);
}

//  void QAbstractButton::focusInEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton12focusInEventEP11QFocusEvent(
    QAbstractButton *self,
    QFocusEvent *e) {
  self->focusInEvent(e);
}

//  void QAbstractButton::focusOutEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton13focusOutEventEP11QFocusEvent(
    QAbstractButton *self,
    QFocusEvent *e) {
  self->focusOutEvent(e);
}

//  void QAbstractButton::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton11changeEventEP6QEvent(
    QAbstractButton *self,
    QEvent *e) {
  self->changeEvent(e);
}

//  void QAbstractButton::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractButton10timerEventEP11QTimerEvent(
    QAbstractButton *self,
    QTimerEvent *e) {
  self->timerEvent(e);
}

//  QAbstractButton::QAbstractButton(QAbstractButtonPrivate &dd, QWidget
//      *parent)
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_ZN15QAbstractButtonC1ER22QAbstractButtonPrivateP7QWidget(
    QAbstractButtonPrivate *dd,
    QWidget *parent) {
  return new CuteQAbstractButton(*dd, parent);
}

//  QAbstractButtonPrivate *QAbstractButton::d_func()
extern "C" Q_DECL_EXPORT
QAbstractButtonPrivate *ritual_ZN15QAbstractButton6d_funcEv(
    QAbstractButton *self) {
  return self->d_func();
}

//  const QAbstractButtonPrivate *QAbstractButton::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractButtonPrivate *ritual_ZNK15QAbstractButton6d_funcEv(
    const QAbstractButton *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAbstractButton, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractButton(
    QAbstractButton *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractButton *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractButton, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractButton() {
  return &QAbstractButton::staticMetaObject;
}

//  bool QAbstractButton::hitButton(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QAbstractButton9hitButtonERK6QPoint(
    const QAbstractButton *self,
    const QPoint *pos) {
  return static_cast<const OwnQAbstractButton *>(self)->OwnQAbstractButton::hitButton(
      *pos);
}

//  void QAbstractButton::checkStateSet()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton13checkStateSetEv(QAbstractButton *self) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::checkStateSet();
}

//  void QAbstractButton::nextCheckState()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton14nextCheckStateEv(
    QAbstractButton *self) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::nextCheckState();
}

//  bool QAbstractButton::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QAbstractButton5eventEP6QEvent(
    QAbstractButton *self,
    QEvent *e) {
  return static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::event(
      e);
}

//  void QAbstractButton::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton13keyPressEventEP9QKeyEvent(
    QAbstractButton *self,
    QKeyEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::keyPressEvent(
      e);
}

//  void QAbstractButton::keyReleaseEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton15keyReleaseEventEP9QKeyEvent(
    QAbstractButton *self,
    QKeyEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::keyReleaseEvent(
      e);
}

//  void QAbstractButton::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton15mousePressEventEP11QMouseEvent(
    QAbstractButton *self,
    QMouseEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::mousePressEvent(
      e);
}

//  void QAbstractButton::mouseReleaseEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton17mouseReleaseEventEP11QMouseEvent(
    QAbstractButton *self,
    QMouseEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::mouseReleaseEvent(
      e);
}

//  void QAbstractButton::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton14mouseMoveEventEP11QMouseEvent(
    QAbstractButton *self,
    QMouseEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::mouseMoveEvent(
      e);
}

//  void QAbstractButton::focusInEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton12focusInEventEP11QFocusEvent(
    QAbstractButton *self,
    QFocusEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::focusInEvent(
      e);
}

//  void QAbstractButton::focusOutEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton13focusOutEventEP11QFocusEvent(
    QAbstractButton *self,
    QFocusEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::focusOutEvent(
      e);
}

//  void QAbstractButton::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton11changeEventEP6QEvent(
    QAbstractButton *self,
    QEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::changeEvent(
      e);
}

//  void QAbstractButton::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractButton10timerEventEP11QTimerEvent(
    QAbstractButton *self,
    QTimerEvent *e) {
  static_cast<OwnQAbstractButton *>(self)->OwnQAbstractButton::timerEvent(e);
}

//  QList<QAbstractButton *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractButton *> *ritual_list_make_QAbstractButton_ptr() {
  return new QList<QAbstractButton *>();
}

//  void QList<QAbstractButton *>::append(const QAbstractButton * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractButton_ptr(
    QList<QAbstractButton *> *self,
    QAbstractButton *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractButton *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractButton_ptr(
    const QList<QAbstractButton *> *self) {
  return self->size();
}

//  const QAbstractButton * &QList<QAbstractButton *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_list_at_QAbstractButton_ptr(
    const QList<QAbstractButton *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractButton *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractButton_ptr(QList<QAbstractButton *> *self) {
  delete self;
}

#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(abstractbutton)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)

//  QHash<QAbstractButton *, int>: QHash<QAbstractButton *, int>()
extern "C" Q_DECL_EXPORT
QHash<QAbstractButton *, int> *ritual_map_make_QHash_QAbstractButton_ptr_int() {
  return new QHash<QAbstractButton *, int>();
}

//  QHash<QAbstractButton *, int>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QAbstractButton_ptr_int(
    QHash<QAbstractButton *, int> *self,
    QAbstractButton *key,
    int value) {
  self->insert(key, value);
}

//  QHash<QAbstractButton *, int>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QAbstractButton_ptr_int(
    const QHash<QAbstractButton *, int> *self) {
  return self->size();
}

//  QHash<QAbstractButton *, int>: the key at a place
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_map_key_QHash_QAbstractButton_ptr_int(
    const QHash<QAbstractButton *, int> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QAbstractButton *, int>: the value at a place
extern "C" Q_DECL_EXPORT
int ritual_map_value_QHash_QAbstractButton_ptr_int(
    const QHash<QAbstractButton *, int> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QAbstractButton *, int>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QAbstractButton_ptr_int(
    const QHash<QAbstractButton *, int> *self,
    QAbstractButton *key) {
  return self->contains(key);
}

//  QHash<QAbstractButton *, int>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
int ritual_map_get_QHash_QAbstractButton_ptr_int(
    const QHash<QAbstractButton *, int> *self,
    QAbstractButton *key) {
  return self->value(key);
}

//  QHash<QAbstractButton *, int>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QAbstractButton_ptr_int(
    QHash<QAbstractButton *, int> *self) {
  delete self;
}

#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(abstractbutton)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)

//  the QMetaType of QList<QAbstractButton *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractButton_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractButton *>>());
}

//  the QMetaSequence of QList<QAbstractButton *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractButton_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractButton *>>());
}

//  the QMetaType of QHash<QAbstractButton *, int>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QAbstractButton_ptr_int() {
  return new QMetaType(QMetaType::fromType<QHash<QAbstractButton *, int>>());
}

//  the QMetaAssociation of QHash<QAbstractButton *, int>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QAbstractButton_ptr_int() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QAbstractButton *, int>>());
}

#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(abstractbutton)
