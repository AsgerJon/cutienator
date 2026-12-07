//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qabstractslider.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(abstractslider)
#if QT_CONFIG(abstractslider)
#include <QtWidgets/qabstractslider.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QAbstractSlider may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractSlider : QAbstractSlider {
  using QAbstractSlider::event;
  using QAbstractSlider::sliderChange;
  using QAbstractSlider::keyPressEvent;
  using QAbstractSlider::timerEvent;
  using QAbstractSlider::wheelEvent;
  using QAbstractSlider::changeEvent;
};

//  A QAbstractSlider that Python can take functions over in. Every QAbstractSlider
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
typedef bool (*CuteQAbstractSliderCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQAbstractSliderCall1)(const void *, int, int *);
#endif  // QT_CONFIG(abstractslider)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQAbstractSliderCall2)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQAbstractSliderCall3)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQAbstractSliderCall4)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
typedef void (*CuteQAbstractSliderCall5)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(abstractslider)
typedef int (*CuteQAbstractSliderCall6)(const void *, int *);
typedef void (*CuteQAbstractSliderCall7)(const void *, bool, int *);
typedef const QSize * (*CuteQAbstractSliderCall8)(const void *, int *);
typedef const QSize * (*CuteQAbstractSliderCall9)(const void *, int *);
typedef int (*CuteQAbstractSliderCall10)(const void *, int, int *);
typedef bool (*CuteQAbstractSliderCall11)(const void *, int *);
typedef void * (*CuteQAbstractSliderCall12)(const void *, int *);
typedef void (*CuteQAbstractSliderCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQAbstractSliderCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQAbstractSliderCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQAbstractSliderCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQAbstractSliderCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQAbstractSliderCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQAbstractSliderCall19)(const void *, QFocusEvent *, int *);
typedef void (*CuteQAbstractSliderCall20)(const void *, QEnterEvent *, int *);
typedef void (*CuteQAbstractSliderCall21)(const void *, QEvent *, int *);
typedef void (*CuteQAbstractSliderCall22)(const void *, QPaintEvent *, int *);
typedef void (*CuteQAbstractSliderCall23)(const void *, QMoveEvent *, int *);
typedef void (*CuteQAbstractSliderCall24)(const void *, QResizeEvent *, int *);
typedef void (*CuteQAbstractSliderCall25)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQAbstractSliderCall26)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQAbstractSliderCall27)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQAbstractSliderCall28)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractSliderCall29)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractSliderCall30)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractSliderCall31)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractSliderCall32)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQAbstractSliderCall33)(const void *, QShowEvent *, int *);
typedef void (*CuteQAbstractSliderCall34)(const void *, QHideEvent *, int *);
typedef bool (*CuteQAbstractSliderCall35)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQAbstractSliderCall36)(const void *, int, int *);
typedef void (*CuteQAbstractSliderCall37)(const void *, QPainter *, int *);
typedef void * (*CuteQAbstractSliderCall38)(const void *, QPoint *, int *);
typedef void * (*CuteQAbstractSliderCall39)(const void *, int *);
typedef void (*CuteQAbstractSliderCall40)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQAbstractSliderCall41)(const void *, int, int *);
typedef bool (*CuteQAbstractSliderCall42)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractSliderCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSliderCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSliderCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSliderCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSliderCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractSlider : public QAbstractSlider {
public:
  using QAbstractSlider::QAbstractSlider;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN15QAbstractSlider12sliderChangeENS_12SliderChangeE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractslider)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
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
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[25] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[42] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(abstractslider)
  //  bool QAbstractSlider::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall0 cuteCall = reinterpret_cast<CuteQAbstractSliderCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSlider::event(e);
  }
#endif  // QT_CONFIG(abstractslider)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::sliderChange(SliderChange change)
  void sliderChange(QAbstractSlider::SliderChange change) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall1 cuteCall = reinterpret_cast<CuteQAbstractSliderCall1>(taken[1]);
      cuteCall(this, static_cast<int>(change), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::sliderChange(change);
  }
#endif  // QT_CONFIG(abstractslider)

#if QT_CONFIG(abstractslider)
  //  void QAbstractSlider::keyPressEvent(QKeyEvent *ev)
  void keyPressEvent(QKeyEvent *ev) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall2 cuteCall = reinterpret_cast<CuteQAbstractSliderCall2>(taken[2]);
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
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall3 cuteCall = reinterpret_cast<CuteQAbstractSliderCall3>(taken[3]);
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
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall4 cuteCall = reinterpret_cast<CuteQAbstractSliderCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall5 cuteCall = reinterpret_cast<CuteQAbstractSliderCall5>(taken[5]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSlider::changeEvent(e);
  }
