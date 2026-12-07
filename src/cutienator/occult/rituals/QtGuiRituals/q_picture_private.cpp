//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpicture_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpicture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpicture.h>
#include <QtGui/private/qpicture_p.h>
#ifndef QT_NO_PICTURE
#include <QtCore/private/qfactoryloader_p.h>
#include <QtGui/private/qpaintengine_pic_p.h>
#include <QtGui/private/qfont_p.h>
#include <QtGui/qguiapplication.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qfile.h>
#include <QtGui/qimage.h>
#include <QtCore/qmutex.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpixmap.h>
#include <QtGui/qregion.h>
#include <QtCore/qdebug.h>
#include <QtCore/private/qlocking_p.h>
#include <algorithm>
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

//  from src/gui/image/qpicture.cpp, line 96, as local:qpicture.cpp:mfhdr_maj
#if !defined(QT_NO_PICTURE)
static const quint16 mfhdr_maj = QDataStream::Qt_DefaultCompiledVersion;
#endif  // !defined(QT_NO_PICTURE)

//  from src/gui/image/qpicture.cpp, line 97, as local:qpicture.cpp:mfhdr_min
#if !defined(QT_NO_PICTURE)
static const quint16 mfhdr_min = 0;
#endif  // !defined(QT_NO_PICTURE)

//  from src/gui/image/qpicture.cpp, line 1006, as _ZN15QPicturePrivate11resetFormatEv
#if !defined(QT_NO_PICTURE)
inline void QPicturePrivate::resetFormat()
{
    formatOk = false;
    formatMajor = mfhdr_maj;
    formatMinor = mfhdr_min;
}
#endif  // !defined(QT_NO_PICTURE)

//  from src/gui/image/qpicture.cpp, line 973, as _ZN15QPicturePrivateC1Ev
#if !defined(QT_NO_PICTURE)
inline QPicturePrivate::QPicturePrivate()
    : pictb(&pictbData),
      in_memory_only(false)
{
}
#endif  // !defined(QT_NO_PICTURE)

//  from src/gui/image/qpicture.cpp, line 984, as _ZN15QPicturePrivateC1ERKS_
#if !defined(QT_NO_PICTURE)
inline QPicturePrivate::QPicturePrivate(const QPicturePrivate &other)
    : pictb(&pictbData),
      trecs(other.trecs),
      formatOk(other.formatOk),
      formatMinor(other.formatMinor),
      brect(other.brect),
      override_rect(other.override_rect),
      in_memory_only(false)
{
    pictb.setData(other.pictb.data(), other.pictb.size());
    if (other.pictb.isOpen()) {
        pictb.open(other.pictb.openMode());
        pictb.seek(other.pictb.pos());
    }
}
#endif  // !defined(QT_NO_PICTURE)
//  -----------------------------------------------------------------------

//  QPicturePrivate::QPicturePrivate()
extern "C" Q_DECL_EXPORT
QPicturePrivate *ritual_ZN15QPicturePrivateC1Ev() {
  return new QPicturePrivate();
}

//  QPicturePrivate::QPicturePrivate(const QPicturePrivate &other)
extern "C" Q_DECL_EXPORT
QPicturePrivate *ritual_ZN15QPicturePrivateC1ERKS_(
    const QPicturePrivate *other) {
  return new QPicturePrivate(*other);
}

//  QPicturePrivate::~QPicturePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPicturePrivateD1Ev(QPicturePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qrect.h>
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#include <QtCore/qlist.h>

//  reads the data member QAtomicInt QPicturePrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_15QPicturePrivate3ref(QPicturePrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QPicturePrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate3ref(
    QPicturePrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QByteArray QPicturePrivate::pictbData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QPicturePrivate9pictbData(QPicturePrivate *self) {
  return &self->pictbData;
}

//  writes the data member QByteArray QPicturePrivate::pictbData
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate9pictbData(
    QPicturePrivate *self,
    const QByteArray *value) {
  self->pictbData = *value;
}

//  reads the data member int QPicturePrivate::trecs
extern "C" Q_DECL_EXPORT
int ritual_get_15QPicturePrivate5trecs(QPicturePrivate *self) {
  return self->trecs;
}

//  writes the data member int QPicturePrivate::trecs
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate5trecs(QPicturePrivate *self, int value) {
  self->trecs = value;
}

