//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qcombobox_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qcombobox_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qcombobox_p.h>
#include <QtWidgets/qstylepainter.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/qpa/qplatformmenu.h>
#include <QtGui/qpa/qplatformwindow.h>
#include <QtGui/qpa/qplatformwindow_p.h>
#include <QtWidgets/qlineedit.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qlistview.h>
#if QT_CONFIG(tableview)
#include <QtWidgets/qtableview.h>
#endif
#include <QtWidgets/qabstractitemdelegate.h>
#include <QtCore/qmap.h>
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#include <QtGui/qevent.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/qscrollbar.h>
#if QT_CONFIG(treeview)
#include <QtWidgets/qtreeview.h>
#endif
#include <QtWidgets/qheaderview.h>
#include <QtCore/qmath.h>
#include <QtCore/qmetaobject.h>
#if QT_CONFIG(proxymodel)
#include <QtCore/qabstractproxymodel.h>
#endif
#include <QtGui/qstylehints.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qhighdpiscaling_p.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtWidgets/private/qabstractscrollarea_p.h>
#include <QtWidgets/private/qlineedit_p.h>
#if QT_CONFIG(completer)
#include <QtWidgets/private/qcompleter_p.h>
#endif
#include <QtCore/qdebug.h>
#if QT_CONFIG(effects)
# include <QtWidgets/private/qeffects_p.h>
#endif
#include <QtWidgets/private/qstyle_p.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qstandarditemmodel.h>
#include <QtGui/qpainter.h>
#include <QtCore/qpointer.h>
#include <array>
#include <chrono>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/widgets/qcombobox.cpp, line 151, as _ZN24QComboBoxPrivateScroller10enterEventEP11QEnterEvent
inline void QComboBoxPrivateScroller::enterEvent(QEnterEvent *)
{
    startTimer();
}

//  from src/widgets/widgets/qcombobox.cpp, line 156, as _ZN24QComboBoxPrivateScroller10leaveEventEP6QEvent
inline void QComboBoxPrivateScroller::leaveEvent(QEvent *)
{
    stopTimer();
}

//  from src/widgets/widgets/qcombobox.cpp, line 189, as _ZN24QComboBoxPrivateScroller10paintEventEP11QPaintEvent
inline void QComboBoxPrivateScroller::paintEvent(QPaintEvent *)
{
    QPainter p(this);
    QStyleOptionMenuItem menuOpt;
    menuOpt.initFrom(this);
    menuOpt.checkType = QStyleOptionMenuItem::NotCheckable;
    menuOpt.menuRect = rect();
    menuOpt.maxIconWidth = 0;
    menuOpt.reservedShortcutWidth = 0;
    menuOpt.menuItemType = QStyleOptionMenuItem::Scroller;
    if (sliderAction == QAbstractSlider::SliderSingleStepAdd)
        menuOpt.state |= QStyle::State_DownArrow;
    p.eraseRect(rect());
    style()->drawControl(QStyle::CE_MenuScroller, &menuOpt, &p);
}

//  from src/widgets/widgets/qcombobox.cpp, line 161, as _ZN24QComboBoxPrivateScroller10timerEventEP11QTimerEvent
inline void QComboBoxPrivateScroller::timerEvent(QTimerEvent *e)
{
    if (e->matches(timer)) {
        emit doScroll(sliderAction);
        if (fast) {
            emit doScroll(sliderAction);
            emit doScroll(sliderAction);
        }
    }
}

//  from src/widgets/widgets/qcombobox.cpp, line 136, as _ZNK24QComboBoxPrivateScroller8sizeHintEv
inline QSize QComboBoxPrivateScroller::sizeHint() const
{
    return QSize(20, style()->pixelMetric(QStyle::PM_MenuScrollerHeight, nullptr, this));
}

//  from src/widgets/widgets/qcombobox.cpp, line 172, as _ZN24QComboBoxPrivateScroller9hideEventEP10QHideEvent
inline void QComboBoxPrivateScroller::hideEvent(QHideEvent *)
{
    stopTimer();
}

