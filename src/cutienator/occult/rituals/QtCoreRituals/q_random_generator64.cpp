//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrandom.h, Qt 6.12.0. Changes made here are lost.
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

//  from src/corelib/global/qrandom.cpp, line 1207, as _ZN16QRandomGeneratorC2ENS_6SystemE
inline QRandomGenerator::QRandomGenerator(System)
    : type(SystemRNG)
{
    // don't touch storage
}

//  from src/corelib/global/qrandom.cpp, line 1161, as _ZN16QRandomGenerator7StorageC1Ev
inline constexpr QRandomGenerator::Storage::Storage()
    : dummy(0)
{
    // nothing
}

//  from src/corelib/global/qrandom.cpp, line 1167, as _ZN18QRandomGenerator64C1EN16QRandomGenerator6SystemE
inline QRandomGenerator64::QRandomGenerator64(System s)
    : QRandomGenerator(s)
{
}
//  -----------------------------------------------------------------------

//  quint64 QRandomGenerator64::generate()
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN18QRandomGenerator648generateEv(QRandomGenerator64 *self) {
  return self->generate();
}

//  result_type QRandomGenerator64::operator()()
extern "C" Q_DECL_EXPORT
QRandomGenerator64::result_type ritual_ZN18QRandomGenerator64clEv(
    QRandomGenerator64 *self) {
  return self->operator()();
}

#if !defined(Q_QDOC)
//  QRandomGenerator64::QRandomGenerator64(quint32 seedValue)
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator64C1Ej(quint32 seedValue) {
  return new QRandomGenerator64(seedValue);
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64::QRandomGenerator64(const quint32 *seedBuffer,
//      qsizetype len)
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator64C1EPKjx(
    const quint32 *seedBuffer,
    qsizetype len) {
  return new QRandomGenerator64(seedBuffer, len);
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64::QRandomGenerator64(std::seed_seq &sseq)
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator64C1ERSt8seed_seq(
    std::seed_seq *sseq) {
  return new QRandomGenerator64(*sseq);
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64::QRandomGenerator64(const quint32 *begin, const
//      quint32 *end)
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator64C1EPKjS1_(
    const quint32 *begin,
    const quint32 *end) {
  return new QRandomGenerator64(begin, end);
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64::QRandomGenerator64(const QRandomGenerator &other)
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator64C1ERK16QRandomGenerator(
    const QRandomGenerator *other) {
  return new QRandomGenerator64(*other);
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  void QRandomGenerator64::discard(unsigned long long z)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRandomGenerator647discardEy(
    QRandomGenerator64 *self,
    unsigned long long z) {
  self->discard(z);
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  result_type QRandomGenerator64::min()
extern "C" Q_DECL_EXPORT
QRandomGenerator64::result_type ritual_ZN18QRandomGenerator643minEv() {
  return QRandomGenerator64::min();
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  result_type QRandomGenerator64::max()
extern "C" Q_DECL_EXPORT
QRandomGenerator64::result_type ritual_ZN18QRandomGenerator643maxEv() {
  return QRandomGenerator64::max();
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64 *QRandomGenerator64::system()
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator646systemEv() {
  return QRandomGenerator64::system();
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64 *QRandomGenerator64::global()
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator646globalEv() {
  return QRandomGenerator64::global();
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QRandomGenerator64 QRandomGenerator64::securelySeeded()
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator6414securelySeededEv() {
  return new QRandomGenerator64(QRandomGenerator64::securelySeeded());
}
#endif  // !defined(Q_QDOC)

//  QRandomGenerator64::~QRandomGenerator64()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRandomGenerator64D1Ev(QRandomGenerator64 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRandomGenerator64::QRandomGenerator64(const QRandomGenerator64 &other)
extern "C" Q_DECL_EXPORT
QRandomGenerator64 *ritual_ZN18QRandomGenerator64C1ERKS_(
    const QRandomGenerator64 *other) {
  return new QRandomGenerator64(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRandomGenerator64, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRandomGenerator64() {
  return new QMetaType(QMetaType::fromType<QRandomGenerator64>());
}
