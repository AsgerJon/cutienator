//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineWid
//  gets/6.12.0/QtWebEngineWidgets/private/autofillpopupwidget_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebEngineWidgets/QtWebEngineWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/6.12.0/QtWebEngineWidgets/private/autofillpopupwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/private/autofillpopupwidget_p.h>
#include <QtWebEngineWidgets/qwebengineview.h>
#include <QtWidgets/QApplication>
#include <QtWidgets/QBoxLayout>
#include <QtCore/QEvent>
#include <QtGui/QKeyEvent>
#include <QtWidgets/QListView>
#include <QtGui/QMouseEvent>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebengine/src/webenginewidgets/ui/autofillpopupwidget.cpp, line 183, as _ZN19QtWebEngineWidgetUI19AutofillPopupWidget15keyReleaseEventEP9QKeyEvent
namespace QtWebEngineWidgetUI {
inline void AutofillPopupWidget::keyReleaseEvent(QKeyEvent *event)
{
    // Do not forward release events of the overridden key presses.
    switch (event->key()) {
    case Qt::Key_Up:
    case Qt::Key_Down:
    case Qt::Key_PageUp:
    case Qt::Key_PageDown:
    case Qt::Key_Escape:
    case Qt::Key_Enter:
    case Qt::Key_Return:
        return;
    default:
        break;
    }

    QCoreApplication::sendEvent(m_webEngineView->focusWidget(), event);
}
}  // namespace QtWebEngineWidgetUI

//  from ../qtwebengine/src/webenginewidgets/ui/autofillpopupwidget.cpp, line 62, as _ZN19QtWebEngineWidgetUI19AutofillPopupWidgetD1Ev
namespace QtWebEngineWidgetUI {
inline AutofillPopupWidget::~AutofillPopupWidget() { }
}  // namespace QtWebEngineWidgetUI
//  -----------------------------------------------------------------------

//  Only a class built on QtWebEngineWidgetUI::AutofillPopupWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtWebEngineWidgetUI_AutofillPopupWidget : QtWebEngineWidgetUI::AutofillPopupWidget {
  using QtWebEngineWidgetUI::AutofillPopupWidget::keyReleaseEvent;
};

