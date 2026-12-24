//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qmenu.h, Qt 6.12.0. Changes made here are lost, save the
//  rituals 'ritual_cute_menu_platform_menu' and
//  'ritual_cute_menu_set_platform_menu', added by hand on 2026-12-15 and
//  kept by hand; see bin/dev_tooling/by_hand.txt. Edited by hand on
//  2026-12-24 (the ledger's P272): 'cuteOpensAsWindow', 'QMenu'.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(menu)
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#include <QtCore/qstring.h>
#include <QtGui/qkeysequence.h>
#include <QtGui/qicon.h>
#include <QtCore/qpoint.h>
#include <QtGui/qaction.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QMenu may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQMenu : QMenu {
  using QMenu::changeEvent;
  using QMenu::keyPressEvent;
  using QMenu::mouseReleaseEvent;
  using QMenu::mousePressEvent;
  using QMenu::mouseMoveEvent;
  using QMenu::wheelEvent;
  using QMenu::enterEvent;
  using QMenu::leaveEvent;
  using QMenu::hideEvent;
  using QMenu::paintEvent;
  using QMenu::actionEvent;
  using QMenu::timerEvent;
  using QMenu::event;
  using QMenu::focusNextPrevChild;
  using QMenu::initStyleOption;
};

//  A QMenu that Python can take functions over in. Every QMenu
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(menu)
typedef const QSize * (*CuteQMenuCall0)(const void *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall2)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall3)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall4)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall6)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall7)(const void *, QEnterEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall8)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall9)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall10)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(menu)
#if !defined(QT_NO_ACTION)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall11)(const void *, QActionEvent *, int *);
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_ACTION)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall12)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
typedef bool (*CuteQMenuCall13)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
typedef bool (*CuteQMenuCall14)(const void *, bool, int *);
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
typedef void (*CuteQMenuCall15)(const void *, QStyleOptionMenuItem *, const QAction *, int *);
#endif  // QT_CONFIG(menu)
typedef int (*CuteQMenuCall16)(const void *, int *);
typedef void (*CuteQMenuCall17)(const void *, bool, int *);
typedef const QSize * (*CuteQMenuCall18)(const void *, int *);
typedef int (*CuteQMenuCall19)(const void *, int, int *);
typedef bool (*CuteQMenuCall20)(const void *, int *);
typedef void * (*CuteQMenuCall21)(const void *, int *);
typedef void (*CuteQMenuCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQMenuCall23)(const void *, QKeyEvent *, int *);
typedef void (*CuteQMenuCall24)(const void *, QFocusEvent *, int *);
typedef void (*CuteQMenuCall25)(const void *, QFocusEvent *, int *);
typedef void (*CuteQMenuCall26)(const void *, QMoveEvent *, int *);
typedef void (*CuteQMenuCall27)(const void *, QResizeEvent *, int *);
typedef void (*CuteQMenuCall28)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQMenuCall29)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQMenuCall30)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMenuCall31)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMenuCall32)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMenuCall33)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQMenuCall34)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQMenuCall35)(const void *, QShowEvent *, int *);
typedef bool (*CuteQMenuCall36)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQMenuCall37)(const void *, int, int *);
typedef void (*CuteQMenuCall38)(const void *, QPainter *, int *);
typedef void * (*CuteQMenuCall39)(const void *, QPoint *, int *);
typedef void * (*CuteQMenuCall40)(const void *, int *);
typedef void (*CuteQMenuCall41)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQMenuCall42)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMenuCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMenuCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMenuCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMenuCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMenuCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMenu : public QMenu {
public:
  using QMenu::QMenu;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if !defined(QT_NO_ACTION)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_ACTION)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK5QMenu15initStyleOptionEP20QStyleOptionMenuItemPK7QAction")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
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
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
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

