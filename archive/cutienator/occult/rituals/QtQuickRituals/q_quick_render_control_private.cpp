//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickrendercontrol_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickrendercontrol.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrendercontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qquickgraphicsconfiguration.h>
#include <QtGui/qimage.h>
#include <cstring>

//  A QQuickRenderControlPrivate that Python can take functions over in. Every QQuickRenderControlPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQQuickRenderControlPrivateCall0)(const void *, const QWindow *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickRenderControlPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickRenderControlPrivate : public QQuickRenderControlPrivate {
public:
  using QQuickRenderControlPrivate::QQuickRenderControlPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QQuickRenderControlPrivate14isRenderWindowEPK7QWindow")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  bool QQuickRenderControlPrivate::isRenderWindow(const QWindow *w)
  bool isRenderWindow(const QWindow *w) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickRenderControlPrivateCall0 call = reinterpret_cast<CuteQQuickRenderControlPrivateCall0>(taken[0]);
      bool given = call(this, w, &handled);
      if (handled) return given;
    }
    return QQuickRenderControlPrivate::isRenderWindow(w);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickRenderControlPrivateCall1 call = reinterpret_cast<CuteQQuickRenderControlPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickRenderControl *QQuickRenderControlPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickRenderControl *ritual_ZN26QQuickRenderControlPrivate6q_funcEv(
    QQuickRenderControlPrivate *self) {
  return self->q_func();
}

//  const QQuickRenderControl *QQuickRenderControlPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickRenderControl *ritual_ZNK26QQuickRenderControlPrivate6q_funcEv(
    const QQuickRenderControlPrivate *self) {
  return self->q_func();
}

//  QQuickRenderControlPrivate::QQuickRenderControlPrivate(QQuickRenderContro
//      l *renderControl)
extern "C" Q_DECL_EXPORT
QQuickRenderControlPrivate *ritual_ZN26QQuickRenderControlPrivateC1EP19QQuickRenderControl(
    QQuickRenderControl *renderControl) {
  return new CuteQQuickRenderControlPrivate(renderControl);
}

//  QQuickRenderControlPrivate
//      *QQuickRenderControlPrivate::get(QQuickRenderControl *renderControl)
extern "C" Q_DECL_EXPORT
QQuickRenderControlPrivate *ritual_ZN26QQuickRenderControlPrivate3getEP19QQuickRenderControl(
    QQuickRenderControl *renderControl) {
  return QQuickRenderControlPrivate::get(renderControl);
}

//  bool QQuickRenderControlPrivate::isRenderWindowFor(QQuickWindow
//      *quickWin, const QWindow *renderWin)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QQuickRenderControlPrivate17isRenderWindowForEP12QQuickWindowPK7QWindow(
    QQuickWindow *quickWin,
    const QWindow *renderWin) {
  return QQuickRenderControlPrivate::isRenderWindowFor(quickWin, renderWin);
}

//  bool QQuickRenderControlPrivate::isFocusWindowFor(QQuickWindow
//      *quickWindow, const QWindow *focusWindow)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QQuickRenderControlPrivate16isFocusWindowForEP12QQuickWindowPK7QWindow(
    QQuickWindow *quickWindow,
    const QWindow *focusWindow) {
  return QQuickRenderControlPrivate::isFocusWindowFor(
      quickWindow,
      focusWindow);
}

//  bool QQuickRenderControlPrivate::isRenderWindow(const QWindow *w)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QQuickRenderControlPrivate14isRenderWindowEPK7QWindow(
    QQuickRenderControlPrivate *self,
    const QWindow *w) {
  return self->isRenderWindow(w);
}

//  void QQuickRenderControlPrivate::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickRenderControlPrivate7cleanupEv() {
  QQuickRenderControlPrivate::cleanup();
}

//  void QQuickRenderControlPrivate::windowDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickRenderControlPrivate15windowDestroyedEv(
    QQuickRenderControlPrivate *self) {
  self->windowDestroyed();
}

//  void QQuickRenderControlPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickRenderControlPrivate6updateEv(
    QQuickRenderControlPrivate *self) {
  self->update();
}

//  void QQuickRenderControlPrivate::maybeUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickRenderControlPrivate11maybeUpdateEv(
    QQuickRenderControlPrivate *self) {
  self->maybeUpdate();
}

//  bool QQuickRenderControlPrivate::initRhi()
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QQuickRenderControlPrivate7initRhiEv(
    QQuickRenderControlPrivate *self) {
  return self->initRhi();
}

//  void QQuickRenderControlPrivate::resetRhi(const
//      QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickRenderControlPrivate8resetRhiERK27QQuickGraphicsConfiguration(
    QQuickRenderControlPrivate *self,
    const QQuickGraphicsConfiguration *config) {
  self->resetRhi(*config);
}

//  QImage QQuickRenderControlPrivate::grab()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN26QQuickRenderControlPrivate4grabEv(
    QQuickRenderControlPrivate *self) {
  return new QImage(self->grab());
}

