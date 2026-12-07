//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrandom.h, Qt 6.12.0. Edited by hand on 2026-11-25, mended on
//  2026-11-26: added by hand, instances of templates of the class: 2. Kept
//  as it is when the generator runs again.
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

//  from src/corelib/global/qrandom.cpp, line 1207, as _ZN16QRandomGeneratorC1ENS_6SystemE
inline QRandomGenerator::QRandomGenerator(System)
    : type(SystemRNG)
{
    // don't touch storage
}
//  -----------------------------------------------------------------------

//  QRandomGenerator::QRandomGenerator(quint32 seedValue)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratorC1Ej(quint32 seedValue) {
  return new QRandomGenerator(seedValue);
}

//  QRandomGenerator::QRandomGenerator(const quint32 *seedBuffer, qsizetype
//      len)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratorC1EPKjx(
    const quint32 *seedBuffer,
    qsizetype len) {
  return new QRandomGenerator(seedBuffer, len);
}

//  QRandomGenerator::QRandomGenerator(std::seed_seq &sseq)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratorC1ERSt8seed_seq(
    std::seed_seq *sseq) {
  return new QRandomGenerator(*sseq);
}

//  QRandomGenerator::QRandomGenerator(const quint32 *begin, const quint32
//      *end)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratorC1EPKjS1_(
    const quint32 *begin,
    const quint32 *end) {
  return new QRandomGenerator(begin, end);
}

//  QRandomGenerator::QRandomGenerator(const QRandomGenerator &other)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratorC1ERKS_(
    const QRandomGenerator *other) {
  return new QRandomGenerator(*other);
}

//  QRandomGenerator &QRandomGenerator::operator=(const QRandomGenerator
//      &other)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratoraSERKS_(
    QRandomGenerator *self,
    const QRandomGenerator *other) {
  return &(self->operator=(*other));
}

//  QRandomGenerator::~QRandomGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGeneratorD1Ev(QRandomGenerator *self) {
  delete self;
}

//  bool operator==(const QRandomGenerator &rng1, const QRandomGenerator
//      &rng2)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK16QRandomGeneratorS1_(
    const QRandomGenerator *rng1,
    const QRandomGenerator *rng2) {
  return operator==(*rng1, *rng2);
}

//  bool operator!=(const QRandomGenerator &rng1, const QRandomGenerator
//      &rng2)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK16QRandomGeneratorS1_(
    const QRandomGenerator *rng1,
    const QRandomGenerator *rng2) {
  return operator!=(*rng1, *rng2);
}

//  quint32 QRandomGenerator::generate()
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN16QRandomGenerator8generateEv(QRandomGenerator *self) {
  return self->generate();
}

//  quint64 QRandomGenerator::generate64()
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN16QRandomGenerator10generate64Ev(QRandomGenerator *self) {
  return self->generate64();
}

//  double QRandomGenerator::generateDouble()
extern "C" Q_DECL_EXPORT
double ritual_ZN16QRandomGenerator14generateDoubleEv(
    QRandomGenerator *self) {
  return self->generateDouble();
}

//  double QRandomGenerator::bounded(double highest)
extern "C" Q_DECL_EXPORT
double ritual_ZN16QRandomGenerator7boundedEd(
    QRandomGenerator *self,
    double highest) {
  return self->bounded(highest);
}

//  quint32 QRandomGenerator::bounded(quint32 highest)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN16QRandomGenerator7boundedEj(
    QRandomGenerator *self,
    quint32 highest) {
  return self->bounded(highest);
}

//  quint32 QRandomGenerator::bounded(quint32 lowest, quint32 highest)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN16QRandomGenerator7boundedEjj(
    QRandomGenerator *self,
    quint32 lowest,
    quint32 highest) {
  return self->bounded(lowest, highest);
}

//  int QRandomGenerator::bounded(int highest)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QRandomGenerator7boundedEi(
    QRandomGenerator *self,
    int highest) {
  return self->bounded(highest);
}

//  int QRandomGenerator::bounded(int lowest, int highest)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QRandomGenerator7boundedEii(
    QRandomGenerator *self,
    int lowest,
    int highest) {
  return self->bounded(lowest, highest);
}

//  quint64 QRandomGenerator::bounded(quint64 highest)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN16QRandomGenerator7boundedEy(
    QRandomGenerator *self,
    quint64 highest) {
  return self->bounded(highest);
}

//  quint64 QRandomGenerator::bounded(quint64 lowest, quint64 highest)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN16QRandomGenerator7boundedEyy(
    QRandomGenerator *self,
    quint64 lowest,
    quint64 highest) {
  return self->bounded(lowest, highest);
}

//  qint64 QRandomGenerator::bounded(qint64 highest)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QRandomGenerator7boundedEx(
    QRandomGenerator *self,
    qint64 highest) {
  return self->bounded(highest);
}

//  qint64 QRandomGenerator::bounded(qint64 lowest, qint64 highest)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QRandomGenerator7boundedExx(
    QRandomGenerator *self,
    qint64 lowest,
    qint64 highest) {
  return self->bounded(lowest, highest);
}

