//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qslider.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(slider)
#if QT_CONFIG(slider)
#include <QtWidgets/qslider.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QSlider may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSlider : QSlider {
  using QSlider::paintEvent;
  using QSlider::mousePressEvent;
  using QSlider::mouseReleaseEvent;
  using QSlider::mouseMoveEvent;
  using QSlider::initStyleOption;
};

//  A QSlider that Python can take functions over in. Every QSlider
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(slider)
typedef const QSize * (*CuteQSliderCall0)(const void *, int *);
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
typedef const QSize * (*CuteQSliderCall1)(const void *, int *);
#endif  // QT_CONFIG(slider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(slider)
typedef bool (*CuteQSliderCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(slider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(slider)
typedef void (*CuteQSliderCall3)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
typedef void (*CuteQSliderCall4)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
typedef void (*CuteQSliderCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
typedef void (*CuteQSliderCall6)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
typedef void (*CuteQSliderCall7)(const void *, QStyleOptionSlider *, int *);
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQSliderCall8)(const void *, int, int *);
#endif  // QT_CONFIG(abstractslider)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQSliderCall9)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQSliderCall10)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQSliderCall11)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQSliderCall12)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
typedef int (*CuteQSliderCall13)(const void *, int *);
typedef void (*CuteQSliderCall14)(const void *, bool, int *);
typedef int (*CuteQSliderCall15)(const void *, int, int *);
typedef bool (*CuteQSliderCall16)(const void *, int *);
typedef void * (*CuteQSliderCall17)(const void *, int *);
typedef void (*CuteQSliderCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQSliderCall19)(const void *, QKeyEvent *, int *);
typedef void (*CuteQSliderCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQSliderCall21)(const void *, QFocusEvent *, int *);
typedef void (*CuteQSliderCall22)(const void *, QEnterEvent *, int *);
typedef void (*CuteQSliderCall23)(const void *, QEvent *, int *);
typedef void (*CuteQSliderCall24)(const void *, QMoveEvent *, int *);
typedef void (*CuteQSliderCall25)(const void *, QResizeEvent *, int *);
typedef void (*CuteQSliderCall26)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQSliderCall27)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQSliderCall28)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQSliderCall29)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSliderCall30)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSliderCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSliderCall32)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSliderCall33)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQSliderCall34)(const void *, QShowEvent *, int *);
typedef void (*CuteQSliderCall35)(const void *, QHideEvent *, int *);
typedef bool (*CuteQSliderCall36)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQSliderCall37)(const void *, int, int *);
typedef void (*CuteQSliderCall38)(const void *, QPainter *, int *);
typedef void * (*CuteQSliderCall39)(const void *, QPoint *, int *);
typedef void * (*CuteQSliderCall40)(const void *, int *);
typedef void (*CuteQSliderCall41)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQSliderCall42)(const void *, int, int *);
typedef bool (*CuteQSliderCall43)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSliderCall44)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSliderCall45)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSliderCall46)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSliderCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSliderCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSlider : public QSlider {
public:
  using QSlider::QSlider;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK7QSlider15initStyleOptionEP18QStyleOptionSlider")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN15QAbstractSlider12sliderChangeENS_12SliderChangeE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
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

#if QT_CONFIG(slider)
  //  QSize QSlider::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSliderCall0 cuteCall = reinterpret_cast<CuteQSliderCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSlider::sizeHint();
  }
#endif  // QT_CONFIG(slider)

#if QT_CONFIG(slider)
  //  QSize QSlider::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSliderCall1 cuteCall = reinterpret_cast<CuteQSliderCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSlider::minimumSizeHint();
  }
#endif  // QT_CONFIG(slider)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(slider)
  //  bool QSlider::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSliderCall2 cuteCall = reinterpret_cast<CuteQSliderCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSlider::event(event);
  }
#endif  // QT_CONFIG(slider)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(slider)
  //  void QSlider::paintEvent(QPaintEvent *ev)
  void paintEvent(QPaintEvent *ev) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSliderCall3 cuteCall = reinterpret_cast<CuteQSliderCall3>(taken[3]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QSlider::paintEvent(ev);
  }
