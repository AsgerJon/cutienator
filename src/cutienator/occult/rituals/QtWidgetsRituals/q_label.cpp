//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qlabel.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_label_set_resource_provider and
//  ritual_cute_label_resource_provider_key, written by hand on 2026-12-06
//  and kept by hand; see bin/dev_tooling/by_hand.txt. Edited by hand on
//  2026-12-24 (the ledger's P288): 'CuteQLabel', 'CutePlacedQLabel',
//  'ritual_cute_placed_size_QLabel', 'ritual_cute_place_QLabel'.
#include <new>
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(label)
#if QT_CONFIG(label)
#include <QtWidgets/qlabel.h>
#include <QtCore/qstring.h>
#include <QtGui/qpixmap.h>
#include <QtGui/qpicture.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtGui/QTextDocument>
#include <QtCore/qurl.h>
#include <memory>

//  Only a class built on QLabel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQLabel : QLabel {
  using QLabel::event;
  using QLabel::keyPressEvent;
  using QLabel::paintEvent;
  using QLabel::changeEvent;
  using QLabel::mousePressEvent;
  using QLabel::mouseMoveEvent;
  using QLabel::mouseReleaseEvent;
  using QLabel::contextMenuEvent;
  using QLabel::focusInEvent;
  using QLabel::focusOutEvent;
  using QLabel::focusNextPrevChild;
};

//  A QLabel that Python can take functions over in. Every QLabel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(label)
typedef const QSize * (*CuteQLabelCall0)(const void *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef const QSize * (*CuteQLabelCall1)(const void *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef int (*CuteQLabelCall2)(const void *, int, int *);
#endif  // QT_CONFIG(label)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(label)
typedef bool (*CuteQLabelCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(label)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall4)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall5)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall6)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall7)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall8)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall9)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(label)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall10)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(label)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall11)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef void (*CuteQLabelCall12)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
typedef bool (*CuteQLabelCall13)(const void *, bool, int *);
#endif  // QT_CONFIG(label)
typedef void (*CuteQLabelCall14)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQLabelCall15)(const void *, int *);
typedef void (*CuteQLabelCall16)(const void *, bool, int *);
typedef bool (*CuteQLabelCall17)(const void *, int *);
typedef void * (*CuteQLabelCall18)(const void *, int *);
typedef void (*CuteQLabelCall19)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQLabelCall20)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQLabelCall21)(const void *, QKeyEvent *, int *);
typedef void (*CuteQLabelCall22)(const void *, QEnterEvent *, int *);
typedef void (*CuteQLabelCall23)(const void *, QEvent *, int *);
typedef void (*CuteQLabelCall24)(const void *, QMoveEvent *, int *);
typedef void (*CuteQLabelCall25)(const void *, QResizeEvent *, int *);
typedef void (*CuteQLabelCall26)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQLabelCall27)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQLabelCall28)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQLabelCall29)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQLabelCall30)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQLabelCall31)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQLabelCall32)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQLabelCall33)(const void *, QShowEvent *, int *);
typedef void (*CuteQLabelCall34)(const void *, QHideEvent *, int *);
typedef bool (*CuteQLabelCall35)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQLabelCall36)(const void *, int, int *);
typedef void (*CuteQLabelCall37)(const void *, QPainter *, int *);
typedef void * (*CuteQLabelCall38)(const void *, QPoint *, int *);
typedef void * (*CuteQLabelCall39)(const void *, int *);
typedef void (*CuteQLabelCall40)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQLabelCall41)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLabelCall42)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLabelCall43)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLabelCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLabelCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLabelCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLabelCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLabel : public QLabel {
public:
  using QLabel::QLabel;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
#if QT_CONFIG(label)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(label)
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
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
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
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

#if QT_CONFIG(label)
  //  QSize QLabel::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLabelCall0 cuteCall = reinterpret_cast<CuteQLabelCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLabel::sizeHint();
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  QSize QLabel::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLabelCall1 cuteCall = reinterpret_cast<CuteQLabelCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLabel::minimumSizeHint();
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  int QLabel::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLabelCall2 cuteCall = reinterpret_cast<CuteQLabelCall2>(taken[2]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLabel::heightForWidth(a0);
  }
#endif  // QT_CONFIG(label)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(label)
  //  bool QLabel::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQLabelCall3 cuteCall = reinterpret_cast<CuteQLabelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLabel::event(e);
  }
