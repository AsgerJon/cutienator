//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qpushbutton.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQPushButton', 'CutePlacedQPushButton',
//  'ritual_cute_placed_size_QPushButton', 'ritual_cute_place_QPushButton',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
#include <QtWidgets/qpushbutton.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QPushButton may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQPushButton : QPushButton {
  using QPushButton::event;
  using QPushButton::paintEvent;
  using QPushButton::keyPressEvent;
  using QPushButton::focusInEvent;
  using QPushButton::focusOutEvent;
  using QPushButton::mouseMoveEvent;
  using QPushButton::initStyleOption;
  using QPushButton::hitButton;
};

//  A QPushButton that Python can take functions over in. Every QPushButton
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(pushbutton)
typedef const QSize * (*CuteQPushButtonCall0)(const void *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
typedef const QSize * (*CuteQPushButtonCall1)(const void *, int *);
#endif  // QT_CONFIG(pushbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(pushbutton)
typedef bool (*CuteQPushButtonCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(pushbutton)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(pushbutton)
typedef void (*CuteQPushButtonCall3)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
typedef void (*CuteQPushButtonCall4)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
typedef void (*CuteQPushButtonCall5)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
typedef void (*CuteQPushButtonCall6)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
typedef void (*CuteQPushButtonCall7)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
typedef void (*CuteQPushButtonCall8)(const void *, QStyleOptionButton *, int *);
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(pushbutton)
typedef bool (*CuteQPushButtonCall9)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(pushbutton)
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall10)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall11)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall12)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall13)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall14)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall15)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQPushButtonCall16)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQPushButtonCall17)(const void *, int *);
typedef void (*CuteQPushButtonCall18)(const void *, bool, int *);
typedef int (*CuteQPushButtonCall19)(const void *, int, int *);
typedef bool (*CuteQPushButtonCall20)(const void *, int *);
typedef void * (*CuteQPushButtonCall21)(const void *, int *);
typedef void (*CuteQPushButtonCall22)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQPushButtonCall23)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQPushButtonCall24)(const void *, QEnterEvent *, int *);
typedef void (*CuteQPushButtonCall25)(const void *, QEvent *, int *);
typedef void (*CuteQPushButtonCall26)(const void *, QMoveEvent *, int *);
typedef void (*CuteQPushButtonCall27)(const void *, QResizeEvent *, int *);
typedef void (*CuteQPushButtonCall28)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQPushButtonCall29)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQPushButtonCall30)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQPushButtonCall31)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPushButtonCall32)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPushButtonCall33)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPushButtonCall34)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPushButtonCall35)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQPushButtonCall36)(const void *, QShowEvent *, int *);
typedef void (*CuteQPushButtonCall37)(const void *, QHideEvent *, int *);
typedef bool (*CuteQPushButtonCall38)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQPushButtonCall39)(const void *, int, int *);
typedef void (*CuteQPushButtonCall40)(const void *, QPainter *, int *);
typedef void * (*CuteQPushButtonCall41)(const void *, QPoint *, int *);
typedef void * (*CuteQPushButtonCall42)(const void *, int *);
typedef void (*CuteQPushButtonCall43)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQPushButtonCall44)(const void *, int, int *);
typedef bool (*CuteQPushButtonCall45)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPushButtonCall46)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPushButtonCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPushButtonCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPushButtonCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPushButtonCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPushButton : public QPushButton {
public:
  using QPushButton::QPushButton;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZNK11QPushButton15initStyleOptionEP18QStyleOptionButton")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(pushbutton)
    if (!std::strcmp(key, "_ZNK15QAbstractButton9hitButtonERK6QPoint")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(pushbutton)
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN15QAbstractButton13checkStateSetEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN15QAbstractButton14nextCheckStateEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[28] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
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
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[45] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(pushbutton)
  //  QSize QPushButton::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPushButtonCall0 cuteCall = reinterpret_cast<CuteQPushButtonCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPushButton::sizeHint();
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(pushbutton)
  //  QSize QPushButton::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPushButtonCall1 cuteCall = reinterpret_cast<CuteQPushButtonCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPushButton::minimumSizeHint();
  }
#endif  // QT_CONFIG(pushbutton)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(pushbutton)
  //  bool QPushButton::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPushButtonCall2 cuteCall = reinterpret_cast<CuteQPushButtonCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPushButton::event(e);
  }