#endif  // QT_CONFIG(abstractslider)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall6 cuteCall = reinterpret_cast<CuteQAbstractSliderCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall7 cuteCall = reinterpret_cast<CuteQAbstractSliderCall7>(taken[7]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall8 cuteCall = reinterpret_cast<CuteQAbstractSliderCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall9 cuteCall = reinterpret_cast<CuteQAbstractSliderCall9>(taken[9]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall10 cuteCall = reinterpret_cast<CuteQAbstractSliderCall10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall11 cuteCall = reinterpret_cast<CuteQAbstractSliderCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall12 cuteCall = reinterpret_cast<CuteQAbstractSliderCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall13 cuteCall = reinterpret_cast<CuteQAbstractSliderCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall14 cuteCall = reinterpret_cast<CuteQAbstractSliderCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall15 cuteCall = reinterpret_cast<CuteQAbstractSliderCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall16 cuteCall = reinterpret_cast<CuteQAbstractSliderCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall17 cuteCall = reinterpret_cast<CuteQAbstractSliderCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall18 cuteCall = reinterpret_cast<CuteQAbstractSliderCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall19 cuteCall = reinterpret_cast<CuteQAbstractSliderCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall20 cuteCall = reinterpret_cast<CuteQAbstractSliderCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall21 cuteCall = reinterpret_cast<CuteQAbstractSliderCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall22 cuteCall = reinterpret_cast<CuteQAbstractSliderCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall23 cuteCall = reinterpret_cast<CuteQAbstractSliderCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall24 cuteCall = reinterpret_cast<CuteQAbstractSliderCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall25 cuteCall = reinterpret_cast<CuteQAbstractSliderCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall26 cuteCall = reinterpret_cast<CuteQAbstractSliderCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall27 cuteCall = reinterpret_cast<CuteQAbstractSliderCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall28 cuteCall = reinterpret_cast<CuteQAbstractSliderCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall29 cuteCall = reinterpret_cast<CuteQAbstractSliderCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall30 cuteCall = reinterpret_cast<CuteQAbstractSliderCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall31 cuteCall = reinterpret_cast<CuteQAbstractSliderCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall32 cuteCall = reinterpret_cast<CuteQAbstractSliderCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall33 cuteCall = reinterpret_cast<CuteQAbstractSliderCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall34 cuteCall = reinterpret_cast<CuteQAbstractSliderCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall35 cuteCall = reinterpret_cast<CuteQAbstractSliderCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall36 cuteCall = reinterpret_cast<CuteQAbstractSliderCall36>(taken[36]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall37 cuteCall = reinterpret_cast<CuteQAbstractSliderCall37>(taken[37]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall38 cuteCall = reinterpret_cast<CuteQAbstractSliderCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall39 cuteCall = reinterpret_cast<CuteQAbstractSliderCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall40 cuteCall = reinterpret_cast<CuteQAbstractSliderCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall41 cuteCall = reinterpret_cast<CuteQAbstractSliderCall41>(taken[41]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall42 cuteCall = reinterpret_cast<CuteQAbstractSliderCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall43 cuteCall = reinterpret_cast<CuteQAbstractSliderCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQAbstractSliderCall44 cuteCall = reinterpret_cast<CuteQAbstractSliderCall44>(taken[44]);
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
      CuteQAbstractSliderCall45 cuteCall = reinterpret_cast<CuteQAbstractSliderCall45>(taken[45]);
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
      CuteQAbstractSliderCall46 cuteCall = reinterpret_cast<CuteQAbstractSliderCall46>(taken[46]);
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
      CuteQAbstractSliderCall47 cuteCall = reinterpret_cast<CuteQAbstractSliderCall47>(taken[47]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractSlider::metaObject();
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
    return QAbstractSlider::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractSlider::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QAbstractSlider10metaObjectEv(
    const QAbstractSlider *self) {
  return self->metaObject();
}

//  void *QAbstractSlider::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QAbstractSlider11qt_metacastEPKc(
    QAbstractSlider *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractSlider::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QAbstractSlider11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractSlider *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractSlider::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QAbstractSlider2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractSlider::tr(s, c, n));
}

//  QAbstractSlider::QAbstractSlider(QWidget *parent)
extern "C" Q_DECL_EXPORT
QAbstractSlider *ritual_ZN15QAbstractSliderC1EP7QWidget(QWidget *parent) {
  return new CuteQAbstractSlider(parent);
}

//  QAbstractSlider::~QAbstractSlider()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSliderD1Ev(QAbstractSlider *self) {
  delete self;
}

//  Qt::Orientation QAbstractSlider::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK15QAbstractSlider11orientationEv(
    const QAbstractSlider *self) {
  return self->orientation();
}

//  void QAbstractSlider::setMinimum(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider10setMinimumEi(
    QAbstractSlider *self,
    int a0) {
  self->setMinimum(a0);
}

