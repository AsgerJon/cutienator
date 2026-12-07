//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qicon_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qicon.h>
#include <QtGui/private/qicon_p.h>
#include <QtGui/qiconengine.h>
#include <QtGui/qiconengineplugin.h>
#include <QtGui/qimagereader.h>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtGui/private/qiconloader_p.h>
#include <QtGui/qpainter.h>
#include <QtCore/qfileinfo.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimedatabase.h>
#include <QtCore/qmimetype.h>
#endif
#include <QtGui/qpixmapcache.h>
#include <QtCore/qvariant.h>
#include <QtCore/qcache.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtGui/qpalette.h>
#include <QtCore/qmath.h>
#include <QtGui/private/qhexstring_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/private/qoffsetstringarray_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/image/qicon.cpp, line 107, as local:qicon.cpp:nextSerialNumCounter
#if !defined(QT_NO_ICON)
static int nextSerialNumCounter()
{
    Q_CONSTINIT static QBasicAtomicInt serial = Q_BASIC_ATOMIC_INITIALIZER(0);
    return 1 + serial.fetchAndAddRelaxed(1);
}
#endif  // !defined(QT_NO_ICON)

//  from src/gui/image/qicon.cpp, line 132, as _ZN12QIconPrivateC1EP11QIconEngine
#if !defined(QT_NO_ICON)
inline QIconPrivate::QIconPrivate(QIconEngine *e)
    : engine(e), ref(1),
      serialNum(nextSerialNumCounter()),
    detach_no(0),
    is_mask(false)
{
}
#endif  // !defined(QT_NO_ICON)

//  from src/gui/image/qicon.cpp, line 156, as _ZN12QIconPrivate22pixmapDevicePixelRatioEdRK5QSizeS2_
#if !defined(QT_NO_ICON)
inline qreal QIconPrivate::pixmapDevicePixelRatio(qreal displayDevicePixelRatio, const QSize &requestedSize, const QSize &actualSize)
{
    QSize targetSize = requestedSize * displayDevicePixelRatio;
    if ((actualSize.width() == targetSize.width() && actualSize.height() <= targetSize.height()) ||
        (actualSize.width() <= targetSize.width() && actualSize.height() == targetSize.height())) {
        // Correctly scaled for dpr, just having different aspect ratio
        return displayDevicePixelRatio;
    }
    qreal scale = 0.5 * (qreal(actualSize.width()) / qreal(targetSize.width()) +
                         qreal(actualSize.height()) / qreal(targetSize.height()));
    qreal dpr = qMax(qreal(1.0), displayDevicePixelRatio * scale);
    return qRound(dpr * 100) / 100.0;
}
#endif  // !defined(QT_NO_ICON)
//  -----------------------------------------------------------------------

//  QIconPrivate::QIconPrivate(QIconEngine *e)
extern "C" Q_DECL_EXPORT
QIconPrivate *ritual_ZN12QIconPrivateC1EP11QIconEngine(QIconEngine *e) {
  return new QIconPrivate(e);
}

//  QIconPrivate::~QIconPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIconPrivateD1Ev(QIconPrivate *self) {
  delete self;
}

//  QIconPrivate *QIconPrivate::get(QIcon *icon)
extern "C" Q_DECL_EXPORT
QIconPrivate *ritual_ZN12QIconPrivate3getEP5QIcon(QIcon *icon) {
  return QIconPrivate::get(icon);
}

//  const QIconPrivate *QIconPrivate::get(const QIcon *icon)
extern "C" Q_DECL_EXPORT
const QIconPrivate *ritual_ZN12QIconPrivate3getEPK5QIcon(const QIcon *icon) {
  return QIconPrivate::get(icon);
}

#if !defined(QT_NO_ICON)
//  qreal QIconPrivate::pixmapDevicePixelRatio(qreal displayDevicePixelRatio,
//      const QSize &requestedSize, const QSize &actualSize)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN12QIconPrivate22pixmapDevicePixelRatioEdRK5QSizeS2_(
    qreal displayDevicePixelRatio,
    const QSize *requestedSize,
    const QSize *actualSize) {
  return QIconPrivate::pixmapDevicePixelRatio(
      displayDevicePixelRatio,
      *requestedSize,
      *actualSize);
}
#endif  // !defined(QT_NO_ICON)

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)
#include <QtCore/qatomic.h>

//  QIconPrivate::QIconPrivate(const QIconPrivate &other)
extern "C" Q_DECL_EXPORT
QIconPrivate *ritual_ZN12QIconPrivateC1ERKS_(const QIconPrivate *other) {
  return new QIconPrivate(*other);
}

//  reads the data member QIconEngine * QIconPrivate::engine
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_get_12QIconPrivate6engine(QIconPrivate *self) {
  return self->engine;
}

//  writes the data member QIconEngine * QIconPrivate::engine
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconPrivate6engine(
    QIconPrivate *self,
    QIconEngine *value) {
  self->engine = value;
}

//  reads the data member QAtomicInt QIconPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_12QIconPrivate3ref(QIconPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QIconPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconPrivate3ref(
    QIconPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member int QIconPrivate::serialNum
extern "C" Q_DECL_EXPORT
int ritual_get_12QIconPrivate9serialNum(QIconPrivate *self) {
  return self->serialNum;
}

//  writes the data member int QIconPrivate::serialNum
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconPrivate9serialNum(QIconPrivate *self, int value) {
  self->serialNum = value;
}

//  reads the data member int QIconPrivate::detach_no
extern "C" Q_DECL_EXPORT
int ritual_get_12QIconPrivate9detach_no(QIconPrivate *self) {
  return self->detach_no;
}

//  writes the data member int QIconPrivate::detach_no
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconPrivate9detach_no(QIconPrivate *self, int value) {
  self->detach_no = value;
}

//  reads the data member bool QIconPrivate::is_mask
extern "C" Q_DECL_EXPORT
bool ritual_get_12QIconPrivate7is_mask(QIconPrivate *self) {
  return self->is_mask;
}

//  writes the data member bool QIconPrivate::is_mask
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconPrivate7is_mask(QIconPrivate *self, bool value) {
  self->is_mask = value;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_ICON)

//  the QMetaType of QIconPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIconPrivate() {
  return new QMetaType(QMetaType::fromType<QIconPrivate>());
}

#endif  // !defined(QT_NO_ICON)
