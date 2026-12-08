//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasimage_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvasimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasimage.h>
#include <QtCanvasPainter/private/qcanvasimage_p.h>
#include <QtCore/qvariant.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimage.cpp, line 305, as _ZN19QCanvasImagePrivateC1Ev
inline QCanvasImagePrivate::QCanvasImagePrivate()
    : id(0)
    , width(0)
    , height(0)
    , devicePixelRatio(1.0)
    , type(DataType::Unknown)
    , sizeInBytes(0)
    , tintColor(QColorConstants::White)
{
}
//  -----------------------------------------------------------------------

//  QCanvasImagePrivate::QCanvasImagePrivate()
extern "C" Q_DECL_EXPORT
QCanvasImagePrivate *ritual_ZN19QCanvasImagePrivateC1Ev() {
  return new QCanvasImagePrivate();
}

//  QCanvasImagePrivate *QCanvasImagePrivate::get(QCanvasImage *image)
extern "C" Q_DECL_EXPORT
QCanvasImagePrivate *ritual_ZN19QCanvasImagePrivate3getEP12QCanvasImage(
    QCanvasImage *image) {
  return QCanvasImagePrivate::get(image);
}

//  const QCanvasImagePrivate *QCanvasImagePrivate::get(const QCanvasImage
//      *image)
extern "C" Q_DECL_EXPORT
const QCanvasImagePrivate *ritual_ZN19QCanvasImagePrivate3getEPK12QCanvasImage(
    const QCanvasImage *image) {
  return QCanvasImagePrivate::get(image);
}

//  QCanvasImagePrivate::~QCanvasImagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImagePrivateD1Ev(QCanvasImagePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  QCanvasImagePrivate::QCanvasImagePrivate(const QCanvasImagePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QCanvasImagePrivate *ritual_ZN19QCanvasImagePrivateC1ERKS_(
    const QCanvasImagePrivate *other) {
  return new QCanvasImagePrivate(*other);
}

//  reads the data member int QCanvasImagePrivate::id
extern "C" Q_DECL_EXPORT
int ritual_get_19QCanvasImagePrivate2id(QCanvasImagePrivate *self) {
  return self->id;
}

//  writes the data member int QCanvasImagePrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate2id(
    QCanvasImagePrivate *self,
    int value) {
  self->id = value;
}

//  reads the data member int QCanvasImagePrivate::width
extern "C" Q_DECL_EXPORT
int ritual_get_19QCanvasImagePrivate5width(QCanvasImagePrivate *self) {
  return self->width;
}

//  writes the data member int QCanvasImagePrivate::width
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate5width(
    QCanvasImagePrivate *self,
    int value) {
  self->width = value;
}

//  reads the data member int QCanvasImagePrivate::height
extern "C" Q_DECL_EXPORT
int ritual_get_19QCanvasImagePrivate6height(QCanvasImagePrivate *self) {
  return self->height;
}

//  writes the data member int QCanvasImagePrivate::height
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate6height(
    QCanvasImagePrivate *self,
    int value) {
  self->height = value;
}

//  reads the data member qreal QCanvasImagePrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QCanvasImagePrivate16devicePixelRatio(
    QCanvasImagePrivate *self) {
  return self->devicePixelRatio;
}

//  writes the data member qreal QCanvasImagePrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate16devicePixelRatio(
    QCanvasImagePrivate *self,
    qreal value) {
  self->devicePixelRatio = value;
}

//  reads the data member DataType QCanvasImagePrivate::type
extern "C" Q_DECL_EXPORT
QCanvasImagePrivate::DataType ritual_get_19QCanvasImagePrivate4type(
    QCanvasImagePrivate *self) {
  return self->type;
}

//  writes the data member DataType QCanvasImagePrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate4type(
    QCanvasImagePrivate *self,
    QCanvasImagePrivate::DataType value) {
  self->type = value;
}

//  reads the data member qsizetype QCanvasImagePrivate::sizeInBytes
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QCanvasImagePrivate11sizeInBytes(
    QCanvasImagePrivate *self) {
  return self->sizeInBytes;
}

//  writes the data member qsizetype QCanvasImagePrivate::sizeInBytes
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate11sizeInBytes(
    QCanvasImagePrivate *self,
    qsizetype value) {
  self->sizeInBytes = value;
}

//  reads the data member QColor QCanvasImagePrivate::tintColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QCanvasImagePrivate9tintColor(
    QCanvasImagePrivate *self) {
  return &self->tintColor;
}

//  writes the data member QColor QCanvasImagePrivate::tintColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImagePrivate9tintColor(
    QCanvasImagePrivate *self,
    const QColor *value) {
  self->tintColor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasImagePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasImagePrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasImagePrivate>());
}