#endif  // QT_CONFIG(label)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(label)
  //  void QLabel::keyPressEvent(QKeyEvent *ev)
  void keyPressEvent(QKeyEvent *ev) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQLabelCall4 cuteCall = reinterpret_cast<CuteQLabelCall4>(taken[4]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::keyPressEvent(ev);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  void QLabel::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQLabelCall5 cuteCall = reinterpret_cast<CuteQLabelCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::paintEvent(a0);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  void QLabel::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQLabelCall6 cuteCall = reinterpret_cast<CuteQLabelCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::changeEvent(a0);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  void QLabel::mousePressEvent(QMouseEvent *ev)
  void mousePressEvent(QMouseEvent *ev) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQLabelCall7 cuteCall = reinterpret_cast<CuteQLabelCall7>(taken[7]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::mousePressEvent(ev);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  void QLabel::mouseMoveEvent(QMouseEvent *ev)
  void mouseMoveEvent(QMouseEvent *ev) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQLabelCall8 cuteCall = reinterpret_cast<CuteQLabelCall8>(taken[8]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::mouseMoveEvent(ev);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  void QLabel::mouseReleaseEvent(QMouseEvent *ev)
  void mouseReleaseEvent(QMouseEvent *ev) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQLabelCall9 cuteCall = reinterpret_cast<CuteQLabelCall9>(taken[9]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::mouseReleaseEvent(ev);
  }
#endif  // QT_CONFIG(label)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(label)
  //  void QLabel::contextMenuEvent(QContextMenuEvent *ev)
  void contextMenuEvent(QContextMenuEvent *ev) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQLabelCall10 cuteCall = reinterpret_cast<CuteQLabelCall10>(taken[10]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::contextMenuEvent(ev);
  }
#endif  // QT_CONFIG(label)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(label)
  //  void QLabel::focusInEvent(QFocusEvent *ev)
  void focusInEvent(QFocusEvent *ev) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQLabelCall11 cuteCall = reinterpret_cast<CuteQLabelCall11>(taken[11]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::focusInEvent(ev);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  void QLabel::focusOutEvent(QFocusEvent *ev)
  void focusOutEvent(QFocusEvent *ev) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQLabelCall12 cuteCall = reinterpret_cast<CuteQLabelCall12>(taken[12]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QLabel::focusOutEvent(ev);
  }
#endif  // QT_CONFIG(label)

#if QT_CONFIG(label)
  //  bool QLabel::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQLabelCall13 cuteCall = reinterpret_cast<CuteQLabelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLabel::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(label)

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQLabelCall14 cuteCall = reinterpret_cast<CuteQLabelCall14>(taken[14]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQLabelCall15 cuteCall = reinterpret_cast<CuteQLabelCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQLabelCall16 cuteCall = reinterpret_cast<CuteQLabelCall16>(taken[16]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQLabelCall17 cuteCall = reinterpret_cast<CuteQLabelCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQLabelCall18 cuteCall = reinterpret_cast<CuteQLabelCall18>(taken[18]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQLabelCall19 cuteCall = reinterpret_cast<CuteQLabelCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQLabelCall20 cuteCall = reinterpret_cast<CuteQLabelCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQLabelCall21 cuteCall = reinterpret_cast<CuteQLabelCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQLabelCall22 cuteCall = reinterpret_cast<CuteQLabelCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQLabelCall23 cuteCall = reinterpret_cast<CuteQLabelCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQLabelCall24 cuteCall = reinterpret_cast<CuteQLabelCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQLabelCall25 cuteCall = reinterpret_cast<CuteQLabelCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQLabelCall26 cuteCall = reinterpret_cast<CuteQLabelCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQLabelCall27 cuteCall = reinterpret_cast<CuteQLabelCall27>(taken[27]);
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
      CuteQLabelCall28 cuteCall = reinterpret_cast<CuteQLabelCall28>(taken[28]);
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
      CuteQLabelCall29 cuteCall = reinterpret_cast<CuteQLabelCall29>(taken[29]);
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
      CuteQLabelCall30 cuteCall = reinterpret_cast<CuteQLabelCall30>(taken[30]);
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
      CuteQLabelCall31 cuteCall = reinterpret_cast<CuteQLabelCall31>(taken[31]);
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
      CuteQLabelCall32 cuteCall = reinterpret_cast<CuteQLabelCall32>(taken[32]);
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
      CuteQLabelCall33 cuteCall = reinterpret_cast<CuteQLabelCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQLabelCall34 cuteCall = reinterpret_cast<CuteQLabelCall34>(taken[34]);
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
      CuteQLabelCall35 cuteCall = reinterpret_cast<CuteQLabelCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQLabelCall36 cuteCall = reinterpret_cast<CuteQLabelCall36>(taken[36]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQLabelCall37 cuteCall = reinterpret_cast<CuteQLabelCall37>(taken[37]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQLabelCall38 cuteCall = reinterpret_cast<CuteQLabelCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQLabelCall39 cuteCall = reinterpret_cast<CuteQLabelCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQLabelCall40 cuteCall = reinterpret_cast<CuteQLabelCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQLabelCall41 cuteCall = reinterpret_cast<CuteQLabelCall41>(taken[41]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQLabelCall42 cuteCall = reinterpret_cast<CuteQLabelCall42>(taken[42]);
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
      CuteQLabelCall43 cuteCall = reinterpret_cast<CuteQLabelCall43>(taken[43]);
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
      CuteQLabelCall44 cuteCall = reinterpret_cast<CuteQLabelCall44>(taken[44]);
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
      CuteQLabelCall45 cuteCall = reinterpret_cast<CuteQLabelCall45>(taken[45]);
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
      CuteQLabelCall46 cuteCall = reinterpret_cast<CuteQLabelCall46>(taken[46]);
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
      CuteQLabelCall47 cuteCall = reinterpret_cast<CuteQLabelCall47>(taken[47]);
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
    return QLabel::metaObject();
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
    return QLabel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLabel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK6QLabel10metaObjectEv(const QLabel *self) {
  return self->metaObject();
}

//  void *QLabel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QLabel11qt_metacastEPKc(QLabel *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLabel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QLabel11qt_metacallEN11QMetaObject4CallEiPPv(
    QLabel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLabel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QLabel2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QLabel::tr(s, c, n));
}

//  QLabel::QLabel(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QLabel *ritual_ZN6QLabelC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int f) {
  return new CuteQLabel(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  QLabel::QLabel(const QString &text, QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QLabel *ritual_ZN6QLabelC1ERK7QStringP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    const QString *text,
    QWidget *parent,
    int f) {
  return new CuteQLabel(*text, parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQLabel final : public CuteQLabel {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQLabel(CuteEnd end)
      : CuteQLabel(static_cast<QWidget *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQLabel() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QLabel(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQLabel));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QLabel *ritual_cute_place_QLabel(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQLabel(
      reinterpret_cast<CutePlacedQLabel::CuteEnd>(end));
}

//  QLabel::~QLabel()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabelD1Ev(QLabel *self) {
  delete self;
}

//  QString QLabel::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QLabel4textEv(const QLabel *self) {
  return new QString(self->text());
}

#if QT_DEPRECATED_SINCE(6,6)
//  QPixmap QLabel::pixmap(Qt::ReturnByValueConstant a0) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK6QLabel6pixmapEN2Qt21ReturnByValueConstantE(
    const QLabel *self,
    Qt::ReturnByValueConstant a0) {
  return new QPixmap(self->pixmap(a0));
}
#endif  // QT_DEPRECATED_SINCE(6,6)

//  QPixmap QLabel::pixmap() const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK6QLabel6pixmapEv(const QLabel *self) {
  return new QPixmap(self->pixmap());
}

#if !defined(QT_NO_PICTURE)
#if QT_DEPRECATED_SINCE(6,6)
//  QPicture QLabel::picture(Qt::ReturnByValueConstant a0) const
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZNK6QLabel7pictureEN2Qt21ReturnByValueConstantE(
    const QLabel *self,
    Qt::ReturnByValueConstant a0) {
  return new QPicture(self->picture(a0));
}
#endif  // QT_DEPRECATED_SINCE(6,6)
#endif  // !defined(QT_NO_PICTURE)

#if !defined(QT_NO_PICTURE)
//  QPicture QLabel::picture() const
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZNK6QLabel7pictureEv(const QLabel *self) {
  return new QPicture(self->picture());
}
#endif  // !defined(QT_NO_PICTURE)

#if QT_CONFIG(movie)
//  QMovie *QLabel::movie() const
extern "C" Q_DECL_EXPORT
QMovie *ritual_ZNK6QLabel5movieEv(const QLabel *self) {
  return self->movie();
}
#endif  // QT_CONFIG(movie)

//  Qt::TextFormat QLabel::textFormat() const
extern "C" Q_DECL_EXPORT
Qt::TextFormat ritual_ZNK6QLabel10textFormatEv(const QLabel *self) {
  return self->textFormat();
}

//  void QLabel::setTextFormat(Qt::TextFormat a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel13setTextFormatEN2Qt10TextFormatE(
    QLabel *self,
    Qt::TextFormat a0) {
  self->setTextFormat(a0);
}

//  QTextDocument::ResourceProvider QLabel::resourceProvider() const
extern "C" Q_DECL_EXPORT
QTextDocument::ResourceProvider *ritual_ZNK6QLabel16resourceProviderEv(
    const QLabel *self) {
  return new QTextDocument::ResourceProvider(self->resourceProvider());
}

//  void QLabel::setResourceProvider(const QTextDocument::ResourceProvider
//      &provider)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel19setResourceProviderERKSt8functionIF8QVariantRK4QUrlEE(
    QLabel *self,
    const QTextDocument::ResourceProvider *provider) {
  self->setResourceProvider(*provider);
}

//  Written by hand on 2026-12-06, for QLabel.setResourceProvider: a
//  QTextDocument::ResourceProvider made of two functions of C that Python
//  hands over, as the one of QTextDocument.setResourceProvider in
//  q_text_document.cpp, which stands in the target file of QtGui and so is
//  no type this file can know again. Qt calls it with a URL; it calls 'call'
//  with the key, the address of the URL, which Python copies for its
//  function and leaves, and an empty QVariant, which Python fills or leaves
//  empty, and gives that. Python makes its copy only where it calls its
//  function: while it keeps an exception, it calls none. 'drop' is called
//  with the key when the last copy of the provider goes, so Python holds its
//  function exactly as long: the label keeps a copy, and so does the
//  document of its rich text, until each is handed another or is removed;
//  the shared pointer counts the copies. A struct with a name, and no
//  lambda, so that ritual_cute_label_resource_provider_key knows its own.
struct CuteLabelResourceProvider {
  void (*call)(void *, const QUrl *, QVariant *);
  std::shared_ptr<void> held;

  QVariant operator()(const QUrl &url) const {
    QVariant answer;
    call(held.get(), &url, &answer);
    return answer;
  }
};

//  Written by hand on 2026-12-06, for QLabel.setResourceProvider: Qt's
//  function with the provider of 'call', 'drop' and 'key', or with an
//  empty one where 'call' is no function.
extern "C" Q_DECL_EXPORT
void ritual_cute_label_set_resource_provider(
    QLabel *self,
    void (*call)(void *, const QUrl *, QVariant *),
    void (*drop)(void *),
    void *key) {
  if (!call) {
    self->setResourceProvider(QTextDocument::ResourceProvider());
    return;
  }
  self->setResourceProvider(
      CuteLabelResourceProvider{call, std::shared_ptr<void>(key, drop)});
}

//  Written by hand on 2026-12-06, for QLabel.resourceProvider: the key of
//  the function of Python a provider a ritual gave stands for, where it is
//  one ritual_cute_label_set_resource_provider made, and no address where
//  it is any other.
extern "C" Q_DECL_EXPORT
void *ritual_cute_label_resource_provider_key(
    const QTextDocument::ResourceProvider *provider) {
  const CuteLabelResourceProvider *own =
      provider->target<CuteLabelResourceProvider>();
  return own ? own->held.get() : nullptr;
}

//  Qt::Alignment QLabel::alignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QLabel9alignmentEv(const QLabel *self) {
  return static_cast<int>(self->alignment().toInt());
}

//  void QLabel::setAlignment(Qt::Alignment a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel12setAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QLabel *self,
    int a0) {
  self->setAlignment(QFlags<Qt::AlignmentFlag>::fromInt(a0));
}

//  void QLabel::setWordWrap(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel11setWordWrapEb(QLabel *self, bool on) {
  self->setWordWrap(on);
}

//  bool QLabel::wordWrap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QLabel8wordWrapEv(const QLabel *self) {
  return self->wordWrap();
}

//  int QLabel::indent() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QLabel6indentEv(const QLabel *self) {
  return self->indent();
}

//  void QLabel::setIndent(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel9setIndentEi(QLabel *self, int a0) {
  self->setIndent(a0);
}