#endif  // QT_CONFIG(pushbutton)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(pushbutton)
  //  void QPushButton::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPushButtonCall3 cuteCall = reinterpret_cast<CuteQPushButtonCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPushButton::paintEvent(a0);
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(pushbutton)
  //  void QPushButton::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPushButtonCall4 cuteCall = reinterpret_cast<CuteQPushButtonCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPushButton::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(pushbutton)
  //  void QPushButton::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPushButtonCall5 cuteCall = reinterpret_cast<CuteQPushButtonCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPushButton::focusInEvent(a0);
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(pushbutton)
  //  void QPushButton::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPushButtonCall6 cuteCall = reinterpret_cast<CuteQPushButtonCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPushButton::focusOutEvent(a0);
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(pushbutton)
  //  void QPushButton::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPushButtonCall7 cuteCall = reinterpret_cast<CuteQPushButtonCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPushButton::mouseMoveEvent(a0);
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(pushbutton)
  //  void QPushButton::initStyleOption(QStyleOptionButton *option) const
  void initStyleOption(QStyleOptionButton *option) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPushButtonCall8 cuteCall = reinterpret_cast<CuteQPushButtonCall8>(taken[8]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QPushButton::initStyleOption(option);
  }
#endif  // QT_CONFIG(pushbutton)

#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(pushbutton)
  //  bool QPushButton::hitButton(const QPoint &pos) const
  bool hitButton(const QPoint &pos) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPushButtonCall9 cuteCall = reinterpret_cast<CuteQPushButtonCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPushButton::hitButton(pos);
  }