//  int QAbstractSlider::minimum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSlider7minimumEv(const QAbstractSlider *self) {
  return self->minimum();
}

//  void QAbstractSlider::setMaximum(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider10setMaximumEi(
    QAbstractSlider *self,
    int a0) {
  self->setMaximum(a0);
}

//  int QAbstractSlider::maximum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSlider7maximumEv(const QAbstractSlider *self) {
  return self->maximum();
}

//  void QAbstractSlider::setSingleStep(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider13setSingleStepEi(
    QAbstractSlider *self,
    int a0) {
  self->setSingleStep(a0);
}

//  int QAbstractSlider::singleStep() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSlider10singleStepEv(const QAbstractSlider *self) {
  return self->singleStep();
}

//  void QAbstractSlider::setPageStep(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider11setPageStepEi(
    QAbstractSlider *self,
    int a0) {
  self->setPageStep(a0);
}

//  int QAbstractSlider::pageStep() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSlider8pageStepEv(const QAbstractSlider *self) {
  return self->pageStep();
}

//  void QAbstractSlider::setTracking(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider11setTrackingEb(
    QAbstractSlider *self,
    bool enable) {
  self->setTracking(enable);
}

//  bool QAbstractSlider::hasTracking() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSlider11hasTrackingEv(
    const QAbstractSlider *self) {
  return self->hasTracking();
}

//  void QAbstractSlider::setSliderDown(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider13setSliderDownEb(
    QAbstractSlider *self,
    bool a0) {
  self->setSliderDown(a0);
}

//  bool QAbstractSlider::isSliderDown() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSlider12isSliderDownEv(
    const QAbstractSlider *self) {
  return self->isSliderDown();
}

//  void QAbstractSlider::setSliderPosition(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider17setSliderPositionEi(
    QAbstractSlider *self,
    int a0) {
  self->setSliderPosition(a0);
}

//  int QAbstractSlider::sliderPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSlider14sliderPositionEv(
    const QAbstractSlider *self) {
  return self->sliderPosition();
}

//  void QAbstractSlider::setInvertedAppearance(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider21setInvertedAppearanceEb(
    QAbstractSlider *self,
    bool a0) {
  self->setInvertedAppearance(a0);
}

//  bool QAbstractSlider::invertedAppearance() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSlider18invertedAppearanceEv(
    const QAbstractSlider *self) {
  return self->invertedAppearance();
}

//  void QAbstractSlider::setInvertedControls(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider19setInvertedControlsEb(
    QAbstractSlider *self,
    bool a0) {
  self->setInvertedControls(a0);
}

//  bool QAbstractSlider::invertedControls() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSlider16invertedControlsEv(
    const QAbstractSlider *self) {
  return self->invertedControls();
}

//  int QAbstractSlider::value() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSlider5valueEv(const QAbstractSlider *self) {
  return self->value();
}

//  void QAbstractSlider::triggerAction(SliderAction action)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider13triggerActionENS_12SliderActionE(
    QAbstractSlider *self,
    QAbstractSlider::SliderAction action) {
  self->triggerAction(action);
}

//  void QAbstractSlider::setValue(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider8setValueEi(QAbstractSlider *self, int a0) {
  self->setValue(a0);
}

//  void QAbstractSlider::setOrientation(Qt::Orientation a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider14setOrientationEN2Qt11OrientationE(
    QAbstractSlider *self,
    Qt::Orientation a0) {
  self->setOrientation(a0);
}

//  void QAbstractSlider::setRange(int min, int max)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider8setRangeEii(
    QAbstractSlider *self,
    int min,
    int max) {
  self->setRange(min, max);
}

//  void QAbstractSlider::valueChanged(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider12valueChangedEi(
    QAbstractSlider *self,
    int value) {
  self->valueChanged(value);
}

//  void QAbstractSlider::sliderPressed()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider13sliderPressedEv(QAbstractSlider *self) {
  self->sliderPressed();
}

//  void QAbstractSlider::sliderMoved(int position)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider11sliderMovedEi(
    QAbstractSlider *self,
    int position) {
  self->sliderMoved(position);
}

//  void QAbstractSlider::sliderReleased()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider14sliderReleasedEv(QAbstractSlider *self) {
  self->sliderReleased();
}

//  void QAbstractSlider::rangeChanged(int min, int max)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider12rangeChangedEii(
    QAbstractSlider *self,
    int min,
    int max) {
  self->rangeChanged(min, max);
}

//  void QAbstractSlider::actionTriggered(int action)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider15actionTriggeredEi(
    QAbstractSlider *self,
    int action) {
  self->actionTriggered(action);
}

//  bool QAbstractSlider::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QAbstractSlider5eventEP6QEvent(
    QAbstractSlider *self,
    QEvent *e) {
  return self->event(e);
}

