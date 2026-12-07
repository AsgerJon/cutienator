//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandview_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandview.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/qwaylandview.h>
#include <QtWaylandCompositor/private/qwaylandview_p.h>
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtWaylandCompositor/QWaylandSeat>
#include <QtWaylandCompositor/QWaylandCompositor>
#include <QtCore/QMutex>
#include <QtCore/qpointer.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwayland/src/compositor/compositor_api/qwaylandview.cpp, line 112, as _ZN19QWaylandViewPrivate16clearFrontBufferEv
inline void QWaylandViewPrivate::clearFrontBuffer()
{
    if (!bufferLocked) {
        currentBuffer = QWaylandBufferRef();
        currentDamage = QRegion();
    }
}
//  -----------------------------------------------------------------------

//  A QWaylandViewPrivate that Python can take functions over in. Every QWaylandViewPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWaylandViewPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWaylandViewPrivate : public QWaylandViewPrivate {
public:
  using QWaylandViewPrivate::QWaylandViewPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandViewPrivateCall0 cuteCall = reinterpret_cast<CuteQWaylandViewPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWaylandView *QWaylandViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandView *ritual_ZN19QWaylandViewPrivate6q_funcEv(
    QWaylandViewPrivate *self) {
  return self->q_func();
}

//  const QWaylandView *QWaylandViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandView *ritual_ZNK19QWaylandViewPrivate6q_funcEv(
    const QWaylandViewPrivate *self) {
  return self->q_func();
}

//  QWaylandViewPrivate *QWaylandViewPrivate::get(QWaylandView *view)
extern "C" Q_DECL_EXPORT
QWaylandViewPrivate *ritual_ZN19QWaylandViewPrivate3getEP12QWaylandView(
    QWaylandView *view) {
  return QWaylandViewPrivate::get(view);
}

//  QWaylandViewPrivate::QWaylandViewPrivate()
extern "C" Q_DECL_EXPORT
QWaylandViewPrivate *ritual_ZN19QWaylandViewPrivateC1Ev() {
  return new CuteQWaylandViewPrivate();
}

//  void QWaylandViewPrivate::clearFrontBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandViewPrivate16clearFrontBufferEv(
    QWaylandViewPrivate *self) {
  self->clearFrontBuffer();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtWaylandCompositor/qwaylandbufferref.h>
#include <QtGui/qregion.h>

//  reads the data member QObject * QWaylandViewPrivate::renderObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_19QWaylandViewPrivate12renderObject(
    QWaylandViewPrivate *self) {
  return self->renderObject;
}

//  writes the data member QObject * QWaylandViewPrivate::renderObject
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate12renderObject(
    QWaylandViewPrivate *self,
    QObject *value) {
  self->renderObject = value;
}

//  reads the data member QWaylandSurface * QWaylandViewPrivate::surface
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_get_19QWaylandViewPrivate7surface(
    QWaylandViewPrivate *self) {
  return self->surface;
}

//  writes the data member QWaylandSurface * QWaylandViewPrivate::surface
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate7surface(
    QWaylandViewPrivate *self,
    QWaylandSurface *value) {
  self->surface = value;
}

//  reads the data member QWaylandOutput * QWaylandViewPrivate::output
extern "C" Q_DECL_EXPORT
QWaylandOutput *ritual_get_19QWaylandViewPrivate6output(
    QWaylandViewPrivate *self) {
  return self->output;
}

//  writes the data member QWaylandOutput * QWaylandViewPrivate::output
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate6output(
    QWaylandViewPrivate *self,
    QWaylandOutput *value) {
  self->output = value;
}

//  reads the data member QPointF QWaylandViewPrivate::requestedPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_19QWaylandViewPrivate12requestedPos(
    QWaylandViewPrivate *self) {
  return &self->requestedPos;
}

//  writes the data member QPointF QWaylandViewPrivate::requestedPos
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate12requestedPos(
    QWaylandViewPrivate *self,
    const QPointF *value) {
  self->requestedPos = *value;
}

//  reads the data member QWaylandBufferRef
//      QWaylandViewPrivate::currentBuffer
extern "C" Q_DECL_EXPORT
QWaylandBufferRef *ritual_get_19QWaylandViewPrivate13currentBuffer(
    QWaylandViewPrivate *self) {
  return &self->currentBuffer;
}

//  writes the data member QWaylandBufferRef
//      QWaylandViewPrivate::currentBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate13currentBuffer(
    QWaylandViewPrivate *self,
    const QWaylandBufferRef *value) {
  self->currentBuffer = *value;
}

