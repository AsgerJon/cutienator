//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qwindow_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qwindow.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qpalette.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <cstring>
#include <QtCore/QSize>

//  A QWindowPrivate that Python can take functions over in. Every QWindowPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQWindowPrivateCall0)(const void *, int *);
typedef const QPalette * (*CuteQWindowPrivateCall1)(const void *, int *);
typedef void (*CuteQWindowPrivateCall2)(const void *, bool, int *);
typedef void (*CuteQWindowPrivateCall3)(const void *, int *);
typedef void (*CuteQWindowPrivateCall4)(const void *, int, int, int *);
typedef const QRectF * (*CuteQWindowPrivateCall5)(const void *, const QRectF *, int *);
typedef bool (*CuteQWindowPrivateCall6)(const void *, int *);
typedef bool (*CuteQWindowPrivateCall7)(const void *, int *);
typedef void (*CuteQWindowPrivateCall8)(const void *, QMouseEvent *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWindowPrivateCall9)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWindowPrivate : public QWindowPrivate {
public:
  using QWindowPrivate::QWindowPrivate;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QWindowPrivate13eventReceiverEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate13windowPaletteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate10setVisibleEb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16clearFocusObjectEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate30participatesInLastWindowClosedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate14treatAsVisibleEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QWindow *QWindowPrivate::eventReceiver()
  QWindow *eventReceiver() override {
    if (taken[0]) {
      int handled = 0;
      CuteQWindowPrivateCall0 call = reinterpret_cast<CuteQWindowPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QWindowPrivate::eventReceiver();
  }

  //  QPalette QWindowPrivate::windowPalette() const
  QPalette windowPalette() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQWindowPrivateCall1 call = reinterpret_cast<CuteQWindowPrivateCall1>(taken[1]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::windowPalette();
  }

  //  void QWindowPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWindowPrivateCall2 call = reinterpret_cast<CuteQWindowPrivateCall2>(taken[2]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWindowPrivate::setVisible(visible);
  }

  //  void QWindowPrivate::clearFocusObject()
  void clearFocusObject() override {
    if (taken[3]) {
      int handled = 0;
      CuteQWindowPrivateCall3 call = reinterpret_cast<CuteQWindowPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QWindowPrivate::clearFocusObject();
  }

  //  void QWindowPrivate::setFocusToTarget(FocusTarget a0, Qt::FocusReason
  //      a1)
  void setFocusToTarget(
      QWindowPrivate::FocusTarget a0,
      Qt::FocusReason a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWindowPrivateCall4 call = reinterpret_cast<CuteQWindowPrivateCall4>(taken[4]);
      call(this, static_cast<int>(a0), static_cast<int>(a1), &handled);
      if (handled) return;
    }
    QWindowPrivate::setFocusToTarget(a0, a1);
  }

  //  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
  //      const
  QRectF closestAcceptableGeometry(const QRectF &rect) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQWindowPrivateCall5 call = reinterpret_cast<CuteQWindowPrivateCall5>(taken[5]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::closestAcceptableGeometry(rect);
  }

  //  bool QWindowPrivate::participatesInLastWindowClosed() const
  bool participatesInLastWindowClosed() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQWindowPrivateCall6 call = reinterpret_cast<CuteQWindowPrivateCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::participatesInLastWindowClosed();
  }

  //  bool QWindowPrivate::treatAsVisible() const
  bool treatAsVisible() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQWindowPrivateCall7 call = reinterpret_cast<CuteQWindowPrivateCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::treatAsVisible();
  }

  //  void QWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
  //      *event)
  void maybeSynthesizeContextMenuEvent(QMouseEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQWindowPrivateCall8 call = reinterpret_cast<CuteQWindowPrivateCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWindowPrivate::maybeSynthesizeContextMenuEvent(event);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQWindowPrivateCall9 call = reinterpret_cast<CuteQWindowPrivateCall9>(taken[9]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWindow *QWindowPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZN14QWindowPrivate6q_funcEv(QWindowPrivate *self) {
  return self->q_func();
}

//  const QWindow *QWindowPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWindow *ritual_ZNK14QWindowPrivate6q_funcEv(
    const QWindowPrivate *self) {
  return self->q_func();
}

//  QWindowPrivate::QWindowPrivate(decltype(QObjectPrivateVersion) version)
extern "C" Q_DECL_EXPORT
QWindowPrivate *ritual_ZN14QWindowPrivateC1E16QtPrivate_6_12_0(
    decltype(QObjectPrivateVersion) version) {
  return new CuteQWindowPrivate(version);
}

//  QWindowPrivate::~QWindowPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivateD1Ev(QWindowPrivate *self) {
  delete self;
}

