//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpen_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpen.h>
#include <QtGui/private/qpen_p.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qvariant.h>
#include <QtGui/qbrush.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qpen.cpp, line 192, as _ZN11QPenPrivateC1ERK6QBrushdN2Qt8PenStyleENS3_11PenCapStyleENS3_12PenJoinStyleE
inline QPenPrivate::QPenPrivate(const QBrush &_brush, qreal _width, Qt::PenStyle penStyle,
                         Qt::PenCapStyle _capStyle, Qt::PenJoinStyle _joinStyle)
    : dashOffset(0), miterLimit(2),
      cosmetic(false)
{
    width = _width;
    brush = _brush;
    style = penStyle;
    capStyle = _capStyle;
    joinStyle = _joinStyle;
}
//  -----------------------------------------------------------------------

//  QPenPrivate::QPenPrivate(const QBrush &brush, qreal width, Qt::PenStyle
//      a2, Qt::PenCapStyle a3, Qt::PenJoinStyle _joinStyle)
extern "C" Q_DECL_EXPORT
QPenPrivate *ritual_ZN11QPenPrivateC1ERK6QBrushdN2Qt8PenStyleENS3_11PenCapStyleENS3_12PenJoinStyleE(
    const QBrush *brush,
    qreal width,
    Qt::PenStyle a2,
    Qt::PenCapStyle a3,
    Qt::PenJoinStyle _joinStyle) {
  return new QPenPrivate(*brush, width, a2, a3, _joinStyle);
}

//  QPenPrivate::~QPenPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPenPrivateD1Ev(QPenPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPenPrivate::QPenPrivate(const QPenPrivate &other)
extern "C" Q_DECL_EXPORT
QPenPrivate *ritual_ZN11QPenPrivateC1ERKS_(const QPenPrivate *other) {
  return new QPenPrivate(*other);
}

//  reads the data member qreal QPenPrivate::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QPenPrivate5width(QPenPrivate *self) {
  return self->width;
}

//  writes the data member qreal QPenPrivate::width
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate5width(QPenPrivate *self, qreal value) {
  self->width = value;
}

//  reads the data member QBrush QPenPrivate::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_11QPenPrivate5brush(QPenPrivate *self) {
  return &self->brush;
}

//  writes the data member QBrush QPenPrivate::brush
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate5brush(QPenPrivate *self, const QBrush *value) {
  self->brush = *value;
}

//  reads the data member Qt::PenStyle QPenPrivate::style
extern "C" Q_DECL_EXPORT
Qt::PenStyle ritual_get_11QPenPrivate5style(QPenPrivate *self) {
  return self->style;
}

//  writes the data member Qt::PenStyle QPenPrivate::style
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate5style(QPenPrivate *self, Qt::PenStyle value) {
  self->style = value;
}

//  reads the data member Qt::PenCapStyle QPenPrivate::capStyle
extern "C" Q_DECL_EXPORT
Qt::PenCapStyle ritual_get_11QPenPrivate8capStyle(QPenPrivate *self) {
  return self->capStyle;
}

//  writes the data member Qt::PenCapStyle QPenPrivate::capStyle
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate8capStyle(
    QPenPrivate *self,
    Qt::PenCapStyle value) {
  self->capStyle = value;
}

//  reads the data member Qt::PenJoinStyle QPenPrivate::joinStyle
extern "C" Q_DECL_EXPORT
Qt::PenJoinStyle ritual_get_11QPenPrivate9joinStyle(QPenPrivate *self) {
  return self->joinStyle;
}

//  writes the data member Qt::PenJoinStyle QPenPrivate::joinStyle
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate9joinStyle(
    QPenPrivate *self,
    Qt::PenJoinStyle value) {
  self->joinStyle = value;
}

//  reads the data member QList<qreal> QPenPrivate::dashPattern
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_11QPenPrivate11dashPattern(QPenPrivate *self) {
  return &self->dashPattern;
}

//  writes the data member QList<qreal> QPenPrivate::dashPattern
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate11dashPattern(
    QPenPrivate *self,
    const QList<double> *value) {
  self->dashPattern = *value;
}

//  reads the data member qreal QPenPrivate::dashOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QPenPrivate10dashOffset(QPenPrivate *self) {
  return self->dashOffset;
}

//  writes the data member qreal QPenPrivate::dashOffset
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate10dashOffset(QPenPrivate *self, qreal value) {
  self->dashOffset = value;
}

//  reads the data member qreal QPenPrivate::miterLimit
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QPenPrivate10miterLimit(QPenPrivate *self) {
  return self->miterLimit;
}

//  writes the data member qreal QPenPrivate::miterLimit
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate10miterLimit(QPenPrivate *self, qreal value) {
  self->miterLimit = value;
}

//  reads the data member uint QPenPrivate::cosmetic
extern "C" Q_DECL_EXPORT
uint ritual_get_11QPenPrivate8cosmetic(QPenPrivate *self) {
  return self->cosmetic;
}

//  writes the data member uint QPenPrivate::cosmetic
extern "C" Q_DECL_EXPORT
void ritual_set_11QPenPrivate8cosmetic(QPenPrivate *self, uint value) {
  self->cosmetic = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPenPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPenPrivate() {
  return new QMetaType(QMetaType::fromType<QPenPrivate>());
}
