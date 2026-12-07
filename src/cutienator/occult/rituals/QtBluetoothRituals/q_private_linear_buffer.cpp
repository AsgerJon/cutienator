//  Written by hand on 2026-11-25 from
//  QtBluetooth/6.12.0/QtBluetooth/private/qprivatelinearbuffer_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt's library offers nothing of this class by name: only its inline
//  functions are called. The header leaves the buffer size to the file
//  that includes it, as Qt's own sockets do, so it is given here the
//  16384 they give it.
//  Not written: the constructor and the private makeSpace.
//  The class header stands under '#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER',
//  so it stays with this file and the define before it, out of the part's
//  shared header.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtCore/qbytearray.h>
#include <algorithm>
#include <cstring>
#ifndef QPRIVATELINEARBUFFER_BUFFERSIZE
#define QPRIVATELINEARBUFFER_BUFFERSIZE Q_INT64_C(16384)
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qprivatelinearbuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPrivateLinearBuffer::~QPrivateLinearBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBufferD1Ev(
    QPrivateLinearBuffer *self) {
  delete self;
}

//  void QPrivateLinearBuffer::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBuffer5clearEv(
    QPrivateLinearBuffer *self) {
  self->clear();
}

//  qsizetype QPrivateLinearBuffer::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK20QPrivateLinearBuffer4sizeEv(
    const QPrivateLinearBuffer *self) {
  return self->size();
}

//  bool QPrivateLinearBuffer::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPrivateLinearBuffer7isEmptyEv(
    const QPrivateLinearBuffer *self) {
  return self->isEmpty();
}

//  void QPrivateLinearBuffer::skip(qsizetype n)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBuffer4skipEx(
    QPrivateLinearBuffer *self,
    qsizetype n) {
  self->skip(n);
}

//  int QPrivateLinearBuffer::getChar()
extern "C" Q_DECL_EXPORT
int ritual_ZN20QPrivateLinearBuffer7getCharEv(
    QPrivateLinearBuffer *self) {
  return self->getChar();
}

//  qsizetype QPrivateLinearBuffer::read(char *target, qsizetype size)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN20QPrivateLinearBuffer4readEPcx(
    QPrivateLinearBuffer *self,
    char *target,
    qsizetype size) {
  return self->read(target, size);
}

//  char *QPrivateLinearBuffer::reserve(qsizetype size)
extern "C" Q_DECL_EXPORT
char *ritual_ZN20QPrivateLinearBuffer7reserveEx(
    QPrivateLinearBuffer *self,
    qsizetype size) {
  return self->reserve(size);
}

//  void QPrivateLinearBuffer::chop(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBuffer4chopEx(
    QPrivateLinearBuffer *self,
    qsizetype size) {
  self->chop(size);
}

//  QByteArray QPrivateLinearBuffer::readAll()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN20QPrivateLinearBuffer7readAllEv(
    QPrivateLinearBuffer *self) {
  return new QByteArray(self->readAll());
}

//  qsizetype QPrivateLinearBuffer::readLine(char *target, qsizetype size)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN20QPrivateLinearBuffer8readLineEPcx(
    QPrivateLinearBuffer *self,
    char *target,
    qsizetype size) {
  return self->readLine(target, size);
}

//  bool QPrivateLinearBuffer::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPrivateLinearBuffer11canReadLineEv(
    const QPrivateLinearBuffer *self) {
  return self->canReadLine();
}

//  void QPrivateLinearBuffer::ungetChar(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBuffer9ungetCharEc(
    QPrivateLinearBuffer *self,
    char c) {
  self->ungetChar(c);
}

//  void QPrivateLinearBuffer::ungetBlock(const char *block, qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBuffer10ungetBlockEPKcx(
    QPrivateLinearBuffer *self,
    const char *block,
    qsizetype size) {
  self->ungetBlock(block, size);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  QPrivateLinearBuffer::QPrivateLinearBuffer()
extern "C" Q_DECL_EXPORT
QPrivateLinearBuffer *ritual_ZN20QPrivateLinearBufferC1Ev() {
  return new QPrivateLinearBuffer();
}

//  reads the data member qsizetype QPrivateLinearBuffer::len
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QPrivateLinearBuffer3len(QPrivateLinearBuffer *self) {
  return self->len;
}

//  writes the data member qsizetype QPrivateLinearBuffer::len
extern "C" Q_DECL_EXPORT
void ritual_set_20QPrivateLinearBuffer3len(
    QPrivateLinearBuffer *self,
    qsizetype value) {
  self->len = value;
}

//  reads the data member size_t QPrivateLinearBuffer::capacity
extern "C" Q_DECL_EXPORT
size_t ritual_get_20QPrivateLinearBuffer8capacity(
    QPrivateLinearBuffer *self) {
  return self->capacity;
}

//  writes the data member size_t QPrivateLinearBuffer::capacity
extern "C" Q_DECL_EXPORT
void ritual_set_20QPrivateLinearBuffer8capacity(
    QPrivateLinearBuffer *self,
    size_t value) {
  self->capacity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QPrivateLinearBuffer::makeSpace(size_t required, FreeSpacePos where)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPrivateLinearBuffer9makeSpaceEmNS_12FreeSpacePosE(
    QPrivateLinearBuffer *self,
    size_t required,
    QPrivateLinearBuffer::FreeSpacePos where) {
  self->makeSpace(required, where);
}

//  reads the data member char * QPrivateLinearBuffer::first
extern "C" Q_DECL_EXPORT
char *ritual_get_20QPrivateLinearBuffer5first(QPrivateLinearBuffer *self) {
  return self->first;
}

//  writes the data member char * QPrivateLinearBuffer::first
extern "C" Q_DECL_EXPORT
void ritual_set_20QPrivateLinearBuffer5first(
    QPrivateLinearBuffer *self,
    char *value) {
  self->first = value;
}

//  reads the data member char * QPrivateLinearBuffer::buf
extern "C" Q_DECL_EXPORT
char *ritual_get_20QPrivateLinearBuffer3buf(QPrivateLinearBuffer *self) {
  return self->buf;
}

//  writes the data member char * QPrivateLinearBuffer::buf
extern "C" Q_DECL_EXPORT
void ritual_set_20QPrivateLinearBuffer3buf(
    QPrivateLinearBuffer *self,
    char *value) {
  self->buf = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPrivateLinearBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPrivateLinearBuffer() {
  return new QMetaType(QMetaType::fromType<QPrivateLinearBuffer>());
}
