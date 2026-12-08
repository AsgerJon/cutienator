//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglpaintengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglpaintengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglgradientcache_p.h>
#include <QtOpenGL/private/qopengltexturecache_p.h>
#include <QtOpenGL/private/qopenglpaintengine_p.h>
#include <QtOpenGL/private/qopenglpaintdevice_p.h>
#include <string.h> //for memcpy
#include <QtCore/qmath.h>
#include <QtGui/private/qopengl_p.h>
#include <QtGui/private/qopenglcontext_p.h>
#include <QtGui/private/qopenglextensions_p.h>
#include <QtGui/private/qpaintengineex_p.h>
#include <QtGui/QPaintEngine>
#include <QtGui/private/qpainter_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qdatabuffer_p.h>
#include <QtGui/private/qstatictext_p.h>
#include <QtGui/private/qtriangulator_p.h>
#include <QtOpenGL/private/qopenglengineshadermanager_p.h>
#include <QtOpenGL/private/qopengl2pexvertexarray_p.h>
#include <QtOpenGL/private/qopengltextureglyphcache_p.h>
#include <QtCore/QDebug>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/opengl/qopenglpaintengine.cpp, line 2693, as _ZN24QOpenGL2PaintEngineStateC1ERKS_
inline QOpenGL2PaintEngineState::QOpenGL2PaintEngineState(const QOpenGL2PaintEngineState &other)
    : QPainterState(other)
{
    isNew = true;
    needsClipBufferClear = other.needsClipBufferClear;
    clipTestEnabled = other.clipTestEnabled;
    currentClip = other.currentClip;
    canRestoreClip = other.canRestoreClip;
    rectangleClip = other.rectangleClip;
}

//  from src/opengl/qopenglpaintengine.cpp, line 2704, as _ZN24QOpenGL2PaintEngineStateC1Ev
inline QOpenGL2PaintEngineState::QOpenGL2PaintEngineState()
{
    isNew = true;
    needsClipBufferClear = true;
    clipTestEnabled = false;
    canRestoreClip = true;
}

//  from src/opengl/qopenglpaintengine.cpp, line 2712, as _ZN24QOpenGL2PaintEngineStateD1Ev
inline QOpenGL2PaintEngineState::~QOpenGL2PaintEngineState()
{
}
//  -----------------------------------------------------------------------

//  QOpenGL2PaintEngineState::QOpenGL2PaintEngineState(const
//      QOpenGL2PaintEngineState &other)
extern "C" Q_DECL_EXPORT
QOpenGL2PaintEngineState *ritual_ZN24QOpenGL2PaintEngineStateC1ERKS_(
    const QOpenGL2PaintEngineState *other) {
  return new QOpenGL2PaintEngineState(*other);
}

//  QOpenGL2PaintEngineState::QOpenGL2PaintEngineState()
extern "C" Q_DECL_EXPORT
QOpenGL2PaintEngineState *ritual_ZN24QOpenGL2PaintEngineStateC1Ev() {
  return new QOpenGL2PaintEngineState();
}

//  QOpenGL2PaintEngineState::~QOpenGL2PaintEngineState()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGL2PaintEngineStateD1Ev(
    QOpenGL2PaintEngineState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member uint QOpenGL2PaintEngineState::isNew
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState5isNew(
    QOpenGL2PaintEngineState *self) {
  return self->isNew;
}

//  writes the data member uint QOpenGL2PaintEngineState::isNew
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState5isNew(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->isNew = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::needsClipBufferClear
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState20needsClipBufferClear(
    QOpenGL2PaintEngineState *self) {
  return self->needsClipBufferClear;
}

//  writes the data member uint
//      QOpenGL2PaintEngineState::needsClipBufferClear
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState20needsClipBufferClear(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->needsClipBufferClear = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::clipTestEnabled
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState15clipTestEnabled(
    QOpenGL2PaintEngineState *self) {
  return self->clipTestEnabled;
}

//  writes the data member uint QOpenGL2PaintEngineState::clipTestEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState15clipTestEnabled(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->clipTestEnabled = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::canRestoreClip
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState14canRestoreClip(
    QOpenGL2PaintEngineState *self) {
  return self->canRestoreClip;
}

//  writes the data member uint QOpenGL2PaintEngineState::canRestoreClip
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState14canRestoreClip(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->canRestoreClip = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::matrixChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState13matrixChanged(
    QOpenGL2PaintEngineState *self) {
  return self->matrixChanged;
}

//  writes the data member uint QOpenGL2PaintEngineState::matrixChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState13matrixChanged(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->matrixChanged = value;
}

//  reads the data member uint
//      QOpenGL2PaintEngineState::compositionModeChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState22compositionModeChanged(
    QOpenGL2PaintEngineState *self) {
  return self->compositionModeChanged;
}

//  writes the data member uint
//      QOpenGL2PaintEngineState::compositionModeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState22compositionModeChanged(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->compositionModeChanged = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::opacityChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState14opacityChanged(
    QOpenGL2PaintEngineState *self) {
  return self->opacityChanged;
}

//  writes the data member uint QOpenGL2PaintEngineState::opacityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState14opacityChanged(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->opacityChanged = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::renderHintsChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState18renderHintsChanged(
    QOpenGL2PaintEngineState *self) {
  return self->renderHintsChanged;
}

//  writes the data member uint QOpenGL2PaintEngineState::renderHintsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState18renderHintsChanged(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->renderHintsChanged = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::clipChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState11clipChanged(
    QOpenGL2PaintEngineState *self) {
  return self->clipChanged;
}

//  writes the data member uint QOpenGL2PaintEngineState::clipChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState11clipChanged(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->clipChanged = value;
}

//  reads the data member uint QOpenGL2PaintEngineState::currentClip
extern "C" Q_DECL_EXPORT
uint ritual_get_24QOpenGL2PaintEngineState11currentClip(
    QOpenGL2PaintEngineState *self) {
  return self->currentClip;
}

//  writes the data member uint QOpenGL2PaintEngineState::currentClip
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState11currentClip(
    QOpenGL2PaintEngineState *self,
    uint value) {
  self->currentClip = value;
}

//  reads the data member QRect QOpenGL2PaintEngineState::rectangleClip
extern "C" Q_DECL_EXPORT
QRect *ritual_get_24QOpenGL2PaintEngineState13rectangleClip(
    QOpenGL2PaintEngineState *self) {
  return &self->rectangleClip;
}

//  writes the data member QRect QOpenGL2PaintEngineState::rectangleClip
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGL2PaintEngineState13rectangleClip(
    QOpenGL2PaintEngineState *self,
    const QRect *value) {
  self->rectangleClip = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGL2PaintEngineState, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGL2PaintEngineState() {
  return new QMetaType(QMetaType::fromType<QOpenGL2PaintEngineState>());
}