#endif  // QT_CONFIG(slider)

#if QT_CONFIG(slider)
  //  void QSlider::mousePressEvent(QMouseEvent *ev)
  void mousePressEvent(QMouseEvent *ev) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSliderCall4 cuteCall = reinterpret_cast<CuteQSliderCall4>(taken[4]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QSlider::mousePressEvent(ev);
  }
#endif  // QT_CONFIG(slider)

#if QT_CONFIG(slider)
  //  void QSlider::mouseReleaseEvent(QMouseEvent *ev)
  void mouseReleaseEvent(QMouseEvent *ev) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSliderCall5 cuteCall = reinterpret_cast<CuteQSliderCall5>(taken[5]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QSlider::mouseReleaseEvent(ev);
  }
#endif  // QT_CONFIG(slider)

#if QT_CONFIG(slider)
  //  void QSlider::mouseMoveEvent(QMouseEvent *ev)
  void mouseMoveEvent(QMouseEvent *ev) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSliderCall6 cuteCall = reinterpret_cast<CuteQSliderCall6>(taken[6]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QSlider::mouseMoveEvent(ev);
  }
#endif  // QT_CONFIG(slider)

#if QT_CONFIG(slider)
  //  void QSlider::initStyleOption(QStyleOptionSlider *option) const
  void initStyleOption(QStyleOptionSlider *option) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSliderCall7 cuteCall = reinterpret_cast<CuteQSliderCall7>(taken[7]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QSlider::initStyleOption(option);
  }
#endif  // QT_CONFIG(slider)

#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::sliderChange(SliderChange change)
  void sliderChange(QAbstractSlider::SliderChange change) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSliderCall8 cuteCall = reinterpret_cast<CuteQSliderCall8>(taken[8]);
      cuteCall(this, static_cast<int>(change), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::sliderChange(change);
  }
#endif  // QT_CONFIG(abstractslider)

#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::keyPressEvent(QKeyEvent *ev)
  void keyPressEvent(QKeyEvent *ev) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSliderCall9 cuteCall = reinterpret_cast<CuteQSliderCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSliderCall10 cuteCall = reinterpret_cast<CuteQSliderCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSliderCall11 cuteCall = reinterpret_cast<CuteQSliderCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSliderCall12 cuteCall = reinterpret_cast<CuteQSliderCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::changeEvent(e);
  }
