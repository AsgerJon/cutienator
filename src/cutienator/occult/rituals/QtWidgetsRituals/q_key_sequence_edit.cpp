//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qkeysequenceedit.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(keysequenceedit)
#if QT_CONFIG(keysequenceedit)
#include <QtWidgets/qkeysequenceedit.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#endif
#include <QtCore/qnamespace.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QKeySequenceEdit may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQKeySequenceEdit : QKeySequenceEdit {
  using QKeySequenceEdit::event;
  using QKeySequenceEdit::keyPressEvent;
  using QKeySequenceEdit::keyReleaseEvent;
  using QKeySequenceEdit::timerEvent;
  using QKeySequenceEdit::focusOutEvent;
};

//  A QKeySequenceEdit that Python can take functions over in. Every QKeySequenceEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
typedef bool (*CuteQKeySequenceEditCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(keysequenceedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
typedef void (*CuteQKeySequenceEditCall1)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(keysequenceedit)
#if QT_CONFIG(keysequenceedit)
typedef void (*CuteQKeySequenceEditCall2)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(keysequenceedit)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
typedef void (*CuteQKeySequenceEditCall3)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(keysequenceedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
typedef void (*CuteQKeySequenceEditCall4)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(keysequenceedit)
typedef int (*CuteQKeySequenceEditCall5)(const void *, int *);
typedef void (*CuteQKeySequenceEditCall6)(const void *, bool, int *);
typedef const QSize * (*CuteQKeySequenceEditCall7)(const void *, int *);
typedef const QSize * (*CuteQKeySequenceEditCall8)(const void *, int *);
typedef int (*CuteQKeySequenceEditCall9)(const void *, int, int *);
typedef bool (*CuteQKeySequenceEditCall10)(const void *, int *);
typedef void * (*CuteQKeySequenceEditCall11)(const void *, int *);
typedef void (*CuteQKeySequenceEditCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQKeySequenceEditCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQKeySequenceEditCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQKeySequenceEditCall15)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQKeySequenceEditCall16)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQKeySequenceEditCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQKeySequenceEditCall18)(const void *, QEnterEvent *, int *);
typedef void (*CuteQKeySequenceEditCall19)(const void *, QEvent *, int *);
typedef void (*CuteQKeySequenceEditCall20)(const void *, QPaintEvent *, int *);
typedef void (*CuteQKeySequenceEditCall21)(const void *, QMoveEvent *, int *);
typedef void (*CuteQKeySequenceEditCall22)(const void *, QResizeEvent *, int *);
typedef void (*CuteQKeySequenceEditCall23)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQKeySequenceEditCall24)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQKeySequenceEditCall25)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQKeySequenceEditCall26)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQKeySequenceEditCall27)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQKeySequenceEditCall28)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQKeySequenceEditCall29)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQKeySequenceEditCall30)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQKeySequenceEditCall31)(const void *, QShowEvent *, int *);
typedef void (*CuteQKeySequenceEditCall32)(const void *, QHideEvent *, int *);
typedef bool (*CuteQKeySequenceEditCall33)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQKeySequenceEditCall34)(const void *, QEvent *, int *);
typedef int (*CuteQKeySequenceEditCall35)(const void *, int, int *);
typedef void (*CuteQKeySequenceEditCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQKeySequenceEditCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQKeySequenceEditCall38)(const void *, int *);
typedef void (*CuteQKeySequenceEditCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQKeySequenceEditCall40)(const void *, int, int *);
typedef bool (*CuteQKeySequenceEditCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQKeySequenceEditCall42)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeySequenceEditCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeySequenceEditCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeySequenceEditCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQKeySequenceEditCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQKeySequenceEdit : public QKeySequenceEdit {
public:
  using QKeySequenceEdit::QKeySequenceEdit;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(keysequenceedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(keysequenceedit)
#if QT_CONFIG(keysequenceedit)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(keysequenceedit)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(keysequenceedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(keysequenceedit)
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
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[23] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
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
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
  //  bool QKeySequenceEdit::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall0 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QKeySequenceEdit::event(a0);
  }
#endif  // QT_CONFIG(keysequenceedit)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(keysequenceedit)
  //  void QKeySequenceEdit::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall1 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall1>(taken[1]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QKeySequenceEdit::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(keysequenceedit)

#if QT_CONFIG(keysequenceedit)
  //  void QKeySequenceEdit::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall2 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QKeySequenceEdit::keyReleaseEvent(a0);
  }
#endif  // QT_CONFIG(keysequenceedit)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(keysequenceedit)
  //  void QKeySequenceEdit::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall3 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QKeySequenceEdit::timerEvent(a0);
  }
#endif  // QT_CONFIG(keysequenceedit)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(keysequenceedit)
  //  void QKeySequenceEdit::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall4 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QKeySequenceEdit::focusOutEvent(a0);
  }