//  int QLabel::margin() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QLabel6marginEv(const QLabel *self) {
  return self->margin();
}

//  void QLabel::setMargin(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel9setMarginEi(QLabel *self, int a0) {
  self->setMargin(a0);
}

//  bool QLabel::hasScaledContents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QLabel17hasScaledContentsEv(const QLabel *self) {
  return self->hasScaledContents();
}

//  void QLabel::setScaledContents(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel17setScaledContentsEb(QLabel *self, bool a0) {
  self->setScaledContents(a0);
}

//  QSize QLabel::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK6QLabel8sizeHintEv(const QLabel *self) {
  return new QSize(self->sizeHint());
}

//  QSize QLabel::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK6QLabel15minimumSizeHintEv(const QLabel *self) {
  return new QSize(self->minimumSizeHint());
}

#if !defined(QT_NO_SHORTCUT)
//  void QLabel::setBuddy(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel8setBuddyEP7QWidget(QLabel *self, QWidget *a0) {
  self->setBuddy(a0);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  QWidget *QLabel::buddy() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK6QLabel5buddyEv(const QLabel *self) {
  return self->buddy();
}
#endif  // !defined(QT_NO_SHORTCUT)

//  int QLabel::heightForWidth(int a0) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QLabel14heightForWidthEi(const QLabel *self, int a0) {
  return self->heightForWidth(a0);
}