#endif  // QT_CONFIG(abstractslider)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSliderCall13 cuteCall = reinterpret_cast<CuteQSliderCall13>(taken[13]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSliderCall14 cuteCall = reinterpret_cast<CuteQSliderCall14>(taken[14]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSliderCall15 cuteCall = reinterpret_cast<CuteQSliderCall15>(taken[15]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSliderCall16 cuteCall = reinterpret_cast<CuteQSliderCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSliderCall17 cuteCall = reinterpret_cast<CuteQSliderCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSliderCall18 cuteCall = reinterpret_cast<CuteQSliderCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSliderCall19 cuteCall = reinterpret_cast<CuteQSliderCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSliderCall20 cuteCall = reinterpret_cast<CuteQSliderCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSliderCall21 cuteCall = reinterpret_cast<CuteQSliderCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSliderCall22 cuteCall = reinterpret_cast<CuteQSliderCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSliderCall23 cuteCall = reinterpret_cast<CuteQSliderCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSliderCall24 cuteCall = reinterpret_cast<CuteQSliderCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSliderCall25 cuteCall = reinterpret_cast<CuteQSliderCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQSliderCall26 cuteCall = reinterpret_cast<CuteQSliderCall26>(taken[26]);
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
      CuteQSliderCall27 cuteCall = reinterpret_cast<CuteQSliderCall27>(taken[27]);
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
      CuteQSliderCall28 cuteCall = reinterpret_cast<CuteQSliderCall28>(taken[28]);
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
      CuteQSliderCall29 cuteCall = reinterpret_cast<CuteQSliderCall29>(taken[29]);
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
      CuteQSliderCall30 cuteCall = reinterpret_cast<CuteQSliderCall30>(taken[30]);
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
      CuteQSliderCall31 cuteCall = reinterpret_cast<CuteQSliderCall31>(taken[31]);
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
      CuteQSliderCall32 cuteCall = reinterpret_cast<CuteQSliderCall32>(taken[32]);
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
      CuteQSliderCall33 cuteCall = reinterpret_cast<CuteQSliderCall33>(taken[33]);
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
      CuteQSliderCall34 cuteCall = reinterpret_cast<CuteQSliderCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQSliderCall35 cuteCall = reinterpret_cast<CuteQSliderCall35>(taken[35]);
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
      CuteQSliderCall36 cuteCall = reinterpret_cast<CuteQSliderCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQSliderCall37 cuteCall = reinterpret_cast<CuteQSliderCall37>(taken[37]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQSliderCall38 cuteCall = reinterpret_cast<CuteQSliderCall38>(taken[38]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQSliderCall39 cuteCall = reinterpret_cast<CuteQSliderCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQSliderCall40 cuteCall = reinterpret_cast<CuteQSliderCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQSliderCall41 cuteCall = reinterpret_cast<CuteQSliderCall41>(taken[41]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQSliderCall42 cuteCall = reinterpret_cast<CuteQSliderCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQSliderCall43 cuteCall = reinterpret_cast<CuteQSliderCall43>(taken[43]);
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
      CuteQSliderCall44 cuteCall = reinterpret_cast<CuteQSliderCall44>(taken[44]);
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
      CuteQSliderCall45 cuteCall = reinterpret_cast<CuteQSliderCall45>(taken[45]);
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
      CuteQSliderCall46 cuteCall = reinterpret_cast<CuteQSliderCall46>(taken[46]);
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
      CuteQSliderCall47 cuteCall = reinterpret_cast<CuteQSliderCall47>(taken[47]);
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
      CuteQSliderCall48 cuteCall = reinterpret_cast<CuteQSliderCall48>(taken[48]);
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
    return cuteClassMeta ? cuteClassMeta : QSlider::metaObject();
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
    return QSlider::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSlider::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QSlider10metaObjectEv(const QSlider *self) {
  return self->metaObject();
}

//  void *QSlider::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QSlider11qt_metacastEPKc(QSlider *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSlider::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QSlider11qt_metacallEN11QMetaObject4CallEiPPv(
    QSlider *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSlider::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QSlider2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QSlider::tr(s, c, n));
}

//  QSlider::QSlider(QWidget *parent)
extern "C" Q_DECL_EXPORT
QSlider *ritual_ZN7QSliderC1EP7QWidget(QWidget *parent) {
  return new CuteQSlider(parent);
}

//  QSlider::QSlider(Qt::Orientation orientation, QWidget *parent)
extern "C" Q_DECL_EXPORT
QSlider *ritual_ZN7QSliderC1EN2Qt11OrientationEP7QWidget(
    Qt::Orientation orientation,
    QWidget *parent) {
  return new CuteQSlider(orientation, parent);
}

//  QSlider::~QSlider()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSliderD1Ev(QSlider *self) {
  delete self;
}

//  QSize QSlider::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QSlider8sizeHintEv(const QSlider *self) {
  return new QSize(self->sizeHint());
}

//  QSize QSlider::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QSlider15minimumSizeHintEv(const QSlider *self) {
  return new QSize(self->minimumSizeHint());
}

//  void QSlider::setTickPosition(TickPosition position)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSlider15setTickPositionENS_12TickPositionE(
    QSlider *self,
    QSlider::TickPosition position) {
  self->setTickPosition(position);
}

//  TickPosition QSlider::tickPosition() const
extern "C" Q_DECL_EXPORT
QSlider::TickPosition ritual_ZNK7QSlider12tickPositionEv(
    const QSlider *self) {
  return self->tickPosition();
}

