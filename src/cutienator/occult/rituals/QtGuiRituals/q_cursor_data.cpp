//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcursor_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcursor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcursor.h>
#include <QtCore/qcoreapplication.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qimage.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qvariant.h>
#include <QtGui/private/qcursor_p.h>
#include <QtCore/qdebug.h>
#include <QtGui/qpa/qplatformcursor.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qhighdpiscaling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/kernel/qcursor.cpp, line 663, as _ZN11QCursorDataC1EN2Qt11CursorShapeE
#if !defined(QT_NO_CURSOR)
inline QCursorData::QCursorData(Qt::CursorShape s)
    : ref(1), cshape(s), bm(nullptr), bmm(nullptr), hx(0), hy(0)
{
}
#endif  // !defined(QT_NO_CURSOR)

//  from src/gui/kernel/qcursor.cpp, line 668, as _ZN11QCursorDataD1Ev
#if !defined(QT_NO_CURSOR)
inline QCursorData::~QCursorData()
{
    delete bm;
    delete bmm;
}
#endif  // !defined(QT_NO_CURSOR)

//  from src/gui/kernel/qcursor.cpp, line 718, as _ZN11QCursorData6updateEv
#if !defined(QT_NO_CURSOR)
inline void QCursorData::update()
{
}
#endif  // !defined(QT_NO_CURSOR)
//  -----------------------------------------------------------------------

//  QCursorData::QCursorData(Qt::CursorShape s)
extern "C" Q_DECL_EXPORT
QCursorData *ritual_ZN11QCursorDataC1EN2Qt11CursorShapeE(Qt::CursorShape s) {
  return new QCursorData(s);
}

//  QCursorData::~QCursorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QCursorDataD1Ev(QCursorData *self) {
  delete self;
}

#if !defined(QT_NO_CURSOR)
//  void QCursorData::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QCursorData6updateEv(QCursorData *self) {
  self->update();
}
#endif  // !defined(QT_NO_CURSOR)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtGui/qpixmap.h>

//  QCursorData::QCursorData(const QCursorData &other)
extern "C" Q_DECL_EXPORT
QCursorData *ritual_ZN11QCursorDataC1ERKS_(const QCursorData *other) {
  return new QCursorData(*other);
}

//  reads the data member QAtomicInt QCursorData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_11QCursorData3ref(QCursorData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QCursorData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData3ref(
    QCursorData *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member Qt::CursorShape QCursorData::cshape
extern "C" Q_DECL_EXPORT
Qt::CursorShape ritual_get_11QCursorData6cshape(QCursorData *self) {
  return self->cshape;
}

//  writes the data member Qt::CursorShape QCursorData::cshape
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData6cshape(
    QCursorData *self,
    Qt::CursorShape value) {
  self->cshape = value;
}

//  reads the data member QBitmap * QCursorData::bm
extern "C" Q_DECL_EXPORT
QBitmap *ritual_get_11QCursorData2bm(QCursorData *self) {
  return self->bm;
}

//  writes the data member QBitmap * QCursorData::bm
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData2bm(QCursorData *self, QBitmap *value) {
  self->bm = value;
}

//  reads the data member QBitmap * QCursorData::bmm
extern "C" Q_DECL_EXPORT
QBitmap *ritual_get_11QCursorData3bmm(QCursorData *self) {
  return self->bmm;
}

//  writes the data member QBitmap * QCursorData::bmm
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData3bmm(QCursorData *self, QBitmap *value) {
  self->bmm = value;
}

//  reads the data member QPixmap QCursorData::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_11QCursorData6pixmap(QCursorData *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QCursorData::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData6pixmap(
    QCursorData *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  reads the data member short QCursorData::hx
extern "C" Q_DECL_EXPORT
short ritual_get_11QCursorData2hx(QCursorData *self) {
  return self->hx;
}

//  writes the data member short QCursorData::hx
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData2hx(QCursorData *self, short value) {
  self->hx = value;
}

//  reads the data member short QCursorData::hy
extern "C" Q_DECL_EXPORT
short ritual_get_11QCursorData2hy(QCursorData *self) {
  return self->hy;
}

//  writes the data member short QCursorData::hy
extern "C" Q_DECL_EXPORT
void ritual_set_11QCursorData2hy(QCursorData *self, short value) {
  self->hy = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCursorData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCursorData() {
  return new QMetaType(QMetaType::fromType<QCursorData>());
}