//  bool QLabel::openExternalLinks() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QLabel17openExternalLinksEv(const QLabel *self) {
  return self->openExternalLinks();
}

//  void QLabel::setOpenExternalLinks(bool open)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel20setOpenExternalLinksEb(QLabel *self, bool open) {
  self->setOpenExternalLinks(open);
}

//  void QLabel::setTextInteractionFlags(Qt::TextInteractionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel23setTextInteractionFlagsE6QFlagsIN2Qt19TextInteractionFlagEE(
    QLabel *self,
    int flags) {
  self->setTextInteractionFlags(
      QFlags<Qt::TextInteractionFlag>::fromInt(flags));
}

//  Qt::TextInteractionFlags QLabel::textInteractionFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QLabel20textInteractionFlagsEv(const QLabel *self) {
  return static_cast<int>(self->textInteractionFlags().toInt());
}

//  void QLabel::setSelection(int a0, int a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel12setSelectionEii(QLabel *self, int a0, int a1) {
  self->setSelection(a0, a1);
}

//  bool QLabel::hasSelectedText() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QLabel15hasSelectedTextEv(const QLabel *self) {
  return self->hasSelectedText();
}

//  QString QLabel::selectedText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QLabel12selectedTextEv(const QLabel *self) {
  return new QString(self->selectedText());
}