//  from src/widgets/widgets/qcombobox.cpp, line 177, as _ZN24QComboBoxPrivateScroller14mouseMoveEventEP11QMouseEvent
inline void QComboBoxPrivateScroller::mouseMoveEvent(QMouseEvent *e)
{
    // Enable fast scrolling if the cursor is directly above or below the popup.
    const int mouseX = e->position().toPoint().x();
    const int mouseY = e->position().toPoint().y();
    const bool horizontallyInside = pos().x() < mouseX && mouseX < rect().right() + 1;
    const bool verticallyOutside = (sliderAction == QAbstractSlider::SliderSingleStepAdd) ?
                rect().bottom() + 1 < mouseY : mouseY < pos().y();

    fast = horizontallyInside && verticallyOutside;
}

//  from src/widgets/widgets/qcombobox.cpp, line 141, as _ZN24QComboBoxPrivateScroller9stopTimerEv
inline void QComboBoxPrivateScroller::stopTimer()
{
    timer.stop();
}
//  -----------------------------------------------------------------------

//  Only a class built on QComboBoxPrivateScroller may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQComboBoxPrivateScroller : QComboBoxPrivateScroller {
  using QComboBoxPrivateScroller::leaveEvent;
  using QComboBoxPrivateScroller::hideEvent;
  using QComboBoxPrivateScroller::mouseMoveEvent;
  using QComboBoxPrivateScroller::paintEvent;
};