//  void QAbstractSlider::setRepeatAction(SliderAction action, int
//      thresholdTime, int repeatTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider15setRepeatActionENS_12SliderActionEii(
    QAbstractSlider *self,
    QAbstractSlider::SliderAction action,
    int thresholdTime,
    int repeatTime) {
  self->setRepeatAction(action, thresholdTime, repeatTime);
}

//  SliderAction QAbstractSlider::repeatAction() const
extern "C" Q_DECL_EXPORT
QAbstractSlider::SliderAction ritual_ZNK15QAbstractSlider12repeatActionEv(
    const QAbstractSlider *self) {
  return self->repeatAction();
}

//  void QAbstractSlider::sliderChange(SliderChange change)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider12sliderChangeENS_12SliderChangeE(
    QAbstractSlider *self,
    QAbstractSlider::SliderChange change) {
  self->sliderChange(change);
}

//  void QAbstractSlider::keyPressEvent(QKeyEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider13keyPressEventEP9QKeyEvent(
    QAbstractSlider *self,
    QKeyEvent *ev) {
  self->keyPressEvent(ev);
}

//  void QAbstractSlider::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider10timerEventEP11QTimerEvent(
    QAbstractSlider *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

#if QT_CONFIG(wheelevent)
//  void QAbstractSlider::wheelEvent(QWheelEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider10wheelEventEP11QWheelEvent(
    QAbstractSlider *self,
    QWheelEvent *e) {
  self->wheelEvent(e);
}
#endif  // QT_CONFIG(wheelevent)

//  void QAbstractSlider::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSlider11changeEventEP6QEvent(
    QAbstractSlider *self,
    QEvent *e) {
  self->changeEvent(e);
}

//  QAbstractSlider::QAbstractSlider(QAbstractSliderPrivate &dd, QWidget
//      *parent)
extern "C" Q_DECL_EXPORT
QAbstractSlider *ritual_ZN15QAbstractSliderC1ER22QAbstractSliderPrivateP7QWidget(
    QAbstractSliderPrivate *dd,
    QWidget *parent) {
  return new CuteQAbstractSlider(*dd, parent);
}

//  QAbstractSliderPrivate *QAbstractSlider::d_func()
extern "C" Q_DECL_EXPORT
QAbstractSliderPrivate *ritual_ZN15QAbstractSlider6d_funcEv(
    QAbstractSlider *self) {
  return self->d_func();
}

//  const QAbstractSliderPrivate *QAbstractSlider::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractSliderPrivate *ritual_ZNK15QAbstractSlider6d_funcEv(
    const QAbstractSlider *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAbstractSlider, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractSlider(
    QAbstractSlider *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractSlider *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractSlider, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractSlider() {
  return &QAbstractSlider::staticMetaObject;
}

//  bool QAbstractSlider::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QAbstractSlider5eventEP6QEvent(
    QAbstractSlider *self,
    QEvent *e) {
  return static_cast<OwnQAbstractSlider *>(self)->OwnQAbstractSlider::event(
      e);
}

//  void QAbstractSlider::keyPressEvent(QKeyEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSlider13keyPressEventEP9QKeyEvent(
    QAbstractSlider *self,
    QKeyEvent *ev) {
  static_cast<OwnQAbstractSlider *>(self)->OwnQAbstractSlider::keyPressEvent(
      ev);
}

//  void QAbstractSlider::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSlider10timerEventEP11QTimerEvent(
    QAbstractSlider *self,
    QTimerEvent *a0) {
  static_cast<OwnQAbstractSlider *>(self)->OwnQAbstractSlider::timerEvent(
      a0);
}

#if QT_CONFIG(wheelevent)
//  void QAbstractSlider::wheelEvent(QWheelEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSlider10wheelEventEP11QWheelEvent(
    QAbstractSlider *self,
    QWheelEvent *e) {
  static_cast<OwnQAbstractSlider *>(self)->OwnQAbstractSlider::wheelEvent(e);
}
#endif  // QT_CONFIG(wheelevent)

//  void QAbstractSlider::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSlider11changeEventEP6QEvent(
    QAbstractSlider *self,
    QEvent *e) {
  static_cast<OwnQAbstractSlider *>(self)->OwnQAbstractSlider::changeEvent(
      e);
}

#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(abstractslider)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(abstractslider)
#if QT_CONFIG(abstractslider)

//  void QAbstractSlider::sliderChange(SliderChange change)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSlider12sliderChangeENS_12SliderChangeE(
    QAbstractSlider *self,
    QAbstractSlider::SliderChange change) {
  static_cast<OwnQAbstractSlider *>(self)->OwnQAbstractSlider::sliderChange(
      change);
}

#endif  // QT_CONFIG(abstractslider)
#endif  // QT_CONFIG(abstractslider)