//  void QWindowPrivate::init(QWindow *parent, QScreen *targetScreen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate4initEP7QWindowP7QScreen(
    QWindowPrivate *self,
    QWindow *parent,
    QScreen *targetScreen) {
  self->init(parent, targetScreen);
}

#if !defined(QT_NO_CURSOR)
//  void QWindowPrivate::setCursor(const QCursor *c)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate9setCursorEPK7QCursor(
    QWindowPrivate *self,
    const QCursor *c) {
  self->setCursor(c);
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  bool QWindowPrivate::applyCursor()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QWindowPrivate11applyCursorEv(QWindowPrivate *self) {
  return self->applyCursor();
}
#endif  // !defined(QT_NO_CURSOR)

//  QPoint QWindowPrivate::globalPosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK14QWindowPrivate14globalPositionEv(
    const QWindowPrivate *self) {
  return new QPoint(self->globalPosition());
}

//  QWindow *QWindowPrivate::topLevelWindow(QWindow::AncestorMode mode) const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK14QWindowPrivate14topLevelWindowEN7QWindow12AncestorModeE(
    const QWindowPrivate *self,
    QWindow::AncestorMode mode) {
  return self->topLevelWindow(mode);
}

//  QWindow *QWindowPrivate::eventReceiver()
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZN14QWindowPrivate13eventReceiverEv(QWindowPrivate *self) {
  return self->eventReceiver();
}

//  QPalette QWindowPrivate::windowPalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZNK14QWindowPrivate13windowPaletteEv(
    const QWindowPrivate *self) {
  return new QPalette(self->windowPalette());
}

//  void QWindowPrivate::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate10setVisibleEb(
    QWindowPrivate *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QWindowPrivate::updateVisibility()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate16updateVisibilityEv(QWindowPrivate *self) {
  self->updateVisibility();
}

//  void QWindowPrivate::_q_clearAlert()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate13_q_clearAlertEv(QWindowPrivate *self) {
  self->_q_clearAlert();
}

//  void QWindowPrivate::updateSiblingPosition(SiblingPosition a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate21updateSiblingPositionENS_15SiblingPositionE(
    QWindowPrivate *self,
    QWindowPrivate::SiblingPosition a0) {
  self->updateSiblingPosition(a0);
}

//  bool QWindowPrivate::windowRecreationRequired(QScreen *newScreen) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QWindowPrivate24windowRecreationRequiredEP7QScreen(
    const QWindowPrivate *self,
    QScreen *newScreen) {
  return self->windowRecreationRequired(newScreen);
}

//  void QWindowPrivate::create(bool recursive)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate6createEb(
    QWindowPrivate *self,
    bool recursive) {
  self->create(recursive);
}

//  void QWindowPrivate::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate7destroyEv(QWindowPrivate *self) {
  self->destroy();
}

//  void QWindowPrivate::setTopLevelScreen(QScreen *newScreen, bool recreate)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate17setTopLevelScreenEP7QScreenb(
    QWindowPrivate *self,
    QScreen *newScreen,
    bool recreate) {
  self->setTopLevelScreen(newScreen, recreate);
}

//  void QWindowPrivate::connectToScreen(QScreen *topLevelScreen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate15connectToScreenEP7QScreen(
    QWindowPrivate *self,
    QScreen *topLevelScreen) {
  self->connectToScreen(topLevelScreen);
}

//  void QWindowPrivate::disconnectFromScreen()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate20disconnectFromScreenEv(
    QWindowPrivate *self) {
  self->disconnectFromScreen();
}

//  void QWindowPrivate::emitScreenChangedRecursion(QScreen *newScreen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate26emitScreenChangedRecursionEP7QScreen(
    QWindowPrivate *self,
    QScreen *newScreen) {
  self->emitScreenChangedRecursion(newScreen);
}

