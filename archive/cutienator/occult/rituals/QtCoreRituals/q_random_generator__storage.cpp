//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrandom.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qrandom.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrandom.h>
#include <QtCore/private/qrandom_p.h>
#include <QtCore/qendian.h>
#include <QtCore/qmutex.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qtcoreglobal.h> // for FEATURE macros
#include <errno.h>
#if QT_CONFIG(getauxval)
#  include <sys/auxv.h>
#endif
#if QT_CONFIG(getentropy) && __has_include(<sys/random.h>)
#  include <sys/random.h>
#elif !QT_CONFIG(getentropy) && (!defined(Q_OS_BSD4) || defined(__GLIBC__)) && !defined(Q_OS_WIN)
#  include <QtCore/qdeadlinetimer.h>
#  include <QtCore/qhashfunctions.h>
#  include <cstdio>
#  include <cstdlib>
#  include <mutex>
#endif
#ifdef Q_OS_UNIX
#  include <fcntl.h>
#  include <QtCore/private/qcore_unix_p.h>
#else
#  include <QtCore/qt_windows.h>
#endif
#include <assert.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/global/qrandom.cpp, line 1161, as _ZN16QRandomGenerator7StorageC1Ev
inline constexpr QRandomGenerator::Storage::Storage()
    : dummy(0)
{
    // nothing
}
//  -----------------------------------------------------------------------

//  RandomEngine &QRandomGenerator::Storage::engine()
extern "C" Q_DECL_EXPORT
QRandomGenerator::RandomEngine *ritual_ZN16QRandomGenerator7Storage6engineEv(
    QRandomGenerator::Storage *self) {
  return &(self->engine());
}

//  const RandomEngine &QRandomGenerator::Storage::engine() const
extern "C" Q_DECL_EXPORT
const QRandomGenerator::RandomEngine *ritual_ZNK16QRandomGenerator7Storage6engineEv(
    const QRandomGenerator::Storage *self) {
  return &(self->engine());
}

//  QRandomGenerator::Storage::Storage()
extern "C" Q_DECL_EXPORT
QRandomGenerator::Storage *ritual_ZN16QRandomGenerator7StorageC1Ev() {
  return new QRandomGenerator::Storage();
}

//  reads the data member uint QRandomGenerator::Storage::dummy
extern "C" Q_DECL_EXPORT
uint ritual_get_16QRandomGenerator7Storage5dummy(
    QRandomGenerator::Storage *self) {
  return self->dummy;
}

//  writes the data member uint QRandomGenerator::Storage::dummy
extern "C" Q_DECL_EXPORT
void ritual_set_16QRandomGenerator7Storage5dummy(
    QRandomGenerator::Storage *self,
    uint value) {
  self->dummy = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRandomGenerator::Storage::~Storage()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator7StorageD1Ev(
    QRandomGenerator::Storage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRandomGenerator::Storage, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRandomGenerator_Storage() {
  return new QMetaType(QMetaType::fromType<QRandomGenerator::Storage>());
}