#if QT_CONFIG(menu)
  //  QSize QMenu::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMenuCall0 cuteCall = reinterpret_cast<CuteQMenuCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMenu::sizeHint();
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMenuCall1 cuteCall = reinterpret_cast<CuteQMenuCall1>(taken[1]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::changeEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMenuCall2 cuteCall = reinterpret_cast<CuteQMenuCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMenuCall3 cuteCall = reinterpret_cast<CuteQMenuCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::mouseReleaseEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMenuCall4 cuteCall = reinterpret_cast<CuteQMenuCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::mousePressEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMenuCall5 cuteCall = reinterpret_cast<CuteQMenuCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::mouseMoveEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(menu)
  //  void QMenu::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMenuCall6 cuteCall = reinterpret_cast<CuteQMenuCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::wheelEvent(a0);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(menu)
  //  void QMenu::enterEvent(QEnterEvent *a0)
  void enterEvent(QEnterEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQMenuCall7 cuteCall = reinterpret_cast<CuteQMenuCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::enterEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::leaveEvent(QEvent *a0)
  void leaveEvent(QEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQMenuCall8 cuteCall = reinterpret_cast<CuteQMenuCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::leaveEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQMenuCall9 cuteCall = reinterpret_cast<CuteQMenuCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::hideEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQMenuCall10 cuteCall = reinterpret_cast<CuteQMenuCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::paintEvent(a0);
  }
#endif  // QT_CONFIG(menu)

#if !defined(QT_NO_ACTION)
#if QT_CONFIG(menu)
  //  void QMenu::actionEvent(QActionEvent *a0)
  void actionEvent(QActionEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQMenuCall11 cuteCall = reinterpret_cast<CuteQMenuCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::actionEvent(a0);
  }
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
  //  void QMenu::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQMenuCall12 cuteCall = reinterpret_cast<CuteQMenuCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::timerEvent(a0);
  }
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(menu)
  //  bool QMenu::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQMenuCall13 cuteCall = reinterpret_cast<CuteQMenuCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMenu::event(a0);
  }
#endif  // QT_CONFIG(menu)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(menu)
  //  bool QMenu::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQMenuCall14 cuteCall = reinterpret_cast<CuteQMenuCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMenu::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
  //  void QMenu::initStyleOption(QStyleOptionMenuItem *option, const
  //      QAction *action) const
  void initStyleOption(
      QStyleOptionMenuItem *option,
      const QAction *action) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQMenuCall15 cuteCall = reinterpret_cast<CuteQMenuCall15>(taken[15]);
      cuteCall(this, option, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QMenu::initStyleOption(option, action);
  }
#endif  // QT_CONFIG(menu)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQMenuCall16 cuteCall = reinterpret_cast<CuteQMenuCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQMenuCall17 cuteCall = reinterpret_cast<CuteQMenuCall17>(taken[17]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQMenuCall18 cuteCall = reinterpret_cast<CuteQMenuCall18>(taken[18]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQMenuCall19 cuteCall = reinterpret_cast<CuteQMenuCall19>(taken[19]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQMenuCall20 cuteCall = reinterpret_cast<CuteQMenuCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQMenuCall21 cuteCall = reinterpret_cast<CuteQMenuCall21>(taken[21]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQMenuCall22 cuteCall = reinterpret_cast<CuteQMenuCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQMenuCall23 cuteCall = reinterpret_cast<CuteQMenuCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQMenuCall24 cuteCall = reinterpret_cast<CuteQMenuCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQMenuCall25 cuteCall = reinterpret_cast<CuteQMenuCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQMenuCall26 cuteCall = reinterpret_cast<CuteQMenuCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQMenuCall27 cuteCall = reinterpret_cast<CuteQMenuCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQMenuCall28 cuteCall = reinterpret_cast<CuteQMenuCall28>(taken[28]);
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
      CuteQMenuCall29 cuteCall = reinterpret_cast<CuteQMenuCall29>(taken[29]);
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
      CuteQMenuCall30 cuteCall = reinterpret_cast<CuteQMenuCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQMenuCall31 cuteCall = reinterpret_cast<CuteQMenuCall31>(taken[31]);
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
      CuteQMenuCall32 cuteCall = reinterpret_cast<CuteQMenuCall32>(taken[32]);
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
      CuteQMenuCall33 cuteCall = reinterpret_cast<CuteQMenuCall33>(taken[33]);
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
      CuteQMenuCall34 cuteCall = reinterpret_cast<CuteQMenuCall34>(taken[34]);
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
      CuteQMenuCall35 cuteCall = reinterpret_cast<CuteQMenuCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQMenuCall36 cuteCall = reinterpret_cast<CuteQMenuCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQMenuCall37 cuteCall = reinterpret_cast<CuteQMenuCall37>(taken[37]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQMenuCall38 cuteCall = reinterpret_cast<CuteQMenuCall38>(taken[38]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQMenuCall39 cuteCall = reinterpret_cast<CuteQMenuCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQMenuCall40 cuteCall = reinterpret_cast<CuteQMenuCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQMenuCall41 cuteCall = reinterpret_cast<CuteQMenuCall41>(taken[41]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQMenuCall42 cuteCall = reinterpret_cast<CuteQMenuCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQMenuCall43 cuteCall = reinterpret_cast<CuteQMenuCall43>(taken[43]);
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
      CuteQMenuCall44 cuteCall = reinterpret_cast<CuteQMenuCall44>(taken[44]);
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
      CuteQMenuCall45 cuteCall = reinterpret_cast<CuteQMenuCall45>(taken[45]);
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
      CuteQMenuCall46 cuteCall = reinterpret_cast<CuteQMenuCall46>(taken[46]);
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
      CuteQMenuCall47 cuteCall = reinterpret_cast<CuteQMenuCall47>(taken[47]);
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
    return cuteClassMeta ? cuteClassMeta : QMenu::metaObject();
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
    return QMenu::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMenu::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK5QMenu10metaObjectEv(const QMenu *self) {
  return self->metaObject();
}

//  void *QMenu::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN5QMenu11qt_metacastEPKc(QMenu *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMenu::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN5QMenu11qt_metacallEN11QMetaObject4CallEiPPv(
    QMenu *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMenu::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN5QMenu2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QMenu::tr(s, c, n));
}

//  By hand on 2026-12-24 (the ledger's P274): a menu that was made a plain
//  part of another widget, by 'setParent' or by a layout, is a window again
//  as it is opened, by the program or by a button. Qt asks its window
//  without a look whether it is one.
static QMenu *cuteOpensAsWindow(QMenu *menu) {
  QObject::connect(menu, &QMenu::aboutToShow, menu, [menu] {
    if (!menu->isWindow())
      menu->setParent(
          menu->parentWidget(), menu->windowFlags() | Qt::Popup);
  });
  return menu;
}

//  QMenu::QMenu(QWidget *parent)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN5QMenuC1EP7QWidget(QWidget *parent) {
  return cuteOpensAsWindow(new CuteQMenu(parent));
}