#endif  // QT_CONFIG(pushbutton)
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::checkStateSet()
  void checkStateSet() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPushButtonCall10 cuteCall = reinterpret_cast<CuteQPushButtonCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::checkStateSet();
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::nextCheckState()
  void nextCheckState() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPushButtonCall11 cuteCall = reinterpret_cast<CuteQPushButtonCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::nextCheckState();
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::keyReleaseEvent(QKeyEvent *e)
  void keyReleaseEvent(QKeyEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPushButtonCall12 cuteCall = reinterpret_cast<CuteQPushButtonCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::keyReleaseEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mousePressEvent(QMouseEvent *e)
  void mousePressEvent(QMouseEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPushButtonCall13 cuteCall = reinterpret_cast<CuteQPushButtonCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mousePressEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPushButtonCall14 cuteCall = reinterpret_cast<CuteQPushButtonCall14>(taken[14]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mouseReleaseEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPushButtonCall15 cuteCall = reinterpret_cast<CuteQPushButtonCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPushButtonCall16 cuteCall = reinterpret_cast<CuteQPushButtonCall16>(taken[16]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::timerEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPushButtonCall17 cuteCall = reinterpret_cast<CuteQPushButtonCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPushButtonCall18 cuteCall = reinterpret_cast<CuteQPushButtonCall18>(taken[18]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPushButtonCall19 cuteCall = reinterpret_cast<CuteQPushButtonCall19>(taken[19]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPushButtonCall20 cuteCall = reinterpret_cast<CuteQPushButtonCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPushButtonCall21 cuteCall = reinterpret_cast<CuteQPushButtonCall21>(taken[21]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPushButtonCall22 cuteCall = reinterpret_cast<CuteQPushButtonCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPushButtonCall23 cuteCall = reinterpret_cast<CuteQPushButtonCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQPushButtonCall24 cuteCall = reinterpret_cast<CuteQPushButtonCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQPushButtonCall25 cuteCall = reinterpret_cast<CuteQPushButtonCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQPushButtonCall26 cuteCall = reinterpret_cast<CuteQPushButtonCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQPushButtonCall27 cuteCall = reinterpret_cast<CuteQPushButtonCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQPushButtonCall28 cuteCall = reinterpret_cast<CuteQPushButtonCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQPushButtonCall29 cuteCall = reinterpret_cast<CuteQPushButtonCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQPushButtonCall30 cuteCall = reinterpret_cast<CuteQPushButtonCall30>(taken[30]);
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
      CuteQPushButtonCall31 cuteCall = reinterpret_cast<CuteQPushButtonCall31>(taken[31]);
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
      CuteQPushButtonCall32 cuteCall = reinterpret_cast<CuteQPushButtonCall32>(taken[32]);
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
      CuteQPushButtonCall33 cuteCall = reinterpret_cast<CuteQPushButtonCall33>(taken[33]);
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
      CuteQPushButtonCall34 cuteCall = reinterpret_cast<CuteQPushButtonCall34>(taken[34]);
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
      CuteQPushButtonCall35 cuteCall = reinterpret_cast<CuteQPushButtonCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQPushButtonCall36 cuteCall = reinterpret_cast<CuteQPushButtonCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQPushButtonCall37 cuteCall = reinterpret_cast<CuteQPushButtonCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQPushButtonCall38 cuteCall = reinterpret_cast<CuteQPushButtonCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQPushButtonCall39 cuteCall = reinterpret_cast<CuteQPushButtonCall39>(taken[39]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQPushButtonCall40 cuteCall = reinterpret_cast<CuteQPushButtonCall40>(taken[40]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQPushButtonCall41 cuteCall = reinterpret_cast<CuteQPushButtonCall41>(taken[41]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQPushButtonCall42 cuteCall = reinterpret_cast<CuteQPushButtonCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQPushButtonCall43 cuteCall = reinterpret_cast<CuteQPushButtonCall43>(taken[43]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQPushButtonCall44 cuteCall = reinterpret_cast<CuteQPushButtonCall44>(taken[44]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQPushButtonCall45 cuteCall = reinterpret_cast<CuteQPushButtonCall45>(taken[45]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQPushButtonCall46 cuteCall = reinterpret_cast<CuteQPushButtonCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQPushButtonCall47 cuteCall = reinterpret_cast<CuteQPushButtonCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQPushButtonCall48 cuteCall = reinterpret_cast<CuteQPushButtonCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQPushButtonCall49 cuteCall = reinterpret_cast<CuteQPushButtonCall49>(taken[49]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQPushButtonCall50 cuteCall = reinterpret_cast<CuteQPushButtonCall50>(taken[50]);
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
    return QPushButton::metaObject();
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
    return QPushButton::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPushButton::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QPushButton10metaObjectEv(
    const QPushButton *self) {
  return self->metaObject();
}

//  void *QPushButton::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QPushButton11qt_metacastEPKc(
    QPushButton *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPushButton::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QPushButton11qt_metacallEN11QMetaObject4CallEiPPv(
    QPushButton *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPushButton::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QPushButton2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPushButton::tr(s, c, n));
}

//  QPushButton::QPushButton(QWidget *parent)
extern "C" Q_DECL_EXPORT
QPushButton *ritual_ZN11QPushButtonC1EP7QWidget(QWidget *parent) {
  return new CuteQPushButton(parent);
}

//  QPushButton::QPushButton(const QString &text, QWidget *parent)
extern "C" Q_DECL_EXPORT
QPushButton *ritual_ZN11QPushButtonC1ERK7QStringP7QWidget(
    const QString *text,
    QWidget *parent) {
  return new CuteQPushButton(*text, parent);
}

//  QPushButton::QPushButton(const QIcon &icon, const QString &text, QWidget
//      *parent)
extern "C" Q_DECL_EXPORT
QPushButton *ritual_ZN11QPushButtonC1ERK5QIconRK7QStringP7QWidget(
    const QIcon *icon,
    const QString *text,
    QWidget *parent) {
  return new CuteQPushButton(*icon, *text, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQPushButton final : public CuteQPushButton {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQPushButton(CuteEnd end)
      : CuteQPushButton(static_cast<QWidget *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQPushButton() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QPushButton(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQPushButton));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QPushButton *ritual_cute_place_QPushButton(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQPushButton(
      reinterpret_cast<CutePlacedQPushButton::CuteEnd>(end));
}

//  QPushButton::~QPushButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButtonD1Ev(QPushButton *self) {
  delete self;
}

//  QSize QPushButton::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK11QPushButton8sizeHintEv(const QPushButton *self) {
  return new QSize(self->sizeHint());
}

//  QSize QPushButton::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK11QPushButton15minimumSizeHintEv(const QPushButton *self) {
  return new QSize(self->minimumSizeHint());
}

//  bool QPushButton::autoDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPushButton11autoDefaultEv(const QPushButton *self) {
  return self->autoDefault();
}

//  void QPushButton::setAutoDefault(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton14setAutoDefaultEb(QPushButton *self, bool a0) {
  self->setAutoDefault(a0);
}

//  bool QPushButton::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPushButton9isDefaultEv(const QPushButton *self) {
  return self->isDefault();
}

//  void QPushButton::setDefault(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton10setDefaultEb(QPushButton *self, bool a0) {
  self->setDefault(a0);
}

#if QT_CONFIG(menu)
//  void QPushButton::setMenu(QMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton7setMenuEP5QMenu(QPushButton *self, QMenu *menu) {
  self->setMenu(menu);
}
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
//  QMenu *QPushButton::menu() const
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZNK11QPushButton4menuEv(const QPushButton *self) {
  return self->menu();
}
#endif  // QT_CONFIG(menu)

//  void QPushButton::setFlat(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton7setFlatEb(QPushButton *self, bool a0) {
  self->setFlat(a0);
}

//  bool QPushButton::isFlat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPushButton6isFlatEv(const QPushButton *self) {
  return self->isFlat();
}

#if QT_CONFIG(menu)
//  void QPushButton::showMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton8showMenuEv(QPushButton *self) {
  self->showMenu();
}
#endif  // QT_CONFIG(menu)

//  bool QPushButton::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QPushButton5eventEP6QEvent(QPushButton *self, QEvent *e) {
  return self->event(e);
}

//  void QPushButton::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton10paintEventEP11QPaintEvent(
    QPushButton *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QPushButton::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton13keyPressEventEP9QKeyEvent(
    QPushButton *self,
    QKeyEvent *a0) {
  self->keyPressEvent(a0);
}

//  void QPushButton::focusInEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton12focusInEventEP11QFocusEvent(
    QPushButton *self,
    QFocusEvent *a0) {
  self->focusInEvent(a0);
}

//  void QPushButton::focusOutEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton13focusOutEventEP11QFocusEvent(
    QPushButton *self,
    QFocusEvent *a0) {
  self->focusOutEvent(a0);
}

//  void QPushButton::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPushButton14mouseMoveEventEP11QMouseEvent(
    QPushButton *self,
    QMouseEvent *a0) {
  self->mouseMoveEvent(a0);
}

//  void QPushButton::initStyleOption(QStyleOptionButton *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QPushButton15initStyleOptionEP18QStyleOptionButton(
    const QPushButton *self,
    QStyleOptionButton *option) {
  self->initStyleOption(option);
}