//  QScreen *QWindowPrivate::screenForGeometry(const QRect &rect) const
extern "C" Q_DECL_EXPORT
QScreen *ritual_ZNK14QWindowPrivate17screenForGeometryERK5QRect(
    const QWindowPrivate *self,
    const QRect *rect) {
  return self->screenForGeometry(*rect);
}

//  void QWindowPrivate::setTransientParent(QWindow *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate18setTransientParentEP7QWindow(
    QWindowPrivate *self,
    QWindow *parent) {
  self->setTransientParent(parent);
}

//  void QWindowPrivate::clearFocusObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate16clearFocusObjectEv(QWindowPrivate *self) {
  self->clearFocusObject();
}

//  void QWindowPrivate::setFocusToTarget(FocusTarget a0, Qt::FocusReason a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE(
    QWindowPrivate *self,
    QWindowPrivate::FocusTarget a0,
    Qt::FocusReason a1) {
  self->setFocusToTarget(a0, a1);
}

//  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF(
    const QWindowPrivate *self,
    const QRectF *rect) {
  return new QRectF(self->closestAcceptableGeometry(*rect));
}

//  void QWindowPrivate::setMinOrMaxSize(QSize *oldSizeMember, const QSize
//      &size, qxp::function_ref<void ()> funcWidthChanged,
//      qxp::function_ref<void ()> funcHeightChanged)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate15setMinOrMaxSizeEP5QSizeRKS0_N3qxp12function_refIJFvvEEEES7_(
    QWindowPrivate *self,
    QSize *oldSizeMember,
    const QSize *size,
    const qxp::function_ref<void ()> *funcWidthChanged,
    const qxp::function_ref<void ()> *funcHeightChanged) {
  self->setMinOrMaxSize(
      oldSizeMember,
      *size,
      *funcWidthChanged,
      *funcHeightChanged);
}

//  bool QWindowPrivate::participatesInLastWindowClosed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QWindowPrivate30participatesInLastWindowClosedEv(
    const QWindowPrivate *self) {
  return self->participatesInLastWindowClosed();
}

//  bool QWindowPrivate::treatAsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QWindowPrivate14treatAsVisibleEv(
    const QWindowPrivate *self) {
  return self->treatAsVisible();
}

//  void QWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent(
    QWindowPrivate *self,
    QMouseEvent *event) {
  self->maybeSynthesizeContextMenuEvent(event);
}

//  const QWindow *QWindowPrivate::forwardToPopup(QEvent *event, const
//      QWindow *activePopupOnPress)
extern "C" Q_DECL_EXPORT
const QWindow *ritual_ZN14QWindowPrivate14forwardToPopupEP6QEventPK7QWindow(
    QWindowPrivate *self,
    QEvent *event,
    const QWindow *activePopupOnPress) {
  return self->forwardToPopup(event, activePopupOnPress);
}

//  bool QWindowPrivate::isPopup() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QWindowPrivate7isPopupEv(const QWindowPrivate *self) {
  return self->isPopup();
}

//  void QWindowPrivate::setAutomaticPositionAndResizeEnabled(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowPrivate36setAutomaticPositionAndResizeEnabledEb(
    QWindowPrivate *self,
    bool a) {
  self->setAutomaticPositionAndResizeEnabled(a);
}

//  bool QWindowPrivate::updateDevicePixelRatio()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QWindowPrivate22updateDevicePixelRatioEv(
    QWindowPrivate *self) {
  return self->updateDevicePixelRatio();
}

//  QWindowPrivate *QWindowPrivate::get(QWindow *window)
extern "C" Q_DECL_EXPORT
QWindowPrivate *ritual_ZN14QWindowPrivate3getEP7QWindow(QWindow *window) {
  return QWindowPrivate::get(window);
}

//  Qt::WindowState QWindowPrivate::effectiveState(Qt::WindowStates a0)
extern "C" Q_DECL_EXPORT
Qt::WindowState ritual_ZN14QWindowPrivate14effectiveStateE6QFlagsIN2Qt11WindowStateEE(
    int a0) {
  return QWindowPrivate::effectiveState(
      QFlags<Qt::WindowState>::fromInt(a0));
}

//  a Python function taken by a CuteQWindowPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowPrivate(
    QWindowPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowPrivate *>(self)->take(key, call);
}

//  QWindow *QWindowPrivate::eventReceiver()
extern "C" Q_DECL_EXPORT
QWindow *ritual_own_ZN14QWindowPrivate13eventReceiverEv(
    QWindowPrivate *self) {
  return self->QWindowPrivate::eventReceiver();
}