//  int QLabel::selectionStart() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QLabel14selectionStartEv(const QLabel *self) {
  return self->selectionStart();
}

//  void QLabel::setText(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel7setTextERK7QString(QLabel *self, const QString *a0) {
  self->setText(*a0);
}

//  void QLabel::setPixmap(const QPixmap &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel9setPixmapERK7QPixmap(QLabel *self, const QPixmap *a0) {
  self->setPixmap(*a0);
}

#if !defined(QT_NO_PICTURE)
//  void QLabel::setPicture(const QPicture &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel10setPictureERK8QPicture(
    QLabel *self,
    const QPicture *a0) {
  self->setPicture(*a0);
}
#endif  // !defined(QT_NO_PICTURE)

#if QT_CONFIG(movie)
//  void QLabel::setMovie(QMovie *movie)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel8setMovieEP6QMovie(QLabel *self, QMovie *movie) {
  self->setMovie(movie);
}
#endif  // QT_CONFIG(movie)

//  void QLabel::setNum(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel6setNumEi(QLabel *self, int a0) {
  self->setNum(a0);
}

//  void QLabel::setNum(double a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel6setNumEd(QLabel *self, double a0) {
  self->setNum(a0);
}

//  void QLabel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel5clearEv(QLabel *self) {
  self->clear();
}