#endif  // QT_CONFIG(keysequenceedit)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall5 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall6 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall6>(taken[6]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall7 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall7>(taken[7]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall8 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall9 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall9>(taken[9]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall10 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall11 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall12 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall13 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall14 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall15 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall15>(taken[15]);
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
      CuteQKeySequenceEditCall16 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall17 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall18 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall19 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall20 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall21 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall22 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall23 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall24 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall25 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall25>(taken[25]);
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
      CuteQKeySequenceEditCall26 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall26>(taken[26]);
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
      CuteQKeySequenceEditCall27 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall27>(taken[27]);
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
      CuteQKeySequenceEditCall28 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall28>(taken[28]);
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
      CuteQKeySequenceEditCall29 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall29>(taken[29]);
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
      CuteQKeySequenceEditCall30 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall30>(taken[30]);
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
      CuteQKeySequenceEditCall31 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall32 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall32>(taken[32]);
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
      CuteQKeySequenceEditCall33 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall33>(taken[33]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall34 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall34>(taken[34]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall35 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall35>(taken[35]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall36 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall36>(taken[36]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall37 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall38 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall39 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall40 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall40>(taken[40]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall41 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall41>(taken[41]);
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
      CuteQKeySequenceEditCall42 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall43 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQKeySequenceEditCall44 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall44>(taken[44]);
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
      CuteQKeySequenceEditCall45 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall45>(taken[45]);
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
      CuteQKeySequenceEditCall46 cuteCall = reinterpret_cast<CuteQKeySequenceEditCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : QKeySequenceEdit::metaObject();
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
    return QKeySequenceEdit::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QKeySequenceEdit::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QKeySequenceEdit10metaObjectEv(
    const QKeySequenceEdit *self) {
  return self->metaObject();
}

//  void *QKeySequenceEdit::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QKeySequenceEdit11qt_metacastEPKc(
    QKeySequenceEdit *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QKeySequenceEdit::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QKeySequenceEdit11qt_metacallEN11QMetaObject4CallEiPPv(
    QKeySequenceEdit *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QKeySequenceEdit::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QKeySequenceEdit2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QKeySequenceEdit::tr(s, c, n));
}

//  QKeySequenceEdit::QKeySequenceEdit(QWidget *parent)
extern "C" Q_DECL_EXPORT
QKeySequenceEdit *ritual_ZN16QKeySequenceEditC1EP7QWidget(QWidget *parent) {
  return new CuteQKeySequenceEdit(parent);
}

//  QKeySequenceEdit::QKeySequenceEdit(const QKeySequence &keySequence,
//      QWidget *parent)
extern "C" Q_DECL_EXPORT
QKeySequenceEdit *ritual_ZN16QKeySequenceEditC1ERK12QKeySequenceP7QWidget(
    const QKeySequence *keySequence,
    QWidget *parent) {
  return new CuteQKeySequenceEdit(*keySequence, parent);
}

//  QKeySequenceEdit::~QKeySequenceEdit()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEditD1Ev(QKeySequenceEdit *self) {
  delete self;
}

//  QKeySequence QKeySequenceEdit::keySequence() const
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZNK16QKeySequenceEdit11keySequenceEv(
    const QKeySequenceEdit *self) {
  return new QKeySequence(self->keySequence());
}

//  qsizetype QKeySequenceEdit::maximumSequenceLength() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK16QKeySequenceEdit21maximumSequenceLengthEv(
    const QKeySequenceEdit *self) {
  return self->maximumSequenceLength();
}

//  void QKeySequenceEdit::setClearButtonEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit21setClearButtonEnabledEb(
    QKeySequenceEdit *self,
    bool enable) {
  self->setClearButtonEnabled(enable);
}

//  bool QKeySequenceEdit::isClearButtonEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QKeySequenceEdit20isClearButtonEnabledEv(
    const QKeySequenceEdit *self) {
  return self->isClearButtonEnabled();
}

//  void QKeySequenceEdit::setFinishingKeyCombinations(const
//      QList<QKeyCombination> &finishingKeyCombinations)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit27setFinishingKeyCombinationsERK5QListI15QKeyCombinationE(
    QKeySequenceEdit *self,
    const QList<QKeyCombination> *finishingKeyCombinations) {
  self->setFinishingKeyCombinations(*finishingKeyCombinations);
}

//  QList<QKeyCombination> QKeySequenceEdit::finishingKeyCombinations() const
extern "C" Q_DECL_EXPORT
QList<QKeyCombination> *ritual_ZNK16QKeySequenceEdit24finishingKeyCombinationsEv(
    const QKeySequenceEdit *self) {
  return new QList<QKeyCombination>(self->finishingKeyCombinations());
}

//  void QKeySequenceEdit::setKeySequence(const QKeySequence &keySequence)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit14setKeySequenceERK12QKeySequence(
    QKeySequenceEdit *self,
    const QKeySequence *keySequence) {
  self->setKeySequence(*keySequence);
}

