//  Written by hand on 2026-11-25 from
//  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickwindow_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt's library offers nothing of this class by name: only its
//  virtual destructor is called, through the object.
//  Not written: the constructor. The header names types it does not
//  declare, so the public header of the window is included first.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <Qt3DQuickExtras/qt3dquickextras_global.h>
#include <Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/qt3dquickwindow.h>
#include <Qt3DQuickExtras/private/qt3dquickwindow_p.h>

//  Qt3DExtras::Quick::Qt3DQuickWindowPrivate::~Qt3DQuickWindowPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras5Quick22Qt3DQuickWindowPrivateD1Ev(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <QtGui/qpalette.h>
#include <QtCore/qrect.h>
#include <QtCore/qurl.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/Qt3DWindow>
#include <Qt3DQuickExtras/private/qt3dquickwindow_p.h>
#include <Qt3DInput/qinputaspect.h>
#include <Qt3DInput/qinputsettings.h>
#include <Qt3DLogic/qlogicaspect.h>
#include <Qt3DRender/qcamera.h>
#include <Qt3DRender/qrenderaspect.h>
#include <Qt3DRender/qrendersurfaceselector.h>
#include <Qt3DCore/qcoreaspect.h>
#include <QtGui/QGuiApplication>
#include <QtGui/QScreen>
#include <QtGui/qopenglcontext.h>
#include <QtQml/QQmlContext>
#include <QtQml/qqmlincubator.h>
#include <Qt3DQuickExtras/private/qt3dquickwindowlogging_p.h>
#include <Qt3DRender/private/qrendersurfaceselector_p.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dextras/qt3dquickwindow.cpp, line 56, as _ZN10Qt3DExtras5Quick22Qt3DQuickWindowPrivateC1Ev
namespace Qt3DExtras::Quick {
inline Qt3DQuickWindowPrivate::Qt3DQuickWindowPrivate()
    : m_engine(nullptr)
    , m_renderAspect(nullptr)
    , m_inputAspect(nullptr)
    , m_logicAspect(nullptr)
    , m_initialized(false)
    , m_cameraAspectRatioMode(Qt3DQuickWindow::AutomaticAspectRatio)
    , m_incubationController(nullptr)
{
}
}  // namespace Qt3DExtras::Quick

//  -----------------------------------------------------------------------

//  A Qt3DExtras::Quick::Qt3DQuickWindowPrivate that Python can take functions over in. Every Qt3DExtras::Quick::Qt3DQuickWindowPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall0)(const void *, int *);
typedef const QPalette * (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall1)(const void *, int *);
typedef void (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall2)(const void *, bool, int *);
typedef void (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall3)(const void *, int *);
typedef void (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall4)(const void *, int, int, int *);
typedef const QRectF * (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall5)(const void *, const QRectF *, int *);
typedef bool (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall6)(const void *, int *);
typedef bool (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall7)(const void *, int *);
typedef void (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall8)(const void *, QMouseEvent *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall9)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_Quick_Qt3DQuickWindowPrivate : public Qt3DExtras::Quick::Qt3DQuickWindowPrivate {
public:
  using Qt3DExtras::Quick::Qt3DQuickWindowPrivate::Qt3DQuickWindowPrivate;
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
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QWindowPrivate::eventReceiver();
  }

  //  QPalette QWindowPrivate::windowPalette() const
  QPalette windowPalette() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall1>(taken[1]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::windowPalette();
  }

  //  void QWindowPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall2>(taken[2]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWindowPrivate::setVisible(visible);
  }

  //  void QWindowPrivate::clearFocusObject()
  void clearFocusObject() override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall3 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall3>(taken[3]);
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
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall4 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall4>(taken[4]);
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
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall5 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall5>(taken[5]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::closestAcceptableGeometry(rect);
  }

  //  bool QWindowPrivate::participatesInLastWindowClosed() const
  bool participatesInLastWindowClosed() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall6 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::participatesInLastWindowClosed();
  }

  //  bool QWindowPrivate::treatAsVisible() const
  bool treatAsVisible() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall7 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall7>(taken[7]);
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
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall8 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall8>(taken[8]);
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
      CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall9 call = reinterpret_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivateCall9>(taken[9]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::Quick::Qt3DQuickWindowPrivate::Qt3DQuickWindowPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::Quick::Qt3DQuickWindowPrivate *ritual_ZN10Qt3DExtras5Quick22Qt3DQuickWindowPrivateC1Ev() {
  return new CuteQt3DExtras_Quick_Qt3DQuickWindowPrivate();
}

//  Qt3DQuickWindow *Qt3DExtras::Quick::Qt3DQuickWindowPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::Quick::Qt3DQuickWindow *ritual_ZN10Qt3DExtras5Quick22Qt3DQuickWindowPrivate6q_funcEv(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->q_func();
}

