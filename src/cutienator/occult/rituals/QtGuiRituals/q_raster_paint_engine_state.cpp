//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengine_raster_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qglobal.h>
#include <QtCore/qmutex.h>
#include <QtGui/private/qrasterdefs_p.h>
#include <QtGui/private/qgrayraster_p.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qdebug.h>
#include <QtGui/qbitmap.h>
#include <QtGui/private/qmath_p.h>
#include <QtCore/qrandom.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qpixmap_raster_p.h>
#include <QtGui/private/qimage_p.h>
#include <QtGui/private/qstatictext_p.h>
#include <QtGui/private/qcosmeticstroker_p.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QtGui/private/qmemrotate_p.h>
#include <QtGui/private/qpixellayout_p.h>
#include <QtGui/private/qrgba64_p.h>
#include <QtGui/private/qpaintengine_raster_p.h>
#include <QtGui/private/qoutlinemapper_p.h>
#include <limits.h>
#include <algorithm>
#ifdef Q_OS_WIN
#  include <QtCore/qvarlengtharray.h>
#  include <QtGui/private/qfontengine_p.h>
#  include <QtCore/qt_windows.h>
#ifdef Q_OS_WIN64
#    include <malloc.h>
#  endif
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qpaintengine_raster.cpp, line 3796, as _ZN9QClipDataD1Ev
inline QClipData::~QClipData()
{
    if (m_clipLines)
        free(m_clipLines);
    if (m_spans)
        free(m_spans);
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 525, as _ZN23QRasterPaintEngineStateC1ERKS_
inline QRasterPaintEngineState::QRasterPaintEngineState(const QRasterPaintEngineState &s)
    : QPainterState(s)
    , lastPen(s.lastPen)
    , penData(s.penData)
    , stroker(s.stroker)
    , strokeFlags(s.strokeFlags)
    , lastBrush(s.lastBrush)
    , brushData(s.brushData)
    , fillFlags(s.fillFlags)
    , pixmapFlags(s.pixmapFlags)
    , intOpacity(s.intOpacity)
    , txscale(s.txscale)
    , clip(s.clip)
    , dirty(s.dirty)
    , flag_bits(s.flag_bits)
{
    brushData.tempImage = nullptr;
    penData.tempImage = nullptr;
    flags.has_clip_ownership = false;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 497, as _ZN23QRasterPaintEngineStateC1Ev
inline QRasterPaintEngineState::QRasterPaintEngineState()
{
    stroker = nullptr;

    fillFlags = 0;
    strokeFlags = 0;
    pixmapFlags = 0;

    intOpacity = 256;

    txscale = 1.;

    flag_bits = 0;
    flags.fast_pen = true;
    flags.non_complex_pen = false;
    flags.antialiased = false;
    flags.bilinear = false;
    flags.fast_text = true;
    flags.tx_noshear = true;
    flags.fast_images = true;
    flags.cosmetic_brush = true;

    clip = nullptr;
    flags.has_clip_ownership = false;

    dirty = 0;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 490, as _ZN23QRasterPaintEngineStateD1Ev
inline QRasterPaintEngineState::~QRasterPaintEngineState()
{
    if (flags.has_clip_ownership)
        delete clip;
}
//  -----------------------------------------------------------------------

//  QRasterPaintEngineState::QRasterPaintEngineState(const
//      QRasterPaintEngineState &other)
extern "C" Q_DECL_EXPORT
QRasterPaintEngineState *ritual_ZN23QRasterPaintEngineStateC1ERKS_(
    const QRasterPaintEngineState *other) {
  return new QRasterPaintEngineState(*other);
}

//  QRasterPaintEngineState::QRasterPaintEngineState()
extern "C" Q_DECL_EXPORT
QRasterPaintEngineState *ritual_ZN23QRasterPaintEngineStateC1Ev() {
  return new QRasterPaintEngineState();
}

//  QRasterPaintEngineState::~QRasterPaintEngineState()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRasterPaintEngineStateD1Ev(QRasterPaintEngineState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpen.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QtGui/qbrush.h>

//  reads the data member QPen QRasterPaintEngineState::lastPen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_23QRasterPaintEngineState7lastPen(
    QRasterPaintEngineState *self) {
  return &self->lastPen;
}

//  writes the data member QPen QRasterPaintEngineState::lastPen
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState7lastPen(
    QRasterPaintEngineState *self,
    const QPen *value) {
  self->lastPen = *value;
}

//  reads the data member QSpanData QRasterPaintEngineState::penData
extern "C" Q_DECL_EXPORT
QSpanData *ritual_get_23QRasterPaintEngineState7penData(
    QRasterPaintEngineState *self) {
  return &self->penData;
}

//  writes the data member QSpanData QRasterPaintEngineState::penData
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState7penData(
    QRasterPaintEngineState *self,
    const QSpanData *value) {
  self->penData = *value;
}

//  reads the data member QStrokerOps * QRasterPaintEngineState::stroker
extern "C" Q_DECL_EXPORT
QStrokerOps *ritual_get_23QRasterPaintEngineState7stroker(
    QRasterPaintEngineState *self) {
  return self->stroker;
}

//  writes the data member QStrokerOps * QRasterPaintEngineState::stroker
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState7stroker(
    QRasterPaintEngineState *self,
    QStrokerOps *value) {
  self->stroker = value;
}

//  reads the data member uint QRasterPaintEngineState::strokeFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState11strokeFlags(
    QRasterPaintEngineState *self) {
  return self->strokeFlags;
}

//  writes the data member uint QRasterPaintEngineState::strokeFlags
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState11strokeFlags(
    QRasterPaintEngineState *self,
    uint value) {
  self->strokeFlags = value;
}

//  reads the data member QBrush QRasterPaintEngineState::lastBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_23QRasterPaintEngineState9lastBrush(
    QRasterPaintEngineState *self) {
  return &self->lastBrush;
}