//  QMenu::QMenu(const QString &title, QWidget *parent)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN5QMenuC1ERK7QStringP7QWidget(
    const QString *title,
    QWidget *parent) {
  return cuteOpensAsWindow(new CuteQMenu(*title, parent));
}

//  QMenu::~QMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenuD1Ev(QMenu *self) {
  delete self;
}

#if QT_CONFIG(shortcut)
#if QT_DEPRECATED_SINCE(6, 4)
//  QAction *QMenu::addAction(const QString &text, const QObject *receiver,
//      const char *member, const QKeySequence &shortcut)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu9addActionERK7QStringPK7QObjectPKcRK12QKeySequence(
    QMenu *self,
    const QString *text,
    const QObject *receiver,
    const char *member,
    const QKeySequence *shortcut) {
  return self->addAction(*text, receiver, member, *shortcut);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
#if QT_DEPRECATED_SINCE(6, 4)
//  QAction *QMenu::addAction(const QIcon &icon, const QString &text, const
//      QObject *receiver, const char *member, const QKeySequence &shortcut)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu9addActionERK5QIconRK7QStringPK7QObjectPKcRK12QKeySequence(
    QMenu *self,
    const QIcon *icon,
    const QString *text,
    const QObject *receiver,
    const char *member,
    const QKeySequence *shortcut) {
  return self->addAction(*icon, *text, receiver, member, *shortcut);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)
#endif  // QT_CONFIG(shortcut)

//  QAction *QMenu::addMenu(QMenu *menu)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu7addMenuEPS_(QMenu *self, QMenu *menu) {
  return self->addMenu(menu);
}

//  QMenu *QMenu::addMenu(const QString &title)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN5QMenu7addMenuERK7QString(
    QMenu *self,
    const QString *title) {
  return self->addMenu(*title);
}

//  QMenu *QMenu::addMenu(const QIcon &icon, const QString &title)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN5QMenu7addMenuERK5QIconRK7QString(
    QMenu *self,
    const QIcon *icon,
    const QString *title) {
  return self->addMenu(*icon, *title);
}

//  QAction *QMenu::addSeparator()
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu12addSeparatorEv(QMenu *self) {
  return self->addSeparator();
}

//  QAction *QMenu::addSection(const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu10addSectionERK7QString(
    QMenu *self,
    const QString *text) {
  return self->addSection(*text);
}