//  reads the data member Qt3DCore::Quick::QQmlAspectEngine *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_engine
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QQmlAspectEngine *ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_engine(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_engine;
}

//  writes the data member Qt3DCore::Quick::QQmlAspectEngine *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_engine
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_engine(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    Qt3DCore::Quick::QQmlAspectEngine *value) {
  self->m_engine = value;
}

//  reads the data member Qt3DRender::QRenderAspect *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_renderAspect
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate14m_renderAspect(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_renderAspect;
}

//  writes the data member Qt3DRender::QRenderAspect *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_renderAspect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate14m_renderAspect(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    Qt3DRender::QRenderAspect *value) {
  self->m_renderAspect = value;
}

//  reads the data member Qt3DInput::QInputAspect *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_inputAspect
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputAspect *ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_inputAspect(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_inputAspect;
}

//  writes the data member Qt3DInput::QInputAspect *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_inputAspect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_inputAspect(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    Qt3DInput::QInputAspect *value) {
  self->m_inputAspect = value;
}

//  reads the data member Qt3DLogic::QLogicAspect *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_logicAspect
extern "C" Q_DECL_EXPORT
Qt3DLogic::QLogicAspect *ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_logicAspect(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_logicAspect;
}

//  writes the data member Qt3DLogic::QLogicAspect *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_logicAspect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_logicAspect(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    Qt3DLogic::QLogicAspect *value) {
  self->m_logicAspect = value;
}

//  reads the data member QUrl
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_source(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return &self->m_source;
}

//  writes the data member QUrl
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_source(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member bool
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_initialized(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_initialized;
}

//  writes the data member bool
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_initialized(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    bool value) {
  self->m_initialized = value;
}

//  reads the data member Qt3DQuickWindow::CameraAspectRatioMode
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_cameraAspectRatioMode
extern "C" Q_DECL_EXPORT
Qt3DExtras::Quick::Qt3DQuickWindow::CameraAspectRatioMode ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate23m_cameraAspectRatioMode(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_cameraAspectRatioMode;
}

//  writes the data member Qt3DQuickWindow::CameraAspectRatioMode
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_cameraAspectRatioMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate23m_cameraAspectRatioMode(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    Qt3DExtras::Quick::Qt3DQuickWindow::CameraAspectRatioMode value) {
  self->m_cameraAspectRatioMode = value;
}

//  reads the data member QQmlIncubationController *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_incubationController
extern "C" Q_DECL_EXPORT
QQmlIncubationController *ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate22m_incubationController(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->m_incubationController;
}

//  writes the data member QQmlIncubationController *
//      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_incubationController
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate22m_incubationController(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    QQmlIncubationController *value) {
  self->m_incubationController = value;
}

//  a Python function taken by a CuteQt3DExtras_Quick_Qt3DQuickWindowPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_Quick_Qt3DQuickWindowPrivate(
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_Quick_Qt3DQuickWindowPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  const Qt3DQuickWindow
//      *Qt3DExtras::Quick::Qt3DQuickWindowPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::Quick::Qt3DQuickWindow *ritual_ZNK10Qt3DExtras5Quick22Qt3DQuickWindowPrivate6q_funcEv(
    const Qt3DExtras::Quick::Qt3DQuickWindowPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::Quick::Qt3DQuickWindowPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_Quick_Qt3DQuickWindowPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::Quick::Qt3DQuickWindowPrivate>());
}