//  reads the data member bool QPicturePrivate::formatOk
extern "C" Q_DECL_EXPORT
bool ritual_get_15QPicturePrivate8formatOk(QPicturePrivate *self) {
  return self->formatOk;
}

//  writes the data member bool QPicturePrivate::formatOk
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate8formatOk(
    QPicturePrivate *self,
    bool value) {
  self->formatOk = value;
}

//  reads the data member int QPicturePrivate::formatMajor
extern "C" Q_DECL_EXPORT
int ritual_get_15QPicturePrivate11formatMajor(QPicturePrivate *self) {
  return self->formatMajor;
}

//  writes the data member int QPicturePrivate::formatMajor
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate11formatMajor(
    QPicturePrivate *self,
    int value) {
  self->formatMajor = value;
}

//  reads the data member int QPicturePrivate::formatMinor
extern "C" Q_DECL_EXPORT
int ritual_get_15QPicturePrivate11formatMinor(QPicturePrivate *self) {
  return self->formatMinor;
}

//  writes the data member int QPicturePrivate::formatMinor
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate11formatMinor(
    QPicturePrivate *self,
    int value) {
  self->formatMinor = value;
}

//  reads the data member QRect QPicturePrivate::brect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15QPicturePrivate5brect(QPicturePrivate *self) {
  return &self->brect;
}

//  writes the data member QRect QPicturePrivate::brect
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate5brect(
    QPicturePrivate *self,
    const QRect *value) {
  self->brect = *value;
}

//  reads the data member QRect QPicturePrivate::override_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15QPicturePrivate13override_rect(QPicturePrivate *self) {
  return &self->override_rect;
}

//  writes the data member QRect QPicturePrivate::override_rect
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate13override_rect(
    QPicturePrivate *self,
    const QRect *value) {
  self->override_rect = *value;
}

//  reads the data member bool QPicturePrivate::in_memory_only
extern "C" Q_DECL_EXPORT
bool ritual_get_15QPicturePrivate14in_memory_only(QPicturePrivate *self) {
  return self->in_memory_only;
}

//  writes the data member bool QPicturePrivate::in_memory_only
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate14in_memory_only(
    QPicturePrivate *self,
    bool value) {
  self->in_memory_only = value;
}

//  reads the data member QList<QImage> QPicturePrivate::image_list
extern "C" Q_DECL_EXPORT
QList<QImage> *ritual_get_15QPicturePrivate10image_list(
    QPicturePrivate *self) {
  return &self->image_list;
}

//  writes the data member QList<QImage> QPicturePrivate::image_list
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate10image_list(
    QPicturePrivate *self,
    const QList<QImage> *value) {
  self->image_list = *value;
}

//  reads the data member QList<QPixmap> QPicturePrivate::pixmap_list
extern "C" Q_DECL_EXPORT
QList<QPixmap> *ritual_get_15QPicturePrivate11pixmap_list(
    QPicturePrivate *self) {
  return &self->pixmap_list;
}

//  writes the data member QList<QPixmap> QPicturePrivate::pixmap_list
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate11pixmap_list(
    QPicturePrivate *self,
    const QList<QPixmap> *value) {
  self->pixmap_list = *value;
}

//  reads the data member QList<QBrush> QPicturePrivate::brush_list
extern "C" Q_DECL_EXPORT
QList<QBrush> *ritual_get_15QPicturePrivate10brush_list(
    QPicturePrivate *self) {
  return &self->brush_list;
}

//  writes the data member QList<QBrush> QPicturePrivate::brush_list
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate10brush_list(
    QPicturePrivate *self,
    const QList<QBrush> *value) {
  self->brush_list = *value;
}

//  reads the data member QList<QPen> QPicturePrivate::pen_list
extern "C" Q_DECL_EXPORT
QList<QPen> *ritual_get_15QPicturePrivate8pen_list(QPicturePrivate *self) {
  return &self->pen_list;
}

//  writes the data member QList<QPen> QPicturePrivate::pen_list
extern "C" Q_DECL_EXPORT
void ritual_set_15QPicturePrivate8pen_list(
    QPicturePrivate *self,
    const QList<QPen> *value) {
  self->pen_list = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_PICTURE)
//  void QPicturePrivate::resetFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPicturePrivate11resetFormatEv(QPicturePrivate *self) {
  self->resetFormat();
}
#endif  // !defined(QT_NO_PICTURE)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPicturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPicturePrivate() {
  return new QMetaType(QMetaType::fromType<QPicturePrivate>());
}
