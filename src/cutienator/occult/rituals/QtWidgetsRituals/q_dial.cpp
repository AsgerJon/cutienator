//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qdial.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(dial)
#if QT_CONFIG(dial)
#include <QtWidgets/qdial.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QDial may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDial : QDial {
  using QDial::event;
  using QDial::resizeEvent;
  using QDial::paintEvent;
  using QDial::mousePressEvent;
  using QDial::mouseReleaseEvent;
  using QDial::mouseMoveEvent;
  using QDial::sliderChange;
  using QDial::initStyleOption;
};

//  A QDial that Python can take functions over in. Every QDial
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dial)
typedef const QSize * (*CuteQDialCall0)(const void *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
typedef const QSize * (*CuteQDialCall1)(const void *, int *);
#endif  // QT_CONFIG(dial)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dial)
typedef bool (*CuteQDialCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(dial)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall3)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall4)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall6)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall7)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(abstractslider)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall8)(const void *, int, int *);
#endif  // QT_CONFIG(dial)
#endif  // QT_CONFIG(abstractslider)
#if QT_CONFIG(dial)
typedef void (*CuteQDialCall9)(const void *, QStyleOptionSlider *, int *);
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQDialCall10)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQDialCall11)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQDialCall12)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQDialCall13)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
typedef int (*CuteQDialCall14)(const void *, int *);
typedef void (*CuteQDialCall15)(const void *, bool, int *);
typedef int (*CuteQDialCall16)(const void *, int, int *);
typedef bool (*CuteQDialCall17)(const void *, int *);
typedef void * (*CuteQDialCall18)(const void *, int *);
typedef void (*CuteQDialCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDialCall20)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDialCall21)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDialCall22)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDialCall23)(const void *, QEnterEvent *, int *);
typedef void (*CuteQDialCall24)(const void *, QEvent *, int *);
typedef void (*CuteQDialCall25)(const void *, QMoveEvent *, int *);
typedef void (*CuteQDialCall26)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQDialCall27)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQDialCall28)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQDialCall29)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDialCall30)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDialCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDialCall32)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDialCall33)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQDialCall34)(const void *, QShowEvent *, int *);
typedef void (*CuteQDialCall35)(const void *, QHideEvent *, int *);
typedef bool (*CuteQDialCall36)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQDialCall37)(const void *, int, int *);
typedef void (*CuteQDialCall38)(const void *, QPainter *, int *);
typedef void * (*CuteQDialCall39)(const void *, QPoint *, int *);
typedef void * (*CuteQDialCall40)(const void *, int *);
typedef void (*CuteQDialCall41)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQDialCall42)(const void *, int, int *);
typedef bool (*CuteQDialCall43)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDialCall44)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDialCall45)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDialCall46)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDialCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDialCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDial : public QDial {
public:
  using QDial::QDial;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(abstractslider)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZN15QAbstractSlider12sliderChangeENS_12SliderChangeE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#endif  // QT_CONFIG(abstractslider)
#if QT_CONFIG(dial)
    if (!std::strcmp(key, "_ZNK5QDial15initStyleOptionEP18QStyleOptionSlider")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(dial)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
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
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[26] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[34] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(dial)
  //  QSize QDial::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDialCall0 cuteCall = reinterpret_cast<CuteQDialCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDial::sizeHint();
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(dial)
  //  QSize QDial::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDialCall1 cuteCall = reinterpret_cast<CuteQDialCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDial::minimumSizeHint();
  }
#endif  // QT_CONFIG(dial)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dial)
  //  bool QDial::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDialCall2 cuteCall = reinterpret_cast<CuteQDialCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDial::event(e);
  }