//  QPalette QWindowPrivate::windowPalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_own_ZNK14QWindowPrivate13windowPaletteEv(
    const QWindowPrivate *self) {
  return new QPalette(self->QWindowPrivate::windowPalette());
}

//  void QWindowPrivate::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QWindowPrivate10setVisibleEb(
    QWindowPrivate *self,
    bool visible) {
  self->QWindowPrivate::setVisible(visible);
}

//  void QWindowPrivate::clearFocusObject()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QWindowPrivate16clearFocusObjectEv(
    QWindowPrivate *self) {
  self->QWindowPrivate::clearFocusObject();
}

//  void QWindowPrivate::setFocusToTarget(FocusTarget a0, Qt::FocusReason a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE(
    QWindowPrivate *self,
    QWindowPrivate::FocusTarget a0,
    Qt::FocusReason a1) {
  self->QWindowPrivate::setFocusToTarget(a0, a1);
}

//  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF(
    const QWindowPrivate *self,
    const QRectF *rect) {
  return new QRectF(self->QWindowPrivate::closestAcceptableGeometry(*rect));
}

//  bool QWindowPrivate::participatesInLastWindowClosed() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QWindowPrivate30participatesInLastWindowClosedEv(
    const QWindowPrivate *self) {
  return self->QWindowPrivate::participatesInLastWindowClosed();
}

//  bool QWindowPrivate::treatAsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QWindowPrivate14treatAsVisibleEv(
    const QWindowPrivate *self) {
  return self->QWindowPrivate::treatAsVisible();
}

//  void QWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent(
    QWindowPrivate *self,
    QMouseEvent *event) {
  self->QWindowPrivate::maybeSynthesizeContextMenuEvent(event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qsurfaceformat.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qregion.h>
#include <QtGui/qcursor.h>
#include <QtCore/qelapsedtimer.h>

//  reads the data member Qt::WindowFlags QWindowPrivate::windowFlags
extern "C" Q_DECL_EXPORT
int ritual_get_14QWindowPrivate11windowFlags(QWindowPrivate *self) {
  return static_cast<int>(self->windowFlags.toInt());
}

//  writes the data member Qt::WindowFlags QWindowPrivate::windowFlags
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate11windowFlags(
    QWindowPrivate *self,
    int value) {
  self->windowFlags = QFlags<Qt::WindowType>::fromInt(value);
}

//  reads the data member QWindow * QWindowPrivate::parentWindow
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_14QWindowPrivate12parentWindow(QWindowPrivate *self) {
  return self->parentWindow;
}

//  writes the data member QWindow * QWindowPrivate::parentWindow
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate12parentWindow(
    QWindowPrivate *self,
    QWindow *value) {
  self->parentWindow = value;
}

//  reads the data member QPlatformWindow * QWindowPrivate::platformWindow
extern "C" Q_DECL_EXPORT
QPlatformWindow *ritual_get_14QWindowPrivate14platformWindow(
    QWindowPrivate *self) {
  return self->platformWindow;
}

//  writes the data member QPlatformWindow * QWindowPrivate::platformWindow
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate14platformWindow(
    QWindowPrivate *self,
    QPlatformWindow *value) {
  self->platformWindow = value;
}

//  reads the data member bool QWindowPrivate::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate7visible(QWindowPrivate *self) {
  return self->visible;
}

//  writes the data member bool QWindowPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate7visible(QWindowPrivate *self, bool value) {
  self->visible = value;
}

//  reads the data member bool QWindowPrivate::visibilityOnDestroy
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate19visibilityOnDestroy(QWindowPrivate *self) {
  return self->visibilityOnDestroy;
}

//  writes the data member bool QWindowPrivate::visibilityOnDestroy
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate19visibilityOnDestroy(
    QWindowPrivate *self,
    bool value) {
  self->visibilityOnDestroy = value;
}

//  reads the data member bool QWindowPrivate::exposed
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate7exposed(QWindowPrivate *self) {
  return self->exposed;
}

//  writes the data member bool QWindowPrivate::exposed
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate7exposed(QWindowPrivate *self, bool value) {
  self->exposed = value;
}

