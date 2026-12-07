//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineWid
//  gets/6.12.0/QtWebEngineWidgets/private/touchselectionmenuwidget_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtWebEngineWidgets/QtWebEngineWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/private/touchselectionmenuwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/private/touchselectionmenuwidget_p.h>
#include <QtWebEngineWidgets/qwebengineview.h>
#include <QtWidgets/QBoxLayout>
#include <QtCore/QEvent>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebengine/src/webenginewidgets/ui/touchselectionmenuwidget.cpp, line 110, as _ZN19QtWebEngineWidgetUI24TouchSelectionMenuWidget11eventFilterEP7QObjectP6QEvent
namespace QtWebEngineWidgetUI {
inline bool TouchSelectionMenuWidget::eventFilter(QObject *obj, QEvent *ev)
{
    // Close the menu if the window is moved
    if (ev->type() == QEvent::Move)
        close();

    return QWidget::eventFilter(obj, ev);
}
}  // namespace QtWebEngineWidgetUI

//  from ../qtwebengine/src/webenginewidgets/ui/touchselectionmenuwidget.cpp, line 106, as _ZN19QtWebEngineWidgetUI24TouchSelectionMenuWidgetD1Ev
namespace QtWebEngineWidgetUI {
inline TouchSelectionMenuWidget::~TouchSelectionMenuWidget()
{
}
}  // namespace QtWebEngineWidgetUI
//  -----------------------------------------------------------------------

//  Only a class built on QtWebEngineWidgetUI::TouchSelectionMenuWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtWebEngineWidgetUI_TouchSelectionMenuWidget : QtWebEngineWidgetUI::TouchSelectionMenuWidget {
  using QtWebEngineWidgetUI::TouchSelectionMenuWidget::eventFilter;
};

//  A QtWebEngineWidgetUI::TouchSelectionMenuWidget that Python can take functions over in. Every QtWebEngineWidgetUI::TouchSelectionMenuWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall1)(const void *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall2)(const void *, bool, int *);
typedef const QSize * (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall3)(const void *, int *);
typedef const QSize * (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall4)(const void *, int *);
typedef int (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall5)(const void *, int, int *);
typedef bool (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall6)(const void *, int *);
typedef void * (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall9)(const void *, QMouseEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall10)(const void *, QMouseEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall11)(const void *, QMouseEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall12)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall13)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall14)(const void *, QKeyEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall15)(const void *, QKeyEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall16)(const void *, QFocusEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall18)(const void *, QEnterEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall19)(const void *, QEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall20)(const void *, QPaintEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall21)(const void *, QMoveEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall22)(const void *, QResizeEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall23)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall24)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall25)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall26)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall27)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall28)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall29)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall30)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall31)(const void *, QShowEvent *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall32)(const void *, QHideEvent *, int *);
typedef bool (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall33)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall34)(const void *, QEvent *, int *);
typedef int (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall35)(const void *, int, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall36)(const void *, QPainter *, int *);
typedef void * (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall37)(const void *, QPoint *, int *);
typedef void * (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall38)(const void *, int *);
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall39)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall40)(const void *, int, int *);
typedef bool (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall41)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall42)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtWebEngineWidgetUI_TouchSelectionMenuWidget : public QtWebEngineWidgetUI::TouchSelectionMenuWidget {
public:
  using QtWebEngineWidgetUI::TouchSelectionMenuWidget::TouchSelectionMenuWidget;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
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
  //  bool
  //      QtWebEngineWidgetUI::TouchSelectionMenuWidget::eventFilter(QObjec
  //      t *obj, QEvent *ev)
  bool eventFilter(QObject *obj, QEvent *ev) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall0 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, obj, ev, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QtWebEngineWidgetUI::TouchSelectionMenuWidget::eventFilter(obj, ev);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall1 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall2 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall2>(taken[2]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall3 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall4 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall4>(taken[4]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall5 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall5>(taken[5]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall6 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall7 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall8 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall9 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall10 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall11 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall12 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall13 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall14 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall15 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall16 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall17 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall18 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall19 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall20 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall21 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall22 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall23 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall23>(taken[23]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall24 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall24>(taken[24]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall25 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall25>(taken[25]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall26 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall26>(taken[26]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall27 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall27>(taken[27]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall28 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall28>(taken[28]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall29 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall29>(taken[29]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall30 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall30>(taken[30]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall31 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall32 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall32>(taken[32]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall33 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall33>(taken[33]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall34 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall34>(taken[34]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall35 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall35>(taken[35]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall36 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall36>(taken[36]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall37 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall38 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall39 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall40 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall40>(taken[40]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall41 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall42 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall43 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall43>(taken[43]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall44 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall44>(taken[44]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall45 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall45>(taken[45]);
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
      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall46 cuteCall = reinterpret_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidgetCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : QtWebEngineWidgetUI::TouchSelectionMenuWidget::metaObject();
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
    return QtWebEngineWidgetUI::TouchSelectionMenuWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QtWebEngineWidgetUI::TouchSelectionMenuWidget::~TouchSelectionMenuWidget(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtWebEngineWidgetUI24TouchSelectionMenuWidgetD1Ev(
    QtWebEngineWidgetUI::TouchSelectionMenuWidget *self) {
  delete self;
}

//  bool QtWebEngineWidgetUI::TouchSelectionMenuWidget::eventFilter(QObject
//      *obj, QEvent *ev)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtWebEngineWidgetUI24TouchSelectionMenuWidget11eventFilterEP7QObjectP6QEvent(
    QtWebEngineWidgetUI::TouchSelectionMenuWidget *self,
    QObject *obj,
    QEvent *ev) {
  return self->eventFilter(obj, ev);
}

//  a Python function taken by a
//      CuteQtWebEngineWidgetUI_TouchSelectionMenuWidget, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtWebEngineWidgetUI_TouchSelectionMenuWidget(
    QtWebEngineWidgetUI::TouchSelectionMenuWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtWebEngineWidgetUI_TouchSelectionMenuWidget *>(self)->take(key, call);
}

//  the method list moc wrote for
//      QtWebEngineWidgetUI::TouchSelectionMenuWidget, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtWebEngineWidgetUI_TouchSelectionMenuWidget() {
  return &QtWebEngineWidgetUI::TouchSelectionMenuWidget::staticMetaObject;
}

//  bool QtWebEngineWidgetUI::TouchSelectionMenuWidget::eventFilter(QObject
//      *obj, QEvent *ev)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QtWebEngineWidgetUI24TouchSelectionMenuWidget11eventFilterEP7QObjectP6QEvent(
    QtWebEngineWidgetUI::TouchSelectionMenuWidget *self,
    QObject *obj,
    QEvent *ev) {
  return static_cast<OwnQtWebEngineWidgetUI_TouchSelectionMenuWidget *>(self)->OwnQtWebEngineWidgetUI_TouchSelectionMenuWidget::eventFilter(
      obj,
      ev);
}