//  void QLabel::linkActivated(const QString &link)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel13linkActivatedERK7QString(
    QLabel *self,
    const QString *link) {
  self->linkActivated(*link);
}

//  void QLabel::linkHovered(const QString &link)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel11linkHoveredERK7QString(
    QLabel *self,
    const QString *link) {
  self->linkHovered(*link);
}

//  bool QLabel::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QLabel5eventEP6QEvent(QLabel *self, QEvent *e) {
  return self->event(e);
}

//  void QLabel::keyPressEvent(QKeyEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel13keyPressEventEP9QKeyEvent(
    QLabel *self,
    QKeyEvent *ev) {
  self->keyPressEvent(ev);
}

//  void QLabel::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel10paintEventEP11QPaintEvent(
    QLabel *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QLabel::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel11changeEventEP6QEvent(QLabel *self, QEvent *a0) {
  self->changeEvent(a0);
}

//  void QLabel::mousePressEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel15mousePressEventEP11QMouseEvent(
    QLabel *self,
    QMouseEvent *ev) {
  self->mousePressEvent(ev);
}

//  void QLabel::mouseMoveEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel14mouseMoveEventEP11QMouseEvent(
    QLabel *self,
    QMouseEvent *ev) {
  self->mouseMoveEvent(ev);
}

//  void QLabel::mouseReleaseEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel17mouseReleaseEventEP11QMouseEvent(
    QLabel *self,
    QMouseEvent *ev) {
  self->mouseReleaseEvent(ev);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void QLabel::contextMenuEvent(QContextMenuEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel16contextMenuEventEP17QContextMenuEvent(
    QLabel *self,
    QContextMenuEvent *ev) {
  self->contextMenuEvent(ev);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  void QLabel::focusInEvent(QFocusEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel12focusInEventEP11QFocusEvent(
    QLabel *self,
    QFocusEvent *ev) {
  self->focusInEvent(ev);
}

//  void QLabel::focusOutEvent(QFocusEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QLabel13focusOutEventEP11QFocusEvent(
    QLabel *self,
    QFocusEvent *ev) {
  self->focusOutEvent(ev);
}

//  bool QLabel::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QLabel18focusNextPrevChildEb(QLabel *self, bool next) {
  return self->focusNextPrevChild(next);
}



//  a Python function taken by a CuteQLabel, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLabel(QLabel *self, const char *key, void *call) {
  return static_cast<CuteQLabel *>(self)->take(key, call);
}

//  the method list moc wrote for QLabel, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLabel() {
  return &QLabel::staticMetaObject;
}

//  QSize QLabel::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK6QLabel8sizeHintEv(const QLabel *self) {
  return new QSize(self->QLabel::sizeHint());
}

//  QSize QLabel::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK6QLabel15minimumSizeHintEv(const QLabel *self) {
  return new QSize(self->QLabel::minimumSizeHint());
}

//  int QLabel::heightForWidth(int a0) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK6QLabel14heightForWidthEi(const QLabel *self, int a0) {
  return self->QLabel::heightForWidth(a0);
}

//  bool QLabel::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN6QLabel5eventEP6QEvent(QLabel *self, QEvent *e) {
  return static_cast<OwnQLabel *>(self)->OwnQLabel::event(e);
}