//  A QComboBoxPrivateScroller that Python can take functions over in. Every QComboBoxPrivateScroller
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(combobox)
typedef const QSize * (*CuteQComboBoxPrivateScrollerCall0)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxPrivateScrollerCall1)(const void *, QEnterEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxPrivateScrollerCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxPrivateScrollerCall3)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxPrivateScrollerCall4)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxPrivateScrollerCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxPrivateScrollerCall6)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(combobox)
typedef int (*CuteQComboBoxPrivateScrollerCall7)(const void *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall8)(const void *, bool, int *);
typedef const QSize * (*CuteQComboBoxPrivateScrollerCall9)(const void *, int *);
typedef int (*CuteQComboBoxPrivateScrollerCall10)(const void *, int, int *);
typedef bool (*CuteQComboBoxPrivateScrollerCall11)(const void *, int *);
typedef void * (*CuteQComboBoxPrivateScrollerCall12)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQComboBoxPrivateScrollerCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxPrivateScrollerCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall16)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQComboBoxPrivateScrollerCall17)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQComboBoxPrivateScrollerCall18)(const void *, QKeyEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall19)(const void *, QKeyEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall21)(const void *, QFocusEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall22)(const void *, QMoveEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall23)(const void *, QResizeEvent *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall24)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQComboBoxPrivateScrollerCall25)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQComboBoxPrivateScrollerCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQComboBoxPrivateScrollerCall27)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxPrivateScrollerCall28)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxPrivateScrollerCall29)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxPrivateScrollerCall30)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxPrivateScrollerCall31)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxPrivateScrollerCall32)(const void *, QShowEvent *, int *);
typedef bool (*CuteQComboBoxPrivateScrollerCall33)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall34)(const void *, QEvent *, int *);
typedef int (*CuteQComboBoxPrivateScrollerCall35)(const void *, int, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQComboBoxPrivateScrollerCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQComboBoxPrivateScrollerCall38)(const void *, int *);
typedef void (*CuteQComboBoxPrivateScrollerCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQComboBoxPrivateScrollerCall40)(const void *, int, int *);
typedef bool (*CuteQComboBoxPrivateScrollerCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQComboBoxPrivateScrollerCall42)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxPrivateScrollerCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxPrivateScrollerCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxPrivateScrollerCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxPrivateScrollerCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQComboBoxPrivateScroller : public QComboBoxPrivateScroller {
public:
  using QComboBoxPrivateScroller::QComboBoxPrivateScroller;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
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
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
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
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[24] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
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

#if QT_CONFIG(combobox)
  //  QSize QComboBoxPrivateScroller::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall0 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QComboBoxPrivateScroller::sizeHint();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBoxPrivateScroller::enterEvent(QEnterEvent *a0)
  void enterEvent(QEnterEvent *a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall1 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall1>(taken[1]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBoxPrivateScroller::enterEvent(a0);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBoxPrivateScroller::leaveEvent(QEvent *a0)
  void leaveEvent(QEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall2 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBoxPrivateScroller::leaveEvent(a0);
  }
#endif  // QT_CONFIG(combobox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
  //  void QComboBoxPrivateScroller::timerEvent(QTimerEvent *e)
  void timerEvent(QTimerEvent *e) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall3 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall3>(taken[3]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBoxPrivateScroller::timerEvent(e);
  }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(combobox)
  //  void QComboBoxPrivateScroller::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall4 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBoxPrivateScroller::hideEvent(a0);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBoxPrivateScroller::mouseMoveEvent(QMouseEvent *e)
  void mouseMoveEvent(QMouseEvent *e) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall5 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall5>(taken[5]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBoxPrivateScroller::mouseMoveEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBoxPrivateScroller::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall6 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBoxPrivateScroller::paintEvent(a0);
  }
#endif  // QT_CONFIG(combobox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall7 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall8 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall8>(taken[8]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall9 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall9>(taken[9]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall10 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall11 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall12 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall13 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall14 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall15 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall16 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall17 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall18 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall19 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall20 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall21 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall22 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall23 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall24 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall25 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall26 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall27 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall28 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall29 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall30 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall31 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall32 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall33 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall33>(taken[33]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall34 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall34>(taken[34]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall35 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall35>(taken[35]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall36 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall36>(taken[36]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall37 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall38 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall39 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall40 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall40>(taken[40]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQComboBoxPrivateScrollerCall41 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall41>(taken[41]);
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
      CuteQComboBoxPrivateScrollerCall42 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall42>(taken[42]);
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
      CuteQComboBoxPrivateScrollerCall43 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall43>(taken[43]);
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
      CuteQComboBoxPrivateScrollerCall44 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall44>(taken[44]);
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
      CuteQComboBoxPrivateScrollerCall45 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall45>(taken[45]);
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
      CuteQComboBoxPrivateScrollerCall46 cuteCall = reinterpret_cast<CuteQComboBoxPrivateScrollerCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : QComboBoxPrivateScroller::metaObject();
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
    return QComboBoxPrivateScroller::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QComboBoxPrivateScroller::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QComboBoxPrivateScroller10metaObjectEv(
    const QComboBoxPrivateScroller *self) {
  return self->metaObject();
}

//  void *QComboBoxPrivateScroller::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QComboBoxPrivateScroller11qt_metacastEPKc(
    QComboBoxPrivateScroller *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QComboBoxPrivateScroller::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QComboBoxPrivateScroller11qt_metacallEN11QMetaObject4CallEiPPv(
    QComboBoxPrivateScroller *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QComboBoxPrivateScroller::~QComboBoxPrivateScroller()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScrollerD1Ev(
    QComboBoxPrivateScroller *self) {
  delete self;
}

//  QSize QComboBoxPrivateScroller::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK24QComboBoxPrivateScroller8sizeHintEv(
    const QComboBoxPrivateScroller *self) {
  return new QSize(self->sizeHint());
}

//  void QComboBoxPrivateScroller::stopTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller9stopTimerEv(
    QComboBoxPrivateScroller *self) {
  self->stopTimer();
}

//  void QComboBoxPrivateScroller::enterEvent(QEnterEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller10enterEventEP11QEnterEvent(
    QComboBoxPrivateScroller *self,
    QEnterEvent *a0) {
  self->enterEvent(a0);
}

//  void QComboBoxPrivateScroller::leaveEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller10leaveEventEP6QEvent(
    QComboBoxPrivateScroller *self,
    QEvent *a0) {
  self->leaveEvent(a0);
}

//  void QComboBoxPrivateScroller::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller10timerEventEP11QTimerEvent(
    QComboBoxPrivateScroller *self,
    QTimerEvent *e) {
  self->timerEvent(e);
}

//  void QComboBoxPrivateScroller::hideEvent(QHideEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller9hideEventEP10QHideEvent(
    QComboBoxPrivateScroller *self,
    QHideEvent *a0) {
  self->hideEvent(a0);
}