//  qint64 QRandomGenerator::bounded(int lowest, qint64 highest)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QRandomGenerator7boundedEix(
    QRandomGenerator *self,
    int lowest,
    qint64 highest) {
  return self->bounded(lowest, highest);
}

//  qint64 QRandomGenerator::bounded(qint64 lowest, int highest)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QRandomGenerator7boundedExi(
    QRandomGenerator *self,
    qint64 lowest,
    int highest) {
  return self->bounded(lowest, highest);
}

//  quint64 QRandomGenerator::bounded(unsigned int lowest, quint64 highest)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN16QRandomGenerator7boundedEjy(
    QRandomGenerator *self,
    unsigned int lowest,
    quint64 highest) {
  return self->bounded(lowest, highest);
}

//  quint64 QRandomGenerator::bounded(quint64 lowest, unsigned int highest)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN16QRandomGenerator7boundedEyj(
    QRandomGenerator *self,
    quint64 lowest,
    unsigned int highest) {
  return self->bounded(lowest, highest);
}

//  void QRandomGenerator::generate(quint32 *begin, quint32 *end)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator8generateEPjS0_(
    QRandomGenerator *self,
    quint32 *begin,
    quint32 *end) {
  self->generate(begin, end);
}

//  result_type QRandomGenerator::operator()()
extern "C" Q_DECL_EXPORT
QRandomGenerator::result_type ritual_ZN16QRandomGeneratorclEv(
    QRandomGenerator *self) {
  return self->operator()();
}

//  void QRandomGenerator::seed(quint32 s)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator4seedEj(QRandomGenerator *self, quint32 s) {
  self->seed(s);
}

//  void QRandomGenerator::seed(std::seed_seq &sseq)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator4seedERSt8seed_seq(
    QRandomGenerator *self,
    std::seed_seq *sseq) {
  self->seed(*sseq);
}

//  void QRandomGenerator::discard(unsigned long long z)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator7discardEy(
    QRandomGenerator *self,
    unsigned long long z) {
  self->discard(z);
}

//  result_type QRandomGenerator::min()
extern "C" Q_DECL_EXPORT
QRandomGenerator::result_type ritual_ZN16QRandomGenerator3minEv() {
  return QRandomGenerator::min();
}

//  result_type QRandomGenerator::max()
extern "C" Q_DECL_EXPORT
QRandomGenerator::result_type ritual_ZN16QRandomGenerator3maxEv() {
  return QRandomGenerator::max();
}

//  QRandomGenerator *QRandomGenerator::system()
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGenerator6systemEv() {
  return QRandomGenerator::system();
}

//  QRandomGenerator *QRandomGenerator::global()
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGenerator6globalEv() {
  return QRandomGenerator::global();
}

//  QRandomGenerator QRandomGenerator::securelySeeded()
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGenerator14securelySeededEv() {
  return new QRandomGenerator(QRandomGenerator::securelySeeded());
}

//  QRandomGenerator::QRandomGenerator(System a0)
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZN16QRandomGeneratorC1ENS_6SystemE(
    QRandomGenerator::System a0) {
  return new QRandomGenerator(a0);
}

//  quint64 QRandomGenerator::_fillRange(void *buffer, qptrdiff count)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN16QRandomGenerator10_fillRangeEPvx(
    QRandomGenerator *self,
    void *buffer,
    qptrdiff count) {
  return self->_fillRange(buffer, count);
}

//  void QRandomGenerator::fillRange<quint32>(quint32 *buffer, qsizetype
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator9fillRangeIjLb1EEvPT_l(
    QRandomGenerator *self,
    unsigned int *buffer,
    long long count) {
  self->fillRange<quint32>(buffer, count);
}

//  void QRandomGenerator::fillRange<quint64>(quint64 *buffer, qsizetype
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator9fillRangeIyLb1EEvPT_l(
    QRandomGenerator *self,
    unsigned long long *buffer,
    long long count) {
  self->fillRange<quint64>(buffer, count);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint QRandomGenerator::type
extern "C" Q_DECL_EXPORT
uint ritual_get_16QRandomGenerator4type(QRandomGenerator *self) {
  return self->type;
}

//  writes the data member uint QRandomGenerator::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QRandomGenerator4type(QRandomGenerator *self, uint value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member Storage QRandomGenerator::storage
extern "C" Q_DECL_EXPORT
QRandomGenerator::Storage *ritual_get_16QRandomGenerator7storage(
    QRandomGenerator *self) {
  return &self->storage;
}

//  writes the data member Storage QRandomGenerator::storage
extern "C" Q_DECL_EXPORT
void ritual_set_16QRandomGenerator7storage(
    QRandomGenerator *self,
    const QRandomGenerator::Storage *value) {
  self->storage = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRandomGenerator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRandomGenerator() {
  return new QMetaType(QMetaType::fromType<QRandomGenerator>());
}