//  writes the data member QBrush QRasterPaintEngineState::lastBrush
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState9lastBrush(
    QRasterPaintEngineState *self,
    const QBrush *value) {
  self->lastBrush = *value;
}

//  reads the data member QSpanData QRasterPaintEngineState::brushData
extern "C" Q_DECL_EXPORT
QSpanData *ritual_get_23QRasterPaintEngineState9brushData(
    QRasterPaintEngineState *self) {
  return &self->brushData;
}

//  writes the data member QSpanData QRasterPaintEngineState::brushData
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState9brushData(
    QRasterPaintEngineState *self,
    const QSpanData *value) {
  self->brushData = *value;
}

//  reads the data member uint QRasterPaintEngineState::fillFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState9fillFlags(
    QRasterPaintEngineState *self) {
  return self->fillFlags;
}

//  writes the data member uint QRasterPaintEngineState::fillFlags
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState9fillFlags(
    QRasterPaintEngineState *self,
    uint value) {
  self->fillFlags = value;
}

//  reads the data member uint QRasterPaintEngineState::pixmapFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState11pixmapFlags(
    QRasterPaintEngineState *self) {
  return self->pixmapFlags;
}

//  writes the data member uint QRasterPaintEngineState::pixmapFlags
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState11pixmapFlags(
    QRasterPaintEngineState *self,
    uint value) {
  self->pixmapFlags = value;
}

//  reads the data member int QRasterPaintEngineState::intOpacity
extern "C" Q_DECL_EXPORT
int ritual_get_23QRasterPaintEngineState10intOpacity(
    QRasterPaintEngineState *self) {
  return self->intOpacity;
}

//  writes the data member int QRasterPaintEngineState::intOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState10intOpacity(
    QRasterPaintEngineState *self,
    int value) {
  self->intOpacity = value;
}

//  reads the data member qreal QRasterPaintEngineState::txscale
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QRasterPaintEngineState7txscale(
    QRasterPaintEngineState *self) {
  return self->txscale;
}

//  writes the data member qreal QRasterPaintEngineState::txscale
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState7txscale(
    QRasterPaintEngineState *self,
    qreal value) {
  self->txscale = value;
}

//  reads the data member QClipData * QRasterPaintEngineState::clip
extern "C" Q_DECL_EXPORT
QClipData *ritual_get_23QRasterPaintEngineState4clip(
    QRasterPaintEngineState *self) {
  return self->clip;
}

//  writes the data member QClipData * QRasterPaintEngineState::clip
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState4clip(
    QRasterPaintEngineState *self,
    QClipData *value) {
  self->clip = value;
}

//  reads the data member uint QRasterPaintEngineState::dirty
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5dirty(
    QRasterPaintEngineState *self) {
  return self->dirty;
}

//  writes the data member uint QRasterPaintEngineState::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5dirty(
    QRasterPaintEngineState *self,
    uint value) {
  self->dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRasterPaintEngineState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRasterPaintEngineState() {
  return new QMetaType(QMetaType::fromType<QRasterPaintEngineState>());
}