//  QAction *QMenu::addSection(const QIcon &icon, const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu10addSectionERK5QIconRK7QString(
    QMenu *self,
    const QIcon *icon,
    const QString *text) {
  return self->addSection(*icon, *text);
}

//  QAction *QMenu::insertMenu(QAction *before, QMenu *menu)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu10insertMenuEP7QActionPS_(
    QMenu *self,
    QAction *before,
    QMenu *menu) {
  return self->insertMenu(before, menu);
}

//  QAction *QMenu::insertSeparator(QAction *before)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu15insertSeparatorEP7QAction(
    QMenu *self,
    QAction *before) {
  return self->insertSeparator(before);
}

//  QAction *QMenu::insertSection(QAction *before, const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu13insertSectionEP7QActionRK7QString(
    QMenu *self,
    QAction *before,
    const QString *text) {
  return self->insertSection(before, *text);
}

//  QAction *QMenu::insertSection(QAction *before, const QIcon &icon, const
//      QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu13insertSectionEP7QActionRK5QIconRK7QString(
    QMenu *self,
    QAction *before,
    const QIcon *icon,
    const QString *text) {
  return self->insertSection(before, *icon, *text);
}

//  bool QMenu::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QMenu7isEmptyEv(const QMenu *self) {
  return self->isEmpty();
}

//  void QMenu::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu5clearEv(QMenu *self) {
  self->clear();
}

//  void QMenu::setTearOffEnabled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu17setTearOffEnabledEb(QMenu *self, bool a0) {
  self->setTearOffEnabled(a0);
}

//  bool QMenu::isTearOffEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QMenu16isTearOffEnabledEv(const QMenu *self) {
  return self->isTearOffEnabled();
}

//  bool QMenu::isTearOffMenuVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QMenu20isTearOffMenuVisibleEv(const QMenu *self) {
  return self->isTearOffMenuVisible();
}

//  void QMenu::showTearOffMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu15showTearOffMenuEv(QMenu *self) {
  self->showTearOffMenu();
}

//  void QMenu::showTearOffMenu(const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu15showTearOffMenuERK6QPoint(
    QMenu *self,
    const QPoint *pos) {
  self->showTearOffMenu(*pos);
}

//  void QMenu::hideTearOffMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu15hideTearOffMenuEv(QMenu *self) {
  self->hideTearOffMenu();
}

//  void QMenu::setDefaultAction(QAction *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu16setDefaultActionEP7QAction(QMenu *self, QAction *a0) {
  self->setDefaultAction(a0);
}

//  QAction *QMenu::defaultAction() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK5QMenu13defaultActionEv(const QMenu *self) {
  return self->defaultAction();
}

//  void QMenu::setActiveAction(QAction *act)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu15setActiveActionEP7QAction(QMenu *self, QAction *act) {
  self->setActiveAction(act);
}

//  QAction *QMenu::activeAction() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK5QMenu12activeActionEv(const QMenu *self) {
  return self->activeAction();
}

//  void QMenu::popup(const QPoint &pos, QAction *at)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu5popupERK6QPointP7QAction(
    QMenu *self,
    const QPoint *pos,
    QAction *at) {
  self->popup(*pos, at);
}

//  QAction *QMenu::exec()
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu4execEv(QMenu *self) {
  return self->exec();
}

//  QAction *QMenu::exec(const QPoint &pos, QAction *at)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu4execERK6QPointP7QAction(
    QMenu *self,
    const QPoint *pos,
    QAction *at) {
  return self->exec(*pos, at);
}

//  QAction *QMenu::exec(const QList<QAction *> &actions, const QPoint &pos,
//      QAction *at, QWidget *parent)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN5QMenu4execERK5QListIP7QActionERK6QPointS2_P7QWidget(
    const QList<QAction *> *actions,
    const QPoint *pos,
    QAction *at,
    QWidget *parent) {
  return QMenu::exec(*actions, *pos, at, parent);
}

//  QSize QMenu::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QMenu8sizeHintEv(const QMenu *self) {
  return new QSize(self->sizeHint());
}

//  QRect QMenu::actionGeometry(QAction *a0) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK5QMenu14actionGeometryEP7QAction(
    const QMenu *self,
    QAction *a0) {
  return new QRect(self->actionGeometry(a0));
}

//  QAction *QMenu::actionAt(const QPoint &a0) const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK5QMenu8actionAtERK6QPoint(
    const QMenu *self,
    const QPoint *a0) {
  return self->actionAt(*a0);
}