//  bool QPushButton::hitButton(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPushButton9hitButtonERK6QPoint(
    const QPushButton *self,
    const QPoint *pos) {
  return self->hitButton(*pos);
}

//  a Python function taken by a CuteQPushButton, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPushButton(
    QPushButton *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPushButton *>(self)->take(key, call);
}

//  the method list moc wrote for QPushButton, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPushButton() {
  return &QPushButton::staticMetaObject;
}

//  QSize QPushButton::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK11QPushButton8sizeHintEv(const QPushButton *self) {
  return new QSize(self->QPushButton::sizeHint());
}

//  QSize QPushButton::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK11QPushButton15minimumSizeHintEv(
    const QPushButton *self) {
  return new QSize(self->QPushButton::minimumSizeHint());
}

//  bool QPushButton::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QPushButton5eventEP6QEvent(
    QPushButton *self,
    QEvent *e) {
  return static_cast<OwnQPushButton *>(self)->OwnQPushButton::event(e);
}

//  void QPushButton::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPushButton10paintEventEP11QPaintEvent(
    QPushButton *self,
    QPaintEvent *a0) {
  static_cast<OwnQPushButton *>(self)->OwnQPushButton::paintEvent(a0);
}

//  void QPushButton::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPushButton13keyPressEventEP9QKeyEvent(
    QPushButton *self,
    QKeyEvent *a0) {
  static_cast<OwnQPushButton *>(self)->OwnQPushButton::keyPressEvent(a0);
}

//  void QPushButton::focusInEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPushButton12focusInEventEP11QFocusEvent(
    QPushButton *self,
    QFocusEvent *a0) {
  static_cast<OwnQPushButton *>(self)->OwnQPushButton::focusInEvent(a0);
}

//  void QPushButton::focusOutEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPushButton13focusOutEventEP11QFocusEvent(
    QPushButton *self,
    QFocusEvent *a0) {
  static_cast<OwnQPushButton *>(self)->OwnQPushButton::focusOutEvent(a0);
}

//  void QPushButton::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPushButton14mouseMoveEventEP11QMouseEvent(
    QPushButton *self,
    QMouseEvent *a0) {
  static_cast<OwnQPushButton *>(self)->OwnQPushButton::mouseMoveEvent(a0);
}

//  void QPushButton::initStyleOption(QStyleOptionButton *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK11QPushButton15initStyleOptionEP18QStyleOptionButton(
    const QPushButton *self,
    QStyleOptionButton *option) {
  static_cast<const OwnQPushButton *>(self)->OwnQPushButton::initStyleOption(
      option);
}

//  bool QPushButton::hitButton(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QPushButton9hitButtonERK6QPoint(
    const QPushButton *self,
    const QPoint *pos) {
  return static_cast<const OwnQPushButton *>(self)->OwnQPushButton::hitButton(
      *pos);
}

#endif  // QT_CONFIG(pushbutton)
#endif  // QT_CONFIG(pushbutton)