//  void QKeySequenceEdit::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit5clearEv(QKeySequenceEdit *self) {
  self->clear();
}

//  void QKeySequenceEdit::setMaximumSequenceLength(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit24setMaximumSequenceLengthEx(
    QKeySequenceEdit *self,
    qsizetype count) {
  self->setMaximumSequenceLength(count);
}

//  void QKeySequenceEdit::editingFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit15editingFinishedEv(QKeySequenceEdit *self) {
  self->editingFinished();
}

//  void QKeySequenceEdit::keySequenceChanged(const QKeySequence
//      &keySequence)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit18keySequenceChangedERK12QKeySequence(
    QKeySequenceEdit *self,
    const QKeySequence *keySequence) {
  self->keySequenceChanged(*keySequence);
}

//  QKeySequenceEdit::QKeySequenceEdit(QKeySequenceEditPrivate &d, QWidget
//      *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QKeySequenceEdit *ritual_ZN16QKeySequenceEditC1ER23QKeySequenceEditPrivateP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QKeySequenceEditPrivate *d,
    QWidget *parent,
    int f) {
  return new CuteQKeySequenceEdit(
      *d,
      parent,
      QFlags<Qt::WindowType>::fromInt(f));
}

//  bool QKeySequenceEdit::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QKeySequenceEdit5eventEP6QEvent(
    QKeySequenceEdit *self,
    QEvent *a0) {
  return self->event(a0);
}

//  void QKeySequenceEdit::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit13keyPressEventEP9QKeyEvent(
    QKeySequenceEdit *self,
    QKeyEvent *a0) {
  self->keyPressEvent(a0);
}

//  void QKeySequenceEdit::keyReleaseEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit15keyReleaseEventEP9QKeyEvent(
    QKeySequenceEdit *self,
    QKeyEvent *a0) {
  self->keyReleaseEvent(a0);
}

//  void QKeySequenceEdit::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit10timerEventEP11QTimerEvent(
    QKeySequenceEdit *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

//  void QKeySequenceEdit::focusOutEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QKeySequenceEdit13focusOutEventEP11QFocusEvent(
    QKeySequenceEdit *self,
    QFocusEvent *a0) {
  self->focusOutEvent(a0);
}

//  QKeySequenceEditPrivate *QKeySequenceEdit::d_func()
extern "C" Q_DECL_EXPORT
QKeySequenceEditPrivate *ritual_ZN16QKeySequenceEdit6d_funcEv(
    QKeySequenceEdit *self) {
  return self->d_func();
}

//  const QKeySequenceEditPrivate *QKeySequenceEdit::d_func() const
extern "C" Q_DECL_EXPORT
const QKeySequenceEditPrivate *ritual_ZNK16QKeySequenceEdit6d_funcEv(
    const QKeySequenceEdit *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQKeySequenceEdit, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QKeySequenceEdit(
    QKeySequenceEdit *self,
    const char *key,
    void *call) {
  return static_cast<CuteQKeySequenceEdit *>(self)->take(key, call);
}

//  the method list moc wrote for QKeySequenceEdit, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QKeySequenceEdit() {
  return &QKeySequenceEdit::staticMetaObject;
}

//  bool QKeySequenceEdit::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QKeySequenceEdit5eventEP6QEvent(
    QKeySequenceEdit *self,
    QEvent *a0) {
  return static_cast<OwnQKeySequenceEdit *>(self)->OwnQKeySequenceEdit::event(
      a0);
}

//  void QKeySequenceEdit::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QKeySequenceEdit13keyPressEventEP9QKeyEvent(
    QKeySequenceEdit *self,
    QKeyEvent *a0) {
  static_cast<OwnQKeySequenceEdit *>(self)->OwnQKeySequenceEdit::keyPressEvent(
      a0);
}

//  void QKeySequenceEdit::keyReleaseEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QKeySequenceEdit15keyReleaseEventEP9QKeyEvent(
    QKeySequenceEdit *self,
    QKeyEvent *a0) {
  static_cast<OwnQKeySequenceEdit *>(self)->OwnQKeySequenceEdit::keyReleaseEvent(
      a0);
}

//  void QKeySequenceEdit::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QKeySequenceEdit10timerEventEP11QTimerEvent(
    QKeySequenceEdit *self,
    QTimerEvent *a0) {
  static_cast<OwnQKeySequenceEdit *>(self)->OwnQKeySequenceEdit::timerEvent(
      a0);
}

//  void QKeySequenceEdit::focusOutEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QKeySequenceEdit13focusOutEventEP11QFocusEvent(
    QKeySequenceEdit *self,
    QFocusEvent *a0) {
  static_cast<OwnQKeySequenceEdit *>(self)->OwnQKeySequenceEdit::focusOutEvent(
      a0);
}

#endif  // QT_CONFIG(keysequenceedit)
#endif  // QT_CONFIG(keysequenceedit)
