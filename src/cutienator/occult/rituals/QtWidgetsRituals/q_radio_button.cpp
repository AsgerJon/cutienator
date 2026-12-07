//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qradiobutton.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
#include <QtWidgets/qradiobutton.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QRadioButton may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRadioButton : QRadioButton {
  using QRadioButton::event;
  using QRadioButton::hitButton;
  using QRadioButton::paintEvent;
  using QRadioButton::mouseMoveEvent;
  using QRadioButton::initStyleOption;
};

//  A QRadioButton that Python can take functions over in. Every QRadioButton
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(radiobutton)
typedef const QSize * (*CuteQRadioButtonCall0)(const void *, int *);
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
typedef const QSize * (*CuteQRadioButtonCall1)(const void *, int *);
#endif  // QT_CONFIG(radiobutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(radiobutton)
typedef bool (*CuteQRadioButtonCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(radiobutton)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(radiobutton)
typedef bool (*CuteQRadioButtonCall3)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(radiobutton)
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(radiobutton)
typedef void (*CuteQRadioButtonCall4)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
typedef void (*CuteQRadioButtonCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
typedef void (*CuteQRadioButtonCall6)(const void *, QStyleOptionButton *, int *);
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall7)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall8)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall9)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall10)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall11)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall12)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall13)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall14)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall15)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQRadioButtonCall16)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQRadioButtonCall17)(const void *, int *);
typedef void (*CuteQRadioButtonCall18)(const void *, bool, int *);
typedef int (*CuteQRadioButtonCall19)(const void *, int, int *);
typedef bool (*CuteQRadioButtonCall20)(const void *, int *);
typedef void * (*CuteQRadioButtonCall21)(const void *, int *);
typedef void (*CuteQRadioButtonCall22)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQRadioButtonCall23)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQRadioButtonCall24)(const void *, QEnterEvent *, int *);
typedef void (*CuteQRadioButtonCall25)(const void *, QEvent *, int *);
typedef void (*CuteQRadioButtonCall26)(const void *, QMoveEvent *, int *);
typedef void (*CuteQRadioButtonCall27)(const void *, QResizeEvent *, int *);
typedef void (*CuteQRadioButtonCall28)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQRadioButtonCall29)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQRadioButtonCall30)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQRadioButtonCall31)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRadioButtonCall32)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRadioButtonCall33)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRadioButtonCall34)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQRadioButtonCall35)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQRadioButtonCall36)(const void *, QShowEvent *, int *);
typedef void (*CuteQRadioButtonCall37)(const void *, QHideEvent *, int *);
typedef bool (*CuteQRadioButtonCall38)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQRadioButtonCall39)(const void *, int, int *);
typedef void (*CuteQRadioButtonCall40)(const void *, QPainter *, int *);
typedef void * (*CuteQRadioButtonCall41)(const void *, QPoint *, int *);
typedef void * (*CuteQRadioButtonCall42)(const void *, int *);
typedef void (*CuteQRadioButtonCall43)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQRadioButtonCall44)(const void *, int, int *);
typedef bool (*CuteQRadioButtonCall45)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRadioButtonCall46)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRadioButtonCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRadioButtonCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRadioButtonCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRadioButtonCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRadioButton : public QRadioButton {
public:
  using QRadioButton::QRadioButton;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZNK15QAbstractButton9hitButtonERK6QPoint")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(radiobutton)
    if (!std::strcmp(key, "_ZNK12QRadioButton15initStyleOptionEP18QStyleOptionButton")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(radiobutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN15QAbstractButton13checkStateSetEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN15QAbstractButton14nextCheckStateEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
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

#if QT_CONFIG(radiobutton)
  //  QSize QRadioButton::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall0 cuteCall = reinterpret_cast<CuteQRadioButtonCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRadioButton::sizeHint();
  }
#endif  // QT_CONFIG(radiobutton)

#if QT_CONFIG(radiobutton)
  //  QSize QRadioButton::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall1 cuteCall = reinterpret_cast<CuteQRadioButtonCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRadioButton::minimumSizeHint();
  }
#endif  // QT_CONFIG(radiobutton)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(radiobutton)
  //  bool QRadioButton::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall2 cuteCall = reinterpret_cast<CuteQRadioButtonCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRadioButton::event(e);
  }