//  QAction *QMenu::menuAction() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK5QMenu10menuActionEv(const QMenu *self) {
  return self->menuAction();
}

//  QMenu *QMenu::menuInAction(const QAction *action)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN5QMenu12menuInActionEPK7QAction(const QAction *action) {
  return QMenu::menuInAction(action);
}

//  QString QMenu::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5QMenu5titleEv(const QMenu *self) {
  return new QString(self->title());
}

//  void QMenu::setTitle(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu8setTitleERK7QString(QMenu *self, const QString *title) {
  self->setTitle(*title);
}

//  QIcon QMenu::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK5QMenu4iconEv(const QMenu *self) {
  return new QIcon(self->icon());
}

//  void QMenu::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu7setIconERK5QIcon(QMenu *self, const QIcon *icon) {
  self->setIcon(*icon);
}

//  void QMenu::setNoReplayFor(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu14setNoReplayForEP7QWidget(
    QMenu *self,
    QWidget *widget) {
  self->setNoReplayFor(widget);
}

//  bool QMenu::separatorsCollapsible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QMenu21separatorsCollapsibleEv(const QMenu *self) {
  return self->separatorsCollapsible();
}

//  void QMenu::setSeparatorsCollapsible(bool collapse)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu24setSeparatorsCollapsibleEb(
    QMenu *self,
    bool collapse) {
  self->setSeparatorsCollapsible(collapse);
}

//  bool QMenu::toolTipsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QMenu15toolTipsVisibleEv(const QMenu *self) {
  return self->toolTipsVisible();
}

//  void QMenu::setToolTipsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu18setToolTipsVisibleEb(QMenu *self, bool visible) {
  self->setToolTipsVisible(visible);
}

//  void QMenu::aboutToShow()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu11aboutToShowEv(QMenu *self) {
  self->aboutToShow();
}

//  void QMenu::aboutToHide()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu11aboutToHideEv(QMenu *self) {
  self->aboutToHide();
}

//  void QMenu::triggered(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu9triggeredEP7QAction(QMenu *self, QAction *action) {
  self->triggered(action);
}

//  void QMenu::hovered(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu7hoveredEP7QAction(QMenu *self, QAction *action) {
  self->hovered(action);
}

//  int QMenu::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QMenu11columnCountEv(const QMenu *self) {
  return self->columnCount();
}

//  void QMenu::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu11changeEventEP6QEvent(QMenu *self, QEvent *a0) {
  self->changeEvent(a0);
}

//  void QMenu::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu13keyPressEventEP9QKeyEvent(QMenu *self, QKeyEvent *a0) {
  self->keyPressEvent(a0);
}

//  void QMenu::mouseReleaseEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu17mouseReleaseEventEP11QMouseEvent(
    QMenu *self,
    QMouseEvent *a0) {
  self->mouseReleaseEvent(a0);
}

//  void QMenu::mousePressEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu15mousePressEventEP11QMouseEvent(
    QMenu *self,
    QMouseEvent *a0) {
  self->mousePressEvent(a0);
}

//  void QMenu::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu14mouseMoveEventEP11QMouseEvent(
    QMenu *self,
    QMouseEvent *a0) {
  self->mouseMoveEvent(a0);
}

#if QT_CONFIG(wheelevent)
//  void QMenu::wheelEvent(QWheelEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu10wheelEventEP11QWheelEvent(
    QMenu *self,
    QWheelEvent *a0) {
  self->wheelEvent(a0);
}
#endif  // QT_CONFIG(wheelevent)

//  void QMenu::enterEvent(QEnterEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu10enterEventEP11QEnterEvent(
    QMenu *self,
    QEnterEvent *a0) {
  self->enterEvent(a0);
}

//  void QMenu::leaveEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu10leaveEventEP6QEvent(QMenu *self, QEvent *a0) {
  self->leaveEvent(a0);
}

//  void QMenu::hideEvent(QHideEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu9hideEventEP10QHideEvent(QMenu *self, QHideEvent *a0) {
  self->hideEvent(a0);
}

//  void QMenu::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu10paintEventEP11QPaintEvent(
    QMenu *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QMenu::actionEvent(QActionEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu11actionEventEP12QActionEvent(
    QMenu *self,
    QActionEvent *a0) {
  self->actionEvent(a0);
}

//  void QMenu::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QMenu10timerEventEP11QTimerEvent(
    QMenu *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

//  bool QMenu::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN5QMenu5eventEP6QEvent(QMenu *self, QEvent *a0) {
  return self->event(a0);
}