//  a Python function taken by a CuteQQuickRenderControlPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickRenderControlPrivate(
    QQuickRenderControlPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickRenderControlPrivate *>(self)->take(key, call);
}

//  bool QQuickRenderControlPrivate::isRenderWindow(const QWindow *w)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN26QQuickRenderControlPrivate14isRenderWindowEPK7QWindow(
    QQuickRenderControlPrivate *self,
    const QWindow *w) {
  return self->QQuickRenderControlPrivate::isRenderWindow(w);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickRenderControl * QQuickRenderControlPrivate::q
extern "C" Q_DECL_EXPORT
QQuickRenderControl *ritual_get_26QQuickRenderControlPrivate1q(
    QQuickRenderControlPrivate *self) {
  return self->q;
}

//  writes the data member QQuickRenderControl *
//      QQuickRenderControlPrivate::q
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate1q(
    QQuickRenderControlPrivate *self,
    QQuickRenderControl *value) {
  self->q = value;
}

//  reads the data member bool QQuickRenderControlPrivate::initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickRenderControlPrivate11initialized(
    QQuickRenderControlPrivate *self) {
  return self->initialized;
}

//  writes the data member bool QQuickRenderControlPrivate::initialized
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate11initialized(
    QQuickRenderControlPrivate *self,
    bool value) {
  self->initialized = value;
}

//  reads the data member QQuickWindow * QQuickRenderControlPrivate::window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_26QQuickRenderControlPrivate6window(
    QQuickRenderControlPrivate *self) {
  return self->window;
}

//  writes the data member QQuickWindow * QQuickRenderControlPrivate::window
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate6window(
    QQuickRenderControlPrivate *self,
    QQuickWindow *value) {
  self->window = value;
}

//  reads the data member QSGRenderContext * QQuickRenderControlPrivate::rc
extern "C" Q_DECL_EXPORT
QSGRenderContext *ritual_get_26QQuickRenderControlPrivate2rc(
    QQuickRenderControlPrivate *self) {
  return self->rc;
}

//  writes the data member QSGRenderContext * QQuickRenderControlPrivate::rc
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate2rc(
    QQuickRenderControlPrivate *self,
    QSGRenderContext *value) {
  self->rc = value;
}

//  reads the data member QRhi * QQuickRenderControlPrivate::rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_26QQuickRenderControlPrivate3rhi(
    QQuickRenderControlPrivate *self) {
  return self->rhi;
}

//  writes the data member QRhi * QQuickRenderControlPrivate::rhi
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate3rhi(
    QQuickRenderControlPrivate *self,
    QRhi *value) {
  self->rhi = value;
}

//  reads the data member bool QQuickRenderControlPrivate::ownRhi
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickRenderControlPrivate6ownRhi(
    QQuickRenderControlPrivate *self) {
  return self->ownRhi;
}

//  writes the data member bool QQuickRenderControlPrivate::ownRhi
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate6ownRhi(
    QQuickRenderControlPrivate *self,
    bool value) {
  self->ownRhi = value;
}

//  reads the data member QRhiCommandBuffer * QQuickRenderControlPrivate::cb
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_get_26QQuickRenderControlPrivate2cb(
    QQuickRenderControlPrivate *self) {
  return self->cb;
}

//  writes the data member QRhiCommandBuffer * QQuickRenderControlPrivate::cb
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate2cb(
    QQuickRenderControlPrivate *self,
    QRhiCommandBuffer *value) {
  self->cb = value;
}

//  reads the data member QOffscreenSurface *
//      QQuickRenderControlPrivate::offscreenSurface
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_get_26QQuickRenderControlPrivate16offscreenSurface(
    QQuickRenderControlPrivate *self) {
  return self->offscreenSurface;
}

//  writes the data member QOffscreenSurface *
//      QQuickRenderControlPrivate::offscreenSurface
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate16offscreenSurface(
    QQuickRenderControlPrivate *self,
    QOffscreenSurface *value) {
  self->offscreenSurface = value;
}

//  reads the data member int QQuickRenderControlPrivate::sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickRenderControlPrivate11sampleCount(
    QQuickRenderControlPrivate *self) {
  return self->sampleCount;
}

//  writes the data member int QQuickRenderControlPrivate::sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate11sampleCount(
    QQuickRenderControlPrivate *self,
    int value) {
  self->sampleCount = value;
}

//  reads the data member FrameStatus QQuickRenderControlPrivate::frameStatus
extern "C" Q_DECL_EXPORT
QQuickRenderControlPrivate::FrameStatus ritual_get_26QQuickRenderControlPrivate11frameStatus(
    QQuickRenderControlPrivate *self) {
  return self->frameStatus;
}

//  writes the data member FrameStatus
//      QQuickRenderControlPrivate::frameStatus
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickRenderControlPrivate11frameStatus(
    QQuickRenderControlPrivate *self,
    QQuickRenderControlPrivate::FrameStatus value) {
  self->frameStatus = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRenderControlPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRenderControlPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickRenderControlPrivate>());
}