//  void QLabel::keyPressEvent(QKeyEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel13keyPressEventEP9QKeyEvent(
    QLabel *self,
    QKeyEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::keyPressEvent(ev);
}

//  void QLabel::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel10paintEventEP11QPaintEvent(
    QLabel *self,
    QPaintEvent *a0) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::paintEvent(a0);
}

//  void QLabel::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel11changeEventEP6QEvent(QLabel *self, QEvent *a0) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::changeEvent(a0);
}

//  void QLabel::mousePressEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel15mousePressEventEP11QMouseEvent(
    QLabel *self,
    QMouseEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::mousePressEvent(ev);
}

//  void QLabel::mouseMoveEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel14mouseMoveEventEP11QMouseEvent(
    QLabel *self,
    QMouseEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::mouseMoveEvent(ev);
}

//  void QLabel::mouseReleaseEvent(QMouseEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel17mouseReleaseEventEP11QMouseEvent(
    QLabel *self,
    QMouseEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::mouseReleaseEvent(ev);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void QLabel::contextMenuEvent(QContextMenuEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel16contextMenuEventEP17QContextMenuEvent(
    QLabel *self,
    QContextMenuEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::contextMenuEvent(ev);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  void QLabel::focusInEvent(QFocusEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel12focusInEventEP11QFocusEvent(
    QLabel *self,
    QFocusEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::focusInEvent(ev);
}

//  void QLabel::focusOutEvent(QFocusEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QLabel13focusOutEventEP11QFocusEvent(
    QLabel *self,
    QFocusEvent *ev) {
  static_cast<OwnQLabel *>(self)->OwnQLabel::focusOutEvent(ev);
}

//  bool QLabel::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN6QLabel18focusNextPrevChildEb(QLabel *self, bool next) {
  return static_cast<OwnQLabel *>(self)->OwnQLabel::focusNextPrevChild(next);
}

//  a QTextDocument::ResourceProvider a ritual of QLabel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLabel__QTextDocument_ResourceProvider(
    QTextDocument::ResourceProvider *self) {
  delete self;
}

#endif  // QT_CONFIG(label)
#endif  // QT_CONFIG(label)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(label)
#if QT_CONFIG(label)

//  QHash<QLabel *, QString>: QHash<QLabel *, QString>()
extern "C" Q_DECL_EXPORT
QHash<QLabel *, QString> *ritual_map_make_QHash_QLabel_ptr_QString() {
  return new QHash<QLabel *, QString>();
}

//  QHash<QLabel *, QString>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QLabel_ptr_QString(
    QHash<QLabel *, QString> *self,
    QLabel *key,
    const QString *value) {
  self->insert(key, *value);
}

//  QHash<QLabel *, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QLabel_ptr_QString(
    const QHash<QLabel *, QString> *self) {
  return self->size();
}

//  QHash<QLabel *, QString>: the key at a place
extern "C" Q_DECL_EXPORT
QLabel *ritual_map_key_QHash_QLabel_ptr_QString(
    const QHash<QLabel *, QString> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QLabel *, QString>: the value at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_value_QHash_QLabel_ptr_QString(
    const QHash<QLabel *, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QHash<QLabel *, QString>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QLabel_ptr_QString(
    const QHash<QLabel *, QString> *self,
    QLabel *key) {
  return self->contains(key);
}

//  QHash<QLabel *, QString>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_map_get_QHash_QLabel_ptr_QString(
    const QHash<QLabel *, QString> *self,
    QLabel *key) {
  return new QString(self->value(key));
}

//  QHash<QLabel *, QString>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QLabel_ptr_QString(
    QHash<QLabel *, QString> *self) {
  delete self;
}

#endif  // QT_CONFIG(label)
#endif  // QT_CONFIG(label)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(label)
#if QT_CONFIG(label)

//  the QMetaType of QHash<QLabel *, QString>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QLabel_ptr_QString() {
  return new QMetaType(QMetaType::fromType<QHash<QLabel *, QString>>());
}

//  the QMetaAssociation of QHash<QLabel *, QString>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QLabel_ptr_QString() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QLabel *, QString>>());
}

#endif  // QT_CONFIG(label)
#endif  // QT_CONFIG(label)