//  reads the data member bool QWindowPrivate::inClose
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate7inClose(QWindowPrivate *self) {
  return self->inClose;
}

//  writes the data member bool QWindowPrivate::inClose
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate7inClose(QWindowPrivate *self, bool value) {
  self->inClose = value;
}

//  reads the data member QSurfaceFormat QWindowPrivate::requestedFormat
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_14QWindowPrivate15requestedFormat(
    QWindowPrivate *self) {
  return &self->requestedFormat;
}

//  writes the data member QSurfaceFormat QWindowPrivate::requestedFormat
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate15requestedFormat(
    QWindowPrivate *self,
    const QSurfaceFormat *value) {
  self->requestedFormat = *value;
}

//  reads the data member QString QWindowPrivate::windowTitle
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QWindowPrivate11windowTitle(QWindowPrivate *self) {
  return new QString(self->windowTitle);
}

//  writes the data member QString QWindowPrivate::windowTitle
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate11windowTitle(
    QWindowPrivate *self,
    const QString *value) {
  self->windowTitle = *value;
}

//  reads the data member QString QWindowPrivate::windowFilePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QWindowPrivate14windowFilePath(QWindowPrivate *self) {
  return new QString(self->windowFilePath);
}

//  writes the data member QString QWindowPrivate::windowFilePath
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate14windowFilePath(
    QWindowPrivate *self,
    const QString *value) {
  self->windowFilePath = *value;
}

//  reads the data member QIcon QWindowPrivate::windowIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_14QWindowPrivate10windowIcon(QWindowPrivate *self) {
  return &self->windowIcon;
}

//  writes the data member QIcon QWindowPrivate::windowIcon
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate10windowIcon(
    QWindowPrivate *self,
    const QIcon *value) {
  self->windowIcon = *value;
}

//  reads the data member QRect QWindowPrivate::geometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QWindowPrivate8geometry(QWindowPrivate *self) {
  return &self->geometry;
}

//  writes the data member QRect QWindowPrivate::geometry
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate8geometry(
    QWindowPrivate *self,
    const QRect *value) {
  self->geometry = *value;
}

//  reads the data member qreal QWindowPrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QWindowPrivate16devicePixelRatio(QWindowPrivate *self) {
  return self->devicePixelRatio;
}

//  writes the data member qreal QWindowPrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate16devicePixelRatio(
    QWindowPrivate *self,
    qreal value) {
  self->devicePixelRatio = value;
}

//  reads the data member Qt::WindowStates QWindowPrivate::windowState
extern "C" Q_DECL_EXPORT
int ritual_get_14QWindowPrivate11windowState(QWindowPrivate *self) {
  return static_cast<int>(self->windowState.toInt());
}

//  writes the data member Qt::WindowStates QWindowPrivate::windowState
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate11windowState(
    QWindowPrivate *self,
    int value) {
  self->windowState = QFlags<Qt::WindowState>::fromInt(value);
}

//  reads the data member QWindow::Visibility QWindowPrivate::visibility
extern "C" Q_DECL_EXPORT
QWindow::Visibility ritual_get_14QWindowPrivate10visibility(
    QWindowPrivate *self) {
  return self->visibility;
}

//  writes the data member QWindow::Visibility QWindowPrivate::visibility
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate10visibility(
    QWindowPrivate *self,
    QWindow::Visibility value) {
  self->visibility = value;
}

//  reads the data member bool QWindowPrivate::resizeEventPending
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate18resizeEventPending(QWindowPrivate *self) {
  return self->resizeEventPending;
}

//  writes the data member bool QWindowPrivate::resizeEventPending
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate18resizeEventPending(
    QWindowPrivate *self,
    bool value) {
  self->resizeEventPending = value;
}

//  reads the data member bool QWindowPrivate::receivedExpose
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate14receivedExpose(QWindowPrivate *self) {
  return self->receivedExpose;
}

//  writes the data member bool QWindowPrivate::receivedExpose
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate14receivedExpose(
    QWindowPrivate *self,
    bool value) {
  self->receivedExpose = value;
}

//  reads the data member PositionPolicy QWindowPrivate::positionPolicy
extern "C" Q_DECL_EXPORT
QWindowPrivate::PositionPolicy ritual_get_14QWindowPrivate14positionPolicy(
    QWindowPrivate *self) {
  return self->positionPolicy;
}