#endif  // QT_CONFIG(dial)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(dial)
  //  void QDial::resizeEvent(QResizeEvent *re)
  void resizeEvent(QResizeEvent *re) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDialCall3 cuteCall = reinterpret_cast<CuteQDialCall3>(taken[3]);
      cuteCall(this, re, &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::resizeEvent(re);
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(dial)
  //  void QDial::paintEvent(QPaintEvent *pe)
  void paintEvent(QPaintEvent *pe) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDialCall4 cuteCall = reinterpret_cast<CuteQDialCall4>(taken[4]);
      cuteCall(this, pe, &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::paintEvent(pe);
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(dial)
  //  void QDial::mousePressEvent(QMouseEvent *me)
  void mousePressEvent(QMouseEvent *me) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDialCall5 cuteCall = reinterpret_cast<CuteQDialCall5>(taken[5]);
      cuteCall(this, me, &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::mousePressEvent(me);
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(dial)
  //  void QDial::mouseReleaseEvent(QMouseEvent *me)
  void mouseReleaseEvent(QMouseEvent *me) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDialCall6 cuteCall = reinterpret_cast<CuteQDialCall6>(taken[6]);
      cuteCall(this, me, &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::mouseReleaseEvent(me);
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(dial)
  //  void QDial::mouseMoveEvent(QMouseEvent *me)
  void mouseMoveEvent(QMouseEvent *me) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDialCall7 cuteCall = reinterpret_cast<CuteQDialCall7>(taken[7]);
      cuteCall(this, me, &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::mouseMoveEvent(me);
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(abstractslider)
#if QT_CONFIG(dial)
  //  void QDial::sliderChange(SliderChange change)
  void sliderChange(QAbstractSlider::SliderChange change) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDialCall8 cuteCall = reinterpret_cast<CuteQDialCall8>(taken[8]);
      cuteCall(this, static_cast<int>(change), &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::sliderChange(change);
  }
#endif  // QT_CONFIG(dial)
#endif  // QT_CONFIG(abstractslider)

#if QT_CONFIG(dial)
  //  void QDial::initStyleOption(QStyleOptionSlider *option) const
  void initStyleOption(QStyleOptionSlider *option) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDialCall9 cuteCall = reinterpret_cast<CuteQDialCall9>(taken[9]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QDial::initStyleOption(option);
  }
#endif  // QT_CONFIG(dial)

#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::keyPressEvent(QKeyEvent *ev)
  void keyPressEvent(QKeyEvent *ev) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDialCall10 cuteCall = reinterpret_cast<CuteQDialCall10>(taken[10]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::keyPressEvent(ev);
  }
#endif  // QT_CONFIG(abstractslider)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDialCall11 cuteCall = reinterpret_cast<CuteQDialCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::timerEvent(a0);
  }
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::wheelEvent(QWheelEvent *e)
  void wheelEvent(QWheelEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDialCall12 cuteCall = reinterpret_cast<CuteQDialCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::wheelEvent(e);
  }
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDialCall13 cuteCall = reinterpret_cast<CuteQDialCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::changeEvent(e);
  }
#endif  // QT_CONFIG(abstractslider)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDialCall14 cuteCall = reinterpret_cast<CuteQDialCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDialCall15 cuteCall = reinterpret_cast<CuteQDialCall15>(taken[15]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDialCall16 cuteCall = reinterpret_cast<CuteQDialCall16>(taken[16]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDialCall17 cuteCall = reinterpret_cast<CuteQDialCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDialCall18 cuteCall = reinterpret_cast<CuteQDialCall18>(taken[18]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDialCall19 cuteCall = reinterpret_cast<CuteQDialCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDialCall20 cuteCall = reinterpret_cast<CuteQDialCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDialCall21 cuteCall = reinterpret_cast<CuteQDialCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDialCall22 cuteCall = reinterpret_cast<CuteQDialCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDialCall23 cuteCall = reinterpret_cast<CuteQDialCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDialCall24 cuteCall = reinterpret_cast<CuteQDialCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDialCall25 cuteCall = reinterpret_cast<CuteQDialCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDialCall26 cuteCall = reinterpret_cast<CuteQDialCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDialCall27 cuteCall = reinterpret_cast<CuteQDialCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDialCall28 cuteCall = reinterpret_cast<CuteQDialCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDialCall29 cuteCall = reinterpret_cast<CuteQDialCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDialCall30 cuteCall = reinterpret_cast<CuteQDialCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDialCall31 cuteCall = reinterpret_cast<CuteQDialCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQDialCall32 cuteCall = reinterpret_cast<CuteQDialCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDialCall33 cuteCall = reinterpret_cast<CuteQDialCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQDialCall34 cuteCall = reinterpret_cast<CuteQDialCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDialCall35 cuteCall = reinterpret_cast<CuteQDialCall35>(taken[35]);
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
      CuteQDialCall36 cuteCall = reinterpret_cast<CuteQDialCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDialCall37 cuteCall = reinterpret_cast<CuteQDialCall37>(taken[37]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDialCall38 cuteCall = reinterpret_cast<CuteQDialCall38>(taken[38]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQDialCall39 cuteCall = reinterpret_cast<CuteQDialCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDialCall40 cuteCall = reinterpret_cast<CuteQDialCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDialCall41 cuteCall = reinterpret_cast<CuteQDialCall41>(taken[41]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQDialCall42 cuteCall = reinterpret_cast<CuteQDialCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQDialCall43 cuteCall = reinterpret_cast<CuteQDialCall43>(taken[43]);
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
      CuteQDialCall44 cuteCall = reinterpret_cast<CuteQDialCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDialCall45 cuteCall = reinterpret_cast<CuteQDialCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDialCall46 cuteCall = reinterpret_cast<CuteQDialCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDialCall47 cuteCall = reinterpret_cast<CuteQDialCall47>(taken[47]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDialCall48 cuteCall = reinterpret_cast<CuteQDialCall48>(taken[48]);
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
    return cuteClassMeta ? cuteClassMeta : QDial::metaObject();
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
    return QDial::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDial::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK5QDial10metaObjectEv(const QDial *self) {
  return self->metaObject();
}

//  void *QDial::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN5QDial11qt_metacastEPKc(QDial *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDial::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN5QDial11qt_metacallEN11QMetaObject4CallEiPPv(
    QDial *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDial::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN5QDial2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QDial::tr(s, c, n));
}

//  QDial::QDial(QWidget *parent)
extern "C" Q_DECL_EXPORT
QDial *ritual_ZN5QDialC1EP7QWidget(QWidget *parent) {
  return new CuteQDial(parent);
}

//  QDial::~QDial()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDialD1Ev(QDial *self) {
  delete self;
}

//  bool QDial::wrapping() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QDial8wrappingEv(const QDial *self) {
  return self->wrapping();
}

//  int QDial::notchSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QDial9notchSizeEv(const QDial *self) {
  return self->notchSize();
}

//  void QDial::setNotchTarget(double target)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial14setNotchTargetEd(QDial *self, double target) {
  self->setNotchTarget(target);
}

//  qreal QDial::notchTarget() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK5QDial11notchTargetEv(const QDial *self) {
  return self->notchTarget();
}