//  A QtWebEngineWidgetUI::AutofillPopupWidget that Python can take functions over in. Every QtWebEngineWidgetUI::AutofillPopupWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall1)(const void *, QKeyEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall2)(const void *, QKeyEvent *, int *);
typedef const QSize * (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall3)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall5)(const void *, QPaintEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall6)(const void *, QEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall7)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall8)(const void *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall9)(const void *, bool, int *);
typedef const QSize * (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall10)(const void *, int *);
typedef int (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall11)(const void *, int, int *);
typedef bool (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall12)(const void *, int *);
typedef void * (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall13)(const void *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall17)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall19)(const void *, QFocusEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall21)(const void *, QEnterEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall22)(const void *, QEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall23)(const void *, QMoveEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall24)(const void *, QResizeEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall25)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall26)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall27)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall28)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall29)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall30)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall31)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall32)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall33)(const void *, QShowEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall34)(const void *, QHideEvent *, int *);
typedef int (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall35)(const void *, int, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall38)(const void *, int *);
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall40)(const void *, int, int *);
typedef bool (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall42)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtWebEngineWidgetUI_AutofillPopupWidget : public QtWebEngineWidgetUI::AutofillPopupWidget {
public:
  using QtWebEngineWidgetUI::AutofillPopupWidget::AutofillPopupWidget;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[13] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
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
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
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
  //  bool QtWebEngineWidgetUI::AutofillPopupWidget::eventFilter(QObject
  //      *object, QEvent *event)
  bool eventFilter(QObject *object, QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall0 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall0>(taken[0]);
      bool given = call(this, object, event, &handled);
      if (handled) return given;
    }
    return QtWebEngineWidgetUI::AutofillPopupWidget::eventFilter(object, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void
  //      QtWebEngineWidgetUI::AutofillPopupWidget::keyPressEvent(QKeyEvent
  //      *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall1 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall1>(taken[1]);
      call(this, event, &handled);
      if (handled) return;
    }
    QtWebEngineWidgetUI::AutofillPopupWidget::keyPressEvent(event);
  }

  //  void
  //      QtWebEngineWidgetUI::AutofillPopupWidget::keyReleaseEvent(QKeyEve
  //      nt *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall2 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QtWebEngineWidgetUI::AutofillPopupWidget::keyReleaseEvent(event);
  }

  //  QSize QFrame::sizeHint() const
  QSize sizeHint() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall3 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall3>(taken[3]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QFrame::sizeHint();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QFrame::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[4]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall4 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall4>(taken[4]);
      bool given = call(this, e, &handled);
      if (handled) return given;
    }
    return QFrame::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QFrame::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[5]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall5 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall5>(taken[5]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QFrame::paintEvent(a0);
  }

  //  void QFrame::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall6 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall6>(taken[6]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall7 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall7>(taken[7]);
      call(this, option, &handled);
      if (handled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall8 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall8>(taken[8]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[9]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall9 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall9>(taken[9]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall10 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall10>(taken[10]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall11 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall11>(taken[11]);
      int given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[12]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall12 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall12>(taken[12]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[13]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall13 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall13>(taken[13]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall14 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall15 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall15>(taken[15]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall16 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall16>(taken[16]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall17 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall17>(taken[17]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall18 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall19 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall19>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall20 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall20>(taken[20]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[21]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall21 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall21>(taken[21]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall22 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall23 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall23>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall24 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall25 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[26]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall26 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[27]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall27 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall27>(taken[27]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[28]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall28 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall28>(taken[28]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[29]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall29 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall29>(taken[29]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[30]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall30 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall30>(taken[30]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[31]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall31 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall31>(taken[31]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[32]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall32 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall32>(taken[32]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[33]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall33 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall33>(taken[33]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[34]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall34 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall34>(taken[34]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::hideEvent(event);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall35 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall35>(taken[35]);
      int given = call(this, static_cast<int>(a0), &handled);
      if (handled) return given;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall36 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall36>(taken[36]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall37 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall37>(taken[37]);
      void * given = call(this, offset, &handled);
      if (handled) return static_cast<QPaintDevice *>(given);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall38 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall38>(taken[38]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPainter *>(given);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall39 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall39>(taken[39]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall40 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall40>(taken[40]);
      const QVariant * given = call(this, static_cast<int>(a0), &handled);
      if (handled && given) return *given;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall41 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall41>(taken[41]);
      bool given = call(this, next, &handled);
      if (handled) return given;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[42]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall42 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall42>(taken[42]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[43]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall43 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall43>(taken[43]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[44]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall44 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall44>(taken[44]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[45]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall45 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall45>(taken[45]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[46]) {
      int handled = 0;
      CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall46 call = reinterpret_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidgetCall46>(taken[46]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QtWebEngineWidgetUI::AutofillPopupWidget::metaObject();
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
    return QtWebEngineWidgetUI::AutofillPopupWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtWebEngineWidgetUI::AutofillPopupWidget::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QtWebEngineWidgetUI19AutofillPopupWidget10metaObjectEv(
    const QtWebEngineWidgetUI::AutofillPopupWidget *self) {
  return self->metaObject();
}

//  void *QtWebEngineWidgetUI::AutofillPopupWidget::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QtWebEngineWidgetUI19AutofillPopupWidget11qt_metacastEPKc(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QtWebEngineWidgetUI::AutofillPopupWidget::qt_metacall(QMetaObject::Ca
//      ll a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QtWebEngineWidgetUI19AutofillPopupWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QtWebEngineWidgetUI::AutofillPopupWidget::~AutofillPopupWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtWebEngineWidgetUI19AutofillPopupWidgetD1Ev(
    QtWebEngineWidgetUI::AutofillPopupWidget *self) {
  delete self;
}

//  bool QtWebEngineWidgetUI::AutofillPopupWidget::eventFilter(QObject
//      *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtWebEngineWidgetUI19AutofillPopupWidget11eventFilterEP7QObjectP6QEvent(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QObject *object,
    QEvent *event) {
  return self->eventFilter(object, event);
}

//  void QtWebEngineWidgetUI::AutofillPopupWidget::keyPressEvent(QKeyEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtWebEngineWidgetUI19AutofillPopupWidget13keyPressEventEP9QKeyEvent(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

//  void QtWebEngineWidgetUI::AutofillPopupWidget::keyReleaseEvent(QKeyEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtWebEngineWidgetUI19AutofillPopupWidget15keyReleaseEventEP9QKeyEvent(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QKeyEvent *event) {
  self->keyReleaseEvent(event);
}

//  a Python function taken by a CuteQtWebEngineWidgetUI_AutofillPopupWidget,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtWebEngineWidgetUI_AutofillPopupWidget(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtWebEngineWidgetUI_AutofillPopupWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QtWebEngineWidgetUI::AutofillPopupWidget,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtWebEngineWidgetUI_AutofillPopupWidget() {
  return &QtWebEngineWidgetUI::AutofillPopupWidget::staticMetaObject;
}

//  void QtWebEngineWidgetUI::AutofillPopupWidget::keyReleaseEvent(QKeyEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QtWebEngineWidgetUI19AutofillPopupWidget15keyReleaseEventEP9QKeyEvent(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QKeyEvent *event) {
  static_cast<OwnQtWebEngineWidgetUI_AutofillPopupWidget *>(self)->OwnQtWebEngineWidgetUI_AutofillPopupWidget::keyReleaseEvent(
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QtWebEngineCore::AutofillPopupController *
//      QtWebEngineWidgetUI::AutofillPopupWidget::m_controller
extern "C" Q_DECL_EXPORT
QtWebEngineCore::AutofillPopupController *ritual_get_19QtWebEngineWidgetUI19AutofillPopupWidget12m_controller(
    QtWebEngineWidgetUI::AutofillPopupWidget *self) {
  return self->m_controller;
}

//  writes the data member QtWebEngineCore::AutofillPopupController *
//      QtWebEngineWidgetUI::AutofillPopupWidget::m_controller
extern "C" Q_DECL_EXPORT
void ritual_set_19QtWebEngineWidgetUI19AutofillPopupWidget12m_controller(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QtWebEngineCore::AutofillPopupController *value) {
  self->m_controller = value;
}

//  reads the data member QWebEngineView *
//      QtWebEngineWidgetUI::AutofillPopupWidget::m_webEngineView
extern "C" Q_DECL_EXPORT
QWebEngineView *ritual_get_19QtWebEngineWidgetUI19AutofillPopupWidget15m_webEngineView(
    QtWebEngineWidgetUI::AutofillPopupWidget *self) {
  return self->m_webEngineView;
}

//  writes the data member QWebEngineView *
//      QtWebEngineWidgetUI::AutofillPopupWidget::m_webEngineView
extern "C" Q_DECL_EXPORT
void ritual_set_19QtWebEngineWidgetUI19AutofillPopupWidget15m_webEngineView(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QWebEngineView *value) {
  self->m_webEngineView = value;
}

//  reads the data member QListView *
//      QtWebEngineWidgetUI::AutofillPopupWidget::m_listView
extern "C" Q_DECL_EXPORT
QListView *ritual_get_19QtWebEngineWidgetUI19AutofillPopupWidget10m_listView(
    QtWebEngineWidgetUI::AutofillPopupWidget *self) {
  return self->m_listView;
}

//  writes the data member QListView *
//      QtWebEngineWidgetUI::AutofillPopupWidget::m_listView
extern "C" Q_DECL_EXPORT
void ritual_set_19QtWebEngineWidgetUI19AutofillPopupWidget10m_listView(
    QtWebEngineWidgetUI::AutofillPopupWidget *self,
    QListView *value) {
  self->m_listView = value;
}