//  writes the data member PositionPolicy QWindowPrivate::positionPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate14positionPolicy(
    QWindowPrivate *self,
    QWindowPrivate::PositionPolicy value) {
  self->positionPolicy = value;
}

//  reads the data member bool QWindowPrivate::positionAutomatic
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate17positionAutomatic(QWindowPrivate *self) {
  return self->positionAutomatic;
}

//  writes the data member bool QWindowPrivate::positionAutomatic
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate17positionAutomatic(
    QWindowPrivate *self,
    bool value) {
  self->positionAutomatic = value;
}

//  reads the data member bool QWindowPrivate::resizeAutomatic
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate15resizeAutomatic(QWindowPrivate *self) {
  return self->resizeAutomatic;
}

//  writes the data member bool QWindowPrivate::resizeAutomatic
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate15resizeAutomatic(
    QWindowPrivate *self,
    bool value) {
  self->resizeAutomatic = value;
}

//  reads the data member Qt::ScreenOrientation
//      QWindowPrivate::contentOrientation
extern "C" Q_DECL_EXPORT
Qt::ScreenOrientation ritual_get_14QWindowPrivate18contentOrientation(
    QWindowPrivate *self) {
  return self->contentOrientation;
}

//  writes the data member Qt::ScreenOrientation
//      QWindowPrivate::contentOrientation
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate18contentOrientation(
    QWindowPrivate *self,
    Qt::ScreenOrientation value) {
  self->contentOrientation = value;
}

//  reads the data member qreal QWindowPrivate::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QWindowPrivate7opacity(QWindowPrivate *self) {
  return self->opacity;
}

//  writes the data member qreal QWindowPrivate::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate7opacity(QWindowPrivate *self, qreal value) {
  self->opacity = value;
}

//  reads the data member QRegion QWindowPrivate::mask
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_14QWindowPrivate4mask(QWindowPrivate *self) {
  return &self->mask;
}

//  writes the data member QRegion QWindowPrivate::mask
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate4mask(
    QWindowPrivate *self,
    const QRegion *value) {
  self->mask = *value;
}

//  reads the data member QSize QWindowPrivate::minimumSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QWindowPrivate11minimumSize(QWindowPrivate *self) {
  return &self->minimumSize;
}

//  writes the data member QSize QWindowPrivate::minimumSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate11minimumSize(
    QWindowPrivate *self,
    const QSize *value) {
  self->minimumSize = *value;
}

//  reads the data member QSize QWindowPrivate::maximumSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QWindowPrivate11maximumSize(QWindowPrivate *self) {
  return &self->maximumSize;
}

//  writes the data member QSize QWindowPrivate::maximumSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate11maximumSize(
    QWindowPrivate *self,
    const QSize *value) {
  self->maximumSize = *value;
}

//  reads the data member QSize QWindowPrivate::baseSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QWindowPrivate8baseSize(QWindowPrivate *self) {
  return &self->baseSize;
}

//  writes the data member QSize QWindowPrivate::baseSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate8baseSize(
    QWindowPrivate *self,
    const QSize *value) {
  self->baseSize = *value;
}

//  reads the data member QSize QWindowPrivate::sizeIncrement
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QWindowPrivate13sizeIncrement(QWindowPrivate *self) {
  return &self->sizeIncrement;
}

//  writes the data member QSize QWindowPrivate::sizeIncrement
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate13sizeIncrement(
    QWindowPrivate *self,
    const QSize *value) {
  self->sizeIncrement = *value;
}

//  reads the data member Qt::WindowModality QWindowPrivate::modality
extern "C" Q_DECL_EXPORT
Qt::WindowModality ritual_get_14QWindowPrivate8modality(
    QWindowPrivate *self) {
  return self->modality;
}

//  writes the data member Qt::WindowModality QWindowPrivate::modality
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate8modality(
    QWindowPrivate *self,
    Qt::WindowModality value) {
  self->modality = value;
}

//  reads the data member bool QWindowPrivate::blockedByModalWindow
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate20blockedByModalWindow(
    QWindowPrivate *self) {
  return self->blockedByModalWindow;
}

//  writes the data member bool QWindowPrivate::blockedByModalWindow
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate20blockedByModalWindow(
    QWindowPrivate *self,
    bool value) {
  self->blockedByModalWindow = value;
}