//  bool QDial::notchesVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QDial14notchesVisibleEv(const QDial *self) {
  return self->notchesVisible();
}

//  QSize QDial::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QDial8sizeHintEv(const QDial *self) {
  return new QSize(self->sizeHint());
}

//  QSize QDial::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QDial15minimumSizeHintEv(const QDial *self) {
  return new QSize(self->minimumSizeHint());
}

//  void QDial::setNotchesVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial17setNotchesVisibleEb(QDial *self, bool visible) {
  self->setNotchesVisible(visible);
}

//  void QDial::setWrapping(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial11setWrappingEb(QDial *self, bool on) {
  self->setWrapping(on);
}

//  bool QDial::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN5QDial5eventEP6QEvent(QDial *self, QEvent *e) {
  return self->event(e);
}

//  void QDial::resizeEvent(QResizeEvent *re)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial11resizeEventEP12QResizeEvent(
    QDial *self,
    QResizeEvent *re) {
  self->resizeEvent(re);
}

//  void QDial::paintEvent(QPaintEvent *pe)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial10paintEventEP11QPaintEvent(
    QDial *self,
    QPaintEvent *pe) {
  self->paintEvent(pe);
}

//  void QDial::mousePressEvent(QMouseEvent *me)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial15mousePressEventEP11QMouseEvent(
    QDial *self,
    QMouseEvent *me) {
  self->mousePressEvent(me);
}