//  reads the data member QRegion QWaylandViewPrivate::currentDamage
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_19QWaylandViewPrivate13currentDamage(
    QWaylandViewPrivate *self) {
  return &self->currentDamage;
}

//  writes the data member QRegion QWaylandViewPrivate::currentDamage
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate13currentDamage(
    QWaylandViewPrivate *self,
    const QRegion *value) {
  self->currentDamage = *value;
}

//  reads the data member QWaylandBufferRef QWaylandViewPrivate::nextBuffer
extern "C" Q_DECL_EXPORT
QWaylandBufferRef *ritual_get_19QWaylandViewPrivate10nextBuffer(
    QWaylandViewPrivate *self) {
  return &self->nextBuffer;
}

//  writes the data member QWaylandBufferRef QWaylandViewPrivate::nextBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate10nextBuffer(
    QWaylandViewPrivate *self,
    const QWaylandBufferRef *value) {
  self->nextBuffer = *value;
}

//  reads the data member QRegion QWaylandViewPrivate::nextDamage
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_19QWaylandViewPrivate10nextDamage(
    QWaylandViewPrivate *self) {
  return &self->nextDamage;
}

//  writes the data member QRegion QWaylandViewPrivate::nextDamage
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate10nextDamage(
    QWaylandViewPrivate *self,
    const QRegion *value) {
  self->nextDamage = *value;
}

//  reads the data member bool QWaylandViewPrivate::nextBufferCommitted
extern "C" Q_DECL_EXPORT
bool ritual_get_19QWaylandViewPrivate19nextBufferCommitted(
    QWaylandViewPrivate *self) {
  return self->nextBufferCommitted;
}

//  writes the data member bool QWaylandViewPrivate::nextBufferCommitted
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate19nextBufferCommitted(
    QWaylandViewPrivate *self,
    bool value) {
  self->nextBufferCommitted = value;
}

//  reads the data member bool QWaylandViewPrivate::bufferLocked
extern "C" Q_DECL_EXPORT
bool ritual_get_19QWaylandViewPrivate12bufferLocked(
    QWaylandViewPrivate *self) {
  return self->bufferLocked;
}

//  writes the data member bool QWaylandViewPrivate::bufferLocked
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate12bufferLocked(
    QWaylandViewPrivate *self,
    bool value) {
  self->bufferLocked = value;
}

//  reads the data member bool
//      QWaylandViewPrivate::broadcastRequestedPositionChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_19QWaylandViewPrivate33broadcastRequestedPositionChanged(
    QWaylandViewPrivate *self) {
  return self->broadcastRequestedPositionChanged;
}

//  writes the data member bool
//      QWaylandViewPrivate::broadcastRequestedPositionChanged
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate33broadcastRequestedPositionChanged(
    QWaylandViewPrivate *self,
    bool value) {
  self->broadcastRequestedPositionChanged = value;
}

//  reads the data member bool QWaylandViewPrivate::forceAdvanceSucceed
extern "C" Q_DECL_EXPORT
bool ritual_get_19QWaylandViewPrivate19forceAdvanceSucceed(
    QWaylandViewPrivate *self) {
  return self->forceAdvanceSucceed;
}

//  writes the data member bool QWaylandViewPrivate::forceAdvanceSucceed
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate19forceAdvanceSucceed(
    QWaylandViewPrivate *self,
    bool value) {
  self->forceAdvanceSucceed = value;
}

//  reads the data member bool QWaylandViewPrivate::allowDiscardFrontBuffer
extern "C" Q_DECL_EXPORT
bool ritual_get_19QWaylandViewPrivate23allowDiscardFrontBuffer(
    QWaylandViewPrivate *self) {
  return self->allowDiscardFrontBuffer;
}

//  writes the data member bool QWaylandViewPrivate::allowDiscardFrontBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate23allowDiscardFrontBuffer(
    QWaylandViewPrivate *self,
    bool value) {
  self->allowDiscardFrontBuffer = value;
}

//  reads the data member bool QWaylandViewPrivate::independentFrameCallback
extern "C" Q_DECL_EXPORT
bool ritual_get_19QWaylandViewPrivate24independentFrameCallback(
    QWaylandViewPrivate *self) {
  return self->independentFrameCallback;
}

//  writes the data member bool QWaylandViewPrivate::independentFrameCallback
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandViewPrivate24independentFrameCallback(
    QWaylandViewPrivate *self,
    bool value) {
  self->independentFrameCallback = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQWaylandViewPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandViewPrivate(
    QWaylandViewPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandViewPrivate *>(self)->take(key, call);
}

//  the QMetaType of QWaylandViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandViewPrivate() {
  return new QMetaType(QMetaType::fromType<QWaylandViewPrivate>());
}