//  bool QMenu::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_ZN5QMenu18focusNextPrevChildEb(QMenu *self, bool next) {
  return self->focusNextPrevChild(next);
}

//  void QMenu::initStyleOption(QStyleOptionMenuItem *option, const QAction
//      *action) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK5QMenu15initStyleOptionEP20QStyleOptionMenuItemPK7QAction(
    const QMenu *self,
    QStyleOptionMenuItem *option,
    const QAction *action) {
  self->initStyleOption(option, action);
}

//  a Python function taken by a CuteQMenu, for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMenu(QMenu *self, const char *key, void *call) {
  return static_cast<CuteQMenu *>(self)->take(key, call);
}

//  the method list moc wrote for QMenu, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMenu() {
  return &QMenu::staticMetaObject;
}

//  QSize QMenu::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK5QMenu8sizeHintEv(const QMenu *self) {
  return new QSize(self->QMenu::sizeHint());
}

//  void QMenu::changeEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu11changeEventEP6QEvent(QMenu *self, QEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::changeEvent(a0);
}

//  void QMenu::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu13keyPressEventEP9QKeyEvent(
    QMenu *self,
    QKeyEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::keyPressEvent(a0);
}

//  void QMenu::mouseReleaseEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu17mouseReleaseEventEP11QMouseEvent(
    QMenu *self,
    QMouseEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::mouseReleaseEvent(a0);
}

//  void QMenu::mousePressEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu15mousePressEventEP11QMouseEvent(
    QMenu *self,
    QMouseEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::mousePressEvent(a0);
}

//  void QMenu::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu14mouseMoveEventEP11QMouseEvent(
    QMenu *self,
    QMouseEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::mouseMoveEvent(a0);
}

#if QT_CONFIG(wheelevent)
//  void QMenu::wheelEvent(QWheelEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu10wheelEventEP11QWheelEvent(
    QMenu *self,
    QWheelEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::wheelEvent(a0);
}
#endif  // QT_CONFIG(wheelevent)

//  void QMenu::enterEvent(QEnterEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu10enterEventEP11QEnterEvent(
    QMenu *self,
    QEnterEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::enterEvent(a0);
}

//  void QMenu::leaveEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu10leaveEventEP6QEvent(QMenu *self, QEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::leaveEvent(a0);
}

//  void QMenu::hideEvent(QHideEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu9hideEventEP10QHideEvent(
    QMenu *self,
    QHideEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::hideEvent(a0);
}

//  void QMenu::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu10paintEventEP11QPaintEvent(
    QMenu *self,
    QPaintEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::paintEvent(a0);
}

//  void QMenu::actionEvent(QActionEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu11actionEventEP12QActionEvent(
    QMenu *self,
    QActionEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::actionEvent(a0);
}

//  void QMenu::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QMenu10timerEventEP11QTimerEvent(
    QMenu *self,
    QTimerEvent *a0) {
  static_cast<OwnQMenu *>(self)->OwnQMenu::timerEvent(a0);
}

//  bool QMenu::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN5QMenu5eventEP6QEvent(QMenu *self, QEvent *a0) {
  return static_cast<OwnQMenu *>(self)->OwnQMenu::event(a0);
}

//  bool QMenu::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN5QMenu18focusNextPrevChildEb(QMenu *self, bool next) {
  return static_cast<OwnQMenu *>(self)->OwnQMenu::focusNextPrevChild(next);
}

//  void QMenu::initStyleOption(QStyleOptionMenuItem *option, const QAction
//      *action) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK5QMenu15initStyleOptionEP20QStyleOptionMenuItemPK7QAction(
    const QMenu *self,
    QStyleOptionMenuItem *option,
    const QAction *action) {
  static_cast<const OwnQMenu *>(self)->OwnQMenu::initStyleOption(
      option,
      action);
}

//  QPlatformMenu *QMenu::platformMenu()
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_cute_menu_platform_menu(QMenu *self) {
  return self->platformMenu();
}

//  void QMenu::setPlatformMenu(QPlatformMenu *platformMenu)
extern "C" Q_DECL_EXPORT
void ritual_cute_menu_set_platform_menu(
    QMenu *self,
    QPlatformMenu *platformMenu) {
  self->setPlatformMenu(platformMenu);
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)