#endif  // QT_CONFIG(radiobutton)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(radiobutton)
  //  bool QRadioButton::hitButton(const QPoint &a0) const
  bool hitButton(const QPoint &a0) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall3 cuteCall = reinterpret_cast<CuteQRadioButtonCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRadioButton::hitButton(a0);
  }
#endif  // QT_CONFIG(radiobutton)
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(radiobutton)
  //  void QRadioButton::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall4 cuteCall = reinterpret_cast<CuteQRadioButtonCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QRadioButton::paintEvent(a0);
  }
#endif  // QT_CONFIG(radiobutton)

#if QT_CONFIG(radiobutton)
  //  void QRadioButton::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall5 cuteCall = reinterpret_cast<CuteQRadioButtonCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QRadioButton::mouseMoveEvent(a0);
  }
#endif  // QT_CONFIG(radiobutton)

#if QT_CONFIG(radiobutton)
  //  void QRadioButton::initStyleOption(QStyleOptionButton *button) const
  void initStyleOption(QStyleOptionButton *button) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall6 cuteCall = reinterpret_cast<CuteQRadioButtonCall6>(taken[6]);
      cuteCall(this, button, &cuteHandled);
      if (cuteHandled) return;
    }
    QRadioButton::initStyleOption(button);
  }
#endif  // QT_CONFIG(radiobutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::checkStateSet()
  void checkStateSet() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall7 cuteCall = reinterpret_cast<CuteQRadioButtonCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::checkStateSet();
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::nextCheckState()
  void nextCheckState() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall8 cuteCall = reinterpret_cast<CuteQRadioButtonCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::nextCheckState();
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::keyPressEvent(QKeyEvent *e)
  void keyPressEvent(QKeyEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall9 cuteCall = reinterpret_cast<CuteQRadioButtonCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::keyPressEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::keyReleaseEvent(QKeyEvent *e)
  void keyReleaseEvent(QKeyEvent *e) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall10 cuteCall = reinterpret_cast<CuteQRadioButtonCall10>(taken[10]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::keyReleaseEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mousePressEvent(QMouseEvent *e)
  void mousePressEvent(QMouseEvent *e) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall11 cuteCall = reinterpret_cast<CuteQRadioButtonCall11>(taken[11]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mousePressEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall12 cuteCall = reinterpret_cast<CuteQRadioButtonCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::mouseReleaseEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::focusInEvent(QFocusEvent *e)
  void focusInEvent(QFocusEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall13 cuteCall = reinterpret_cast<CuteQRadioButtonCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::focusInEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::focusOutEvent(QFocusEvent *e)
  void focusOutEvent(QFocusEvent *e) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall14 cuteCall = reinterpret_cast<CuteQRadioButtonCall14>(taken[14]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractButton::focusOutEvent(e);
  }
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
  //  void QAbstractButton::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall15 cuteCall = reinterpret_cast<CuteQRadioButtonCall15>(taken[15]);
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
      CuteQRadioButtonCall16 cuteCall = reinterpret_cast<CuteQRadioButtonCall16>(taken[16]);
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
      CuteQRadioButtonCall17 cuteCall = reinterpret_cast<CuteQRadioButtonCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall18 cuteCall = reinterpret_cast<CuteQRadioButtonCall18>(taken[18]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall19 cuteCall = reinterpret_cast<CuteQRadioButtonCall19>(taken[19]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall20 cuteCall = reinterpret_cast<CuteQRadioButtonCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall21 cuteCall = reinterpret_cast<CuteQRadioButtonCall21>(taken[21]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall22 cuteCall = reinterpret_cast<CuteQRadioButtonCall22>(taken[22]);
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
      CuteQRadioButtonCall23 cuteCall = reinterpret_cast<CuteQRadioButtonCall23>(taken[23]);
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
      CuteQRadioButtonCall24 cuteCall = reinterpret_cast<CuteQRadioButtonCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall25 cuteCall = reinterpret_cast<CuteQRadioButtonCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall26 cuteCall = reinterpret_cast<CuteQRadioButtonCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall27 cuteCall = reinterpret_cast<CuteQRadioButtonCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall28 cuteCall = reinterpret_cast<CuteQRadioButtonCall28>(taken[28]);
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
      CuteQRadioButtonCall29 cuteCall = reinterpret_cast<CuteQRadioButtonCall29>(taken[29]);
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
      CuteQRadioButtonCall30 cuteCall = reinterpret_cast<CuteQRadioButtonCall30>(taken[30]);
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
      CuteQRadioButtonCall31 cuteCall = reinterpret_cast<CuteQRadioButtonCall31>(taken[31]);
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
      CuteQRadioButtonCall32 cuteCall = reinterpret_cast<CuteQRadioButtonCall32>(taken[32]);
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
      CuteQRadioButtonCall33 cuteCall = reinterpret_cast<CuteQRadioButtonCall33>(taken[33]);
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
      CuteQRadioButtonCall34 cuteCall = reinterpret_cast<CuteQRadioButtonCall34>(taken[34]);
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
      CuteQRadioButtonCall35 cuteCall = reinterpret_cast<CuteQRadioButtonCall35>(taken[35]);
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
      CuteQRadioButtonCall36 cuteCall = reinterpret_cast<CuteQRadioButtonCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall37 cuteCall = reinterpret_cast<CuteQRadioButtonCall37>(taken[37]);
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
      CuteQRadioButtonCall38 cuteCall = reinterpret_cast<CuteQRadioButtonCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall39 cuteCall = reinterpret_cast<CuteQRadioButtonCall39>(taken[39]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall40 cuteCall = reinterpret_cast<CuteQRadioButtonCall40>(taken[40]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall41 cuteCall = reinterpret_cast<CuteQRadioButtonCall41>(taken[41]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall42 cuteCall = reinterpret_cast<CuteQRadioButtonCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall43 cuteCall = reinterpret_cast<CuteQRadioButtonCall43>(taken[43]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall44 cuteCall = reinterpret_cast<CuteQRadioButtonCall44>(taken[44]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQRadioButtonCall45 cuteCall = reinterpret_cast<CuteQRadioButtonCall45>(taken[45]);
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
      CuteQRadioButtonCall46 cuteCall = reinterpret_cast<CuteQRadioButtonCall46>(taken[46]);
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
      CuteQRadioButtonCall47 cuteCall = reinterpret_cast<CuteQRadioButtonCall47>(taken[47]);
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
      CuteQRadioButtonCall48 cuteCall = reinterpret_cast<CuteQRadioButtonCall48>(taken[48]);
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
      CuteQRadioButtonCall49 cuteCall = reinterpret_cast<CuteQRadioButtonCall49>(taken[49]);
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
      CuteQRadioButtonCall50 cuteCall = reinterpret_cast<CuteQRadioButtonCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : QRadioButton::metaObject();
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
    return QRadioButton::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRadioButton::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QRadioButton10metaObjectEv(
    const QRadioButton *self) {
  return self->metaObject();
}

//  void *QRadioButton::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QRadioButton11qt_metacastEPKc(
    QRadioButton *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRadioButton::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QRadioButton11qt_metacallEN11QMetaObject4CallEiPPv(
    QRadioButton *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRadioButton::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QRadioButton2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRadioButton::tr(s, c, n));
}

//  QRadioButton::QRadioButton(QWidget *parent)
extern "C" Q_DECL_EXPORT
QRadioButton *ritual_ZN12QRadioButtonC1EP7QWidget(QWidget *parent) {
  return new CuteQRadioButton(parent);
}

//  QRadioButton::QRadioButton(const QString &text, QWidget *parent)
extern "C" Q_DECL_EXPORT
QRadioButton *ritual_ZN12QRadioButtonC1ERK7QStringP7QWidget(
    const QString *text,
    QWidget *parent) {
  return new CuteQRadioButton(*text, parent);
}

//  QRadioButton::~QRadioButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRadioButtonD1Ev(QRadioButton *self) {
  delete self;
}

//  QSize QRadioButton::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QRadioButton8sizeHintEv(const QRadioButton *self) {
  return new QSize(self->sizeHint());
}

//  QSize QRadioButton::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QRadioButton15minimumSizeHintEv(
    const QRadioButton *self) {
  return new QSize(self->minimumSizeHint());
}

//  bool QRadioButton::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QRadioButton5eventEP6QEvent(QRadioButton *self, QEvent *e) {
  return self->event(e);
}

//  bool QRadioButton::hitButton(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QRadioButton9hitButtonERK6QPoint(
    const QRadioButton *self,
    const QPoint *a0) {
  return self->hitButton(*a0);
}

//  void QRadioButton::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRadioButton10paintEventEP11QPaintEvent(
    QRadioButton *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QRadioButton::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRadioButton14mouseMoveEventEP11QMouseEvent(
    QRadioButton *self,
    QMouseEvent *a0) {
  self->mouseMoveEvent(a0);
}

//  void QRadioButton::initStyleOption(QStyleOptionButton *button) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QRadioButton15initStyleOptionEP18QStyleOptionButton(
    const QRadioButton *self,
    QStyleOptionButton *button) {
  self->initStyleOption(button);
}

//  QRadioButtonPrivate *QRadioButton::d_func()
extern "C" Q_DECL_EXPORT
QRadioButtonPrivate *ritual_ZN12QRadioButton6d_funcEv(QRadioButton *self) {
  return self->d_func();
}

//  const QRadioButtonPrivate *QRadioButton::d_func() const
extern "C" Q_DECL_EXPORT
const QRadioButtonPrivate *ritual_ZNK12QRadioButton6d_funcEv(
    const QRadioButton *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQRadioButton, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRadioButton(
    QRadioButton *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRadioButton *>(self)->take(key, call);
}

//  the method list moc wrote for QRadioButton, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRadioButton() {
  return &QRadioButton::staticMetaObject;
}

//  QSize QRadioButton::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK12QRadioButton8sizeHintEv(const QRadioButton *self) {
  return new QSize(self->QRadioButton::sizeHint());
}

//  QSize QRadioButton::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK12QRadioButton15minimumSizeHintEv(
    const QRadioButton *self) {
  return new QSize(self->QRadioButton::minimumSizeHint());
}

//  bool QRadioButton::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QRadioButton5eventEP6QEvent(
    QRadioButton *self,
    QEvent *e) {
  return static_cast<OwnQRadioButton *>(self)->OwnQRadioButton::event(e);
}

//  bool QRadioButton::hitButton(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QRadioButton9hitButtonERK6QPoint(
    const QRadioButton *self,
    const QPoint *a0) {
  return static_cast<const OwnQRadioButton *>(self)->OwnQRadioButton::hitButton(
      *a0);
}

//  void QRadioButton::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QRadioButton10paintEventEP11QPaintEvent(
    QRadioButton *self,
    QPaintEvent *a0) {
  static_cast<OwnQRadioButton *>(self)->OwnQRadioButton::paintEvent(a0);
}

//  void QRadioButton::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QRadioButton14mouseMoveEventEP11QMouseEvent(
    QRadioButton *self,
    QMouseEvent *a0) {
  static_cast<OwnQRadioButton *>(self)->OwnQRadioButton::mouseMoveEvent(a0);
}

//  void QRadioButton::initStyleOption(QStyleOptionButton *button) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK12QRadioButton15initStyleOptionEP18QStyleOptionButton(
    const QRadioButton *self,
    QStyleOptionButton *button) {
  static_cast<const OwnQRadioButton *>(self)->OwnQRadioButton::initStyleOption(
      button);
}

#endif  // QT_CONFIG(radiobutton)
#endif  // QT_CONFIG(radiobutton)