//  void QComboBoxPrivateScroller::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller14mouseMoveEventEP11QMouseEvent(
    QComboBoxPrivateScroller *self,
    QMouseEvent *e) {
  self->mouseMoveEvent(e);
}

//  void QComboBoxPrivateScroller::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller10paintEventEP11QPaintEvent(
    QComboBoxPrivateScroller *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QComboBoxPrivateScroller::doScroll(int action)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QComboBoxPrivateScroller8doScrollEi(
    QComboBoxPrivateScroller *self,
    int action) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QComboBoxPrivateScroller")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "doScroll(int)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "doScroll(int)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&action)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQComboBoxPrivateScroller, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QComboBoxPrivateScroller(
    QComboBoxPrivateScroller *self,
    const char *key,
    void *call) {
  return static_cast<CuteQComboBoxPrivateScroller *>(self)->take(key, call);
}

//  the method list moc wrote for QComboBoxPrivateScroller, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QComboBoxPrivateScroller() {
  return &QComboBoxPrivateScroller::staticMetaObject;
}

//  QSize QComboBoxPrivateScroller::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK24QComboBoxPrivateScroller8sizeHintEv(
    const QComboBoxPrivateScroller *self) {
  return new QSize(self->QComboBoxPrivateScroller::sizeHint());
}

//  void QComboBoxPrivateScroller::leaveEvent(QEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QComboBoxPrivateScroller10leaveEventEP6QEvent(
    QComboBoxPrivateScroller *self,
    QEvent *a0) {
  static_cast<OwnQComboBoxPrivateScroller *>(self)->OwnQComboBoxPrivateScroller::leaveEvent(
      a0);
}

//  void QComboBoxPrivateScroller::hideEvent(QHideEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QComboBoxPrivateScroller9hideEventEP10QHideEvent(
    QComboBoxPrivateScroller *self,
    QHideEvent *a0) {
  static_cast<OwnQComboBoxPrivateScroller *>(self)->OwnQComboBoxPrivateScroller::hideEvent(
      a0);
}

//  void QComboBoxPrivateScroller::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QComboBoxPrivateScroller14mouseMoveEventEP11QMouseEvent(
    QComboBoxPrivateScroller *self,
    QMouseEvent *e) {
  static_cast<OwnQComboBoxPrivateScroller *>(self)->OwnQComboBoxPrivateScroller::mouseMoveEvent(
      e);
}

//  void QComboBoxPrivateScroller::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QComboBoxPrivateScroller10paintEventEP11QPaintEvent(
    QComboBoxPrivateScroller *self,
    QPaintEvent *a0) {
  static_cast<OwnQComboBoxPrivateScroller *>(self)->OwnQComboBoxPrivateScroller::paintEvent(
      a0);
}

#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(combobox)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(combobox)
#if QT_CONFIG(combobox)

//  reads the data member QAbstractSlider::SliderAction
//      QComboBoxPrivateScroller::sliderAction
extern "C" Q_DECL_EXPORT
QAbstractSlider::SliderAction ritual_get_24QComboBoxPrivateScroller12sliderAction(
    QComboBoxPrivateScroller *self) {
  return self->sliderAction;
}

//  writes the data member QAbstractSlider::SliderAction
//      QComboBoxPrivateScroller::sliderAction
extern "C" Q_DECL_EXPORT
void ritual_set_24QComboBoxPrivateScroller12sliderAction(
    QComboBoxPrivateScroller *self,
    QAbstractSlider::SliderAction value) {
  self->sliderAction = value;
}

//  reads the data member bool QComboBoxPrivateScroller::fast
extern "C" Q_DECL_EXPORT
bool ritual_get_24QComboBoxPrivateScroller4fast(
    QComboBoxPrivateScroller *self) {
  return self->fast;
}

//  writes the data member bool QComboBoxPrivateScroller::fast
extern "C" Q_DECL_EXPORT
void ritual_set_24QComboBoxPrivateScroller4fast(
    QComboBoxPrivateScroller *self,
    bool value) {
  self->fast = value;
}

#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(combobox)