//  void QSlider::setTickInterval(int ti)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSlider15setTickIntervalEi(QSlider *self, int ti) {
  self->setTickInterval(ti);
}

//  int QSlider::tickInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSlider12tickIntervalEv(const QSlider *self) {
  return self->tickInterval();
}

//  bool QSlider::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QSlider5eventEP6QEvent(QSlider *self, QEvent *event) {
  return self->event(event);
}

//  void QSlider::paintEvent(QPaintEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSlider10paintEventEP11QPaintEvent(
    QSlider *self,
    QPaintEvent *ev) {
  self->paintEvent(ev);
}

//  void QSlider::mousePressEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSlider15mousePressEventEP11QMouseEvent(
    QSlider *self,
    QMouseEvent *ev) {
  self->mousePressEvent(ev);
}

//  void QSlider::mouseReleaseEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSlider17mouseReleaseEventEP11QMouseEvent(
    QSlider *self,
    QMouseEvent *ev) {
  self->mouseReleaseEvent(ev);
}

//  void QSlider::mouseMoveEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSlider14mouseMoveEventEP11QMouseEvent(
    QSlider *self,
    QMouseEvent *ev) {
  self->mouseMoveEvent(ev);
}

//  void QSlider::initStyleOption(QStyleOptionSlider *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QSlider15initStyleOptionEP18QStyleOptionSlider(
    const QSlider *self,
    QStyleOptionSlider *option) {
  self->initStyleOption(option);
}

//  QSliderPrivate *QSlider::d_func()
extern "C" Q_DECL_EXPORT
QSliderPrivate *ritual_ZN7QSlider6d_funcEv(QSlider *self) {
  return self->d_func();
}

//  const QSliderPrivate *QSlider::d_func() const
extern "C" Q_DECL_EXPORT
const QSliderPrivate *ritual_ZNK7QSlider6d_funcEv(const QSlider *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQSlider, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSlider(QSlider *self, const char *key, void *call) {
  return static_cast<CuteQSlider *>(self)->take(key, call);
}

//  the method list moc wrote for QSlider, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSlider() {
  return &QSlider::staticMetaObject;
}

//  QSize QSlider::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK7QSlider8sizeHintEv(const QSlider *self) {
  return new QSize(self->QSlider::sizeHint());
}

//  QSize QSlider::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK7QSlider15minimumSizeHintEv(const QSlider *self) {
  return new QSize(self->QSlider::minimumSizeHint());
}

//  bool QSlider::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QSlider5eventEP6QEvent(QSlider *self, QEvent *event) {
  return self->QSlider::event(event);
}

//  void QSlider::paintEvent(QPaintEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QSlider10paintEventEP11QPaintEvent(
    QSlider *self,
    QPaintEvent *ev) {
  static_cast<OwnQSlider *>(self)->OwnQSlider::paintEvent(ev);
}

//  void QSlider::mousePressEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QSlider15mousePressEventEP11QMouseEvent(
    QSlider *self,
    QMouseEvent *ev) {
  static_cast<OwnQSlider *>(self)->OwnQSlider::mousePressEvent(ev);
}

//  void QSlider::mouseReleaseEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QSlider17mouseReleaseEventEP11QMouseEvent(
    QSlider *self,
    QMouseEvent *ev) {
  static_cast<OwnQSlider *>(self)->OwnQSlider::mouseReleaseEvent(ev);
}

//  void QSlider::mouseMoveEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QSlider14mouseMoveEventEP11QMouseEvent(
    QSlider *self,
    QMouseEvent *ev) {
  static_cast<OwnQSlider *>(self)->OwnQSlider::mouseMoveEvent(ev);
}

//  void QSlider::initStyleOption(QStyleOptionSlider *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK7QSlider15initStyleOptionEP18QStyleOptionSlider(
    const QSlider *self,
    QStyleOptionSlider *option) {
  static_cast<const OwnQSlider *>(self)->OwnQSlider::initStyleOption(option);
}

#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(slider)