//  reads the data member bool QWindowPrivate::updateRequestPending
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate20updateRequestPending(
    QWindowPrivate *self) {
  return self->updateRequestPending;
}

//  writes the data member bool QWindowPrivate::updateRequestPending
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate20updateRequestPending(
    QWindowPrivate *self,
    bool value) {
  self->updateRequestPending = value;
}

//  reads the data member bool QWindowPrivate::transientParentPropertySet
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate26transientParentPropertySet(
    QWindowPrivate *self) {
  return self->transientParentPropertySet;
}

//  writes the data member bool QWindowPrivate::transientParentPropertySet
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate26transientParentPropertySet(
    QWindowPrivate *self,
    bool value) {
  self->transientParentPropertySet = value;
}

#if !defined(QT_NO_CURSOR)
//  reads the data member QCursor QWindowPrivate::cursor
extern "C" Q_DECL_EXPORT
QCursor *ritual_get_14QWindowPrivate6cursor(QWindowPrivate *self) {
  return &self->cursor;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  writes the data member QCursor QWindowPrivate::cursor
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate6cursor(
    QWindowPrivate *self,
    const QCursor *value) {
  self->cursor = *value;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  reads the data member bool QWindowPrivate::hasCursor
extern "C" Q_DECL_EXPORT
bool ritual_get_14QWindowPrivate9hasCursor(QWindowPrivate *self) {
  return self->hasCursor;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  writes the data member bool QWindowPrivate::hasCursor
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate9hasCursor(
    QWindowPrivate *self,
    bool value) {
  self->hasCursor = value;
}
#endif  // !defined(QT_NO_CURSOR)

//  reads the data member QElapsedTimer QWindowPrivate::lastComposeTime
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_14QWindowPrivate15lastComposeTime(
    QWindowPrivate *self) {
  return &self->lastComposeTime;
}

//  writes the data member QElapsedTimer QWindowPrivate::lastComposeTime
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate15lastComposeTime(
    QWindowPrivate *self,
    const QElapsedTimer *value) {
  self->lastComposeTime = *value;
}

#if QT_CONFIG(vulkan)
//  reads the data member QVulkanInstance * QWindowPrivate::vulkanInstance
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_get_14QWindowPrivate14vulkanInstance(
    QWindowPrivate *self) {
  return self->vulkanInstance;
}
#endif  // QT_CONFIG(vulkan)

#if QT_CONFIG(vulkan)
//  writes the data member QVulkanInstance * QWindowPrivate::vulkanInstance
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate14vulkanInstance(
    QWindowPrivate *self,
    QVulkanInstance *value) {
  self->vulkanInstance = value;
}
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QWindow::SurfaceType QWindowPrivate::surfaceType
extern "C" Q_DECL_EXPORT
QWindow::SurfaceType ritual_get_14QWindowPrivate11surfaceType(
    QWindowPrivate *self) {
  return self->surfaceType;
}

//  writes the data member QWindow::SurfaceType QWindowPrivate::surfaceType
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate11surfaceType(
    QWindowPrivate *self,
    QWindow::SurfaceType value) {
  self->surfaceType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qscreen.h>

//  reads the data member QPointer<QWindow> QWindowPrivate::transientParent
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_14QWindowPrivate15transientParent(QWindowPrivate *self) {
  return (self->transientParent).data();
}

//  writes the data member QPointer<QWindow> QWindowPrivate::transientParent
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate15transientParent(
    QWindowPrivate *self,
    QWindow *value) {
  self->transientParent = QPointer<QWindow>(value);
}

//  reads the data member QPointer<QScreen> QWindowPrivate::topLevelScreen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_14QWindowPrivate14topLevelScreen(QWindowPrivate *self) {
  return (self->topLevelScreen).data();
}

//  writes the data member QPointer<QScreen> QWindowPrivate::topLevelScreen
extern "C" Q_DECL_EXPORT
void ritual_set_14QWindowPrivate14topLevelScreen(
    QWindowPrivate *self,
    QScreen *value) {
  self->topLevelScreen = QPointer<QScreen>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowPrivate() {
  return new QMetaType(QMetaType::fromType<QWindowPrivate>());
}

//  the meta-object moc wrote for QWindowPrivate, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWindowPrivate() {
  return &QWindowPrivate::staticMetaObject;
}