//  void QDial::mouseReleaseEvent(QMouseEvent *me)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial17mouseReleaseEventEP11QMouseEvent(
    QDial *self,
    QMouseEvent *me) {
  self->mouseReleaseEvent(me);
}

//  void QDial::mouseMoveEvent(QMouseEvent *me)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial14mouseMoveEventEP11QMouseEvent(
    QDial *self,
    QMouseEvent *me) {
  self->mouseMoveEvent(me);
}

//  void QDial::sliderChange(SliderChange change)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QDial12sliderChangeEN15QAbstractSlider12SliderChangeE(
    QDial *self,
    QAbstractSlider::SliderChange change) {
  self->sliderChange(change);
}

//  void QDial::initStyleOption(QStyleOptionSlider *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK5QDial15initStyleOptionEP18QStyleOptionSlider(
    const QDial *self,
    QStyleOptionSlider *option) {
  self->initStyleOption(option);
}

//  QDialPrivate *QDial::d_func()
extern "C" Q_DECL_EXPORT
QDialPrivate *ritual_ZN5QDial6d_funcEv(QDial *self) {
  return self->d_func();
}

//  const QDialPrivate *QDial::d_func() const
extern "C" Q_DECL_EXPORT
const QDialPrivate *ritual_ZNK5QDial6d_funcEv(const QDial *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQDial, for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDial(QDial *self, const char *key, void *call) {
  return static_cast<CuteQDial *>(self)->take(key, call);
}

//  the method list moc wrote for QDial, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDial() {
  return &QDial::staticMetaObject;
}

//  QSize QDial::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK5QDial8sizeHintEv(const QDial *self) {
  return new QSize(self->QDial::sizeHint());
}

//  QSize QDial::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK5QDial15minimumSizeHintEv(const QDial *self) {
  return new QSize(self->QDial::minimumSizeHint());
}

//  bool QDial::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN5QDial5eventEP6QEvent(QDial *self, QEvent *e) {
  return static_cast<OwnQDial *>(self)->OwnQDial::event(e);
}

//  void QDial::resizeEvent(QResizeEvent *re)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QDial11resizeEventEP12QResizeEvent(
    QDial *self,
    QResizeEvent *re) {
  static_cast<OwnQDial *>(self)->OwnQDial::resizeEvent(re);
}

//  void QDial::paintEvent(QPaintEvent *pe)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QDial10paintEventEP11QPaintEvent(
    QDial *self,
    QPaintEvent *pe) {
  static_cast<OwnQDial *>(self)->OwnQDial::paintEvent(pe);
}

//  void QDial::mousePressEvent(QMouseEvent *me)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QDial15mousePressEventEP11QMouseEvent(
    QDial *self,
    QMouseEvent *me) {
  static_cast<OwnQDial *>(self)->OwnQDial::mousePressEvent(me);
}

//  void QDial::mouseReleaseEvent(QMouseEvent *me)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QDial17mouseReleaseEventEP11QMouseEvent(
    QDial *self,
    QMouseEvent *me) {
  static_cast<OwnQDial *>(self)->OwnQDial::mouseReleaseEvent(me);
}

//  void QDial::mouseMoveEvent(QMouseEvent *me)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QDial14mouseMoveEventEP11QMouseEvent(
    QDial *self,
    QMouseEvent *me) {
  static_cast<OwnQDial *>(self)->OwnQDial::mouseMoveEvent(me);
}

//  void QDial::initStyleOption(QStyleOptionSlider *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK5QDial15initStyleOptionEP18QStyleOptionSlider(
    const QDial *self,
    QStyleOptionSlider *option) {
  static_cast<const OwnQDial *>(self)->OwnQDial::initStyleOption(option);
}

#endif  // QT_CONFIG(dial)
#endif  // QT_CONFIG(dial)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(dial)
#if QT_CONFIG(dial)

//  void QDial::sliderChange(SliderChange change)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QDial12sliderChangeEN15QAbstractSlider12SliderChangeE(
    QDial *self,
    QAbstractSlider::SliderChange change) {
  static_cast<OwnQDial *>(self)->OwnQDial::sliderChange(change);
}

#endif  // QT_CONFIG(dial)
#endif  // QT_CONFIG(dial)
