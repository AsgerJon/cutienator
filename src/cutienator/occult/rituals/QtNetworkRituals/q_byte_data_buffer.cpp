//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qbytedatabuffer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qbytedatabuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>

//  void QByteDataBuffer::popFront(QByteArray &ba, qint64 n)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer8popFrontER10QByteArrayx(
    QByteArray *ba,
    qint64 n) {
  QByteDataBuffer::popFront(*ba, n);
}

//  void QByteDataBuffer::squeezeFirst()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer12squeezeFirstEv(QByteDataBuffer *self) {
  self->squeezeFirst();
}

//  void QByteDataBuffer::append(const QByteDataBuffer &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer6appendERKS_(
    QByteDataBuffer *self,
    const QByteDataBuffer *other) {
  self->append(*other);
}

//  void QByteDataBuffer::append(QByteDataBuffer &&other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer6appendEOS_(
    QByteDataBuffer *self,
    QByteDataBuffer *other) {
  self->append(std::move(*other));
}

//  void QByteDataBuffer::append(const QByteArray &bd)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer6appendERK10QByteArray(
    QByteDataBuffer *self,
    const QByteArray *bd) {
  self->append(*bd);
}

//  void QByteDataBuffer::append(QByteArray &&bd)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer6appendEO10QByteArray(
    QByteDataBuffer *self,
    QByteArray *bd) {
  self->append(std::move(*bd));
}

//  void QByteDataBuffer::prepend(const QByteArray &bd)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer7prependERK10QByteArray(
    QByteDataBuffer *self,
    const QByteArray *bd) {
  self->prepend(*bd);
}

//  void QByteDataBuffer::prepend(QByteArray &&bd)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer7prependEO10QByteArray(
    QByteDataBuffer *self,
    QByteArray *bd) {
  self->prepend(std::move(*bd));
}

//  QByteArray QByteDataBuffer::read()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QByteDataBuffer4readEv(QByteDataBuffer *self) {
  return new QByteArray(self->read());
}

//  QByteArray QByteDataBuffer::readAll()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QByteDataBuffer7readAllEv(QByteDataBuffer *self) {
  return new QByteArray(self->readAll());
}

//  QByteArray QByteDataBuffer::read(qint64 amount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QByteDataBuffer4readEx(
    QByteDataBuffer *self,
    qint64 amount) {
  return new QByteArray(self->read(amount));
}

//  qint64 QByteDataBuffer::read(char *dst, qint64 amount)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN15QByteDataBuffer4readEPcx(
    QByteDataBuffer *self,
    char *dst,
    qint64 amount) {
  return self->read(dst, amount);
}

//  QByteArrayView QByteDataBuffer::readPointer() const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK15QByteDataBuffer11readPointerEv(
    const QByteDataBuffer *self) {
  return new QByteArrayView(self->readPointer());
}

//  void QByteDataBuffer::advanceReadPointer(qint64 distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer18advanceReadPointerEx(
    QByteDataBuffer *self,
    qint64 distance) {
  self->advanceReadPointer(distance);
}

//  char QByteDataBuffer::getChar()
extern "C" Q_DECL_EXPORT
char ritual_ZN15QByteDataBuffer7getCharEv(QByteDataBuffer *self) {
  return self->getChar();
}

//  void QByteDataBuffer::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBuffer5clearEv(QByteDataBuffer *self) {
  self->clear();
}

//  qint64 QByteDataBuffer::byteAmount() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK15QByteDataBuffer10byteAmountEv(
    const QByteDataBuffer *self) {
  return self->byteAmount();
}

//  qsizetype QByteDataBuffer::bufferCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QByteDataBuffer11bufferCountEv(
    const QByteDataBuffer *self) {
  return self->bufferCount();
}

//  bool QByteDataBuffer::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QByteDataBuffer7isEmptyEv(const QByteDataBuffer *self) {
  return self->isEmpty();
}

//  qint64 QByteDataBuffer::sizeNextBlock() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK15QByteDataBuffer13sizeNextBlockEv(
    const QByteDataBuffer *self) {
  return self->sizeNextBlock();
}

//  QByteArray &QByteDataBuffer::operator[](qsizetype i)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QByteDataBufferixEx(
    QByteDataBuffer *self,
    qsizetype i) {
  return &(self->operator[](i));
}

//  bool QByteDataBuffer::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QByteDataBuffer11canReadLineEv(
    const QByteDataBuffer *self) {
  return self->canReadLine();
}

//  const QByteArray &QByteDataBuffer::last() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QByteDataBuffer4lastEv(const QByteDataBuffer *self) {
  return new QByteArray(self->last());
}

//  QByteDataBuffer::~QByteDataBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QByteDataBufferD1Ev(QByteDataBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QByteDataBuffer::QByteDataBuffer()
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_ZN15QByteDataBufferC1Ev() {
  return new QByteDataBuffer();
}

//  QByteDataBuffer::QByteDataBuffer(const QByteDataBuffer &other)
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_ZN15QByteDataBufferC1ERKS_(
    const QByteDataBuffer *other) {
  return new QByteDataBuffer(*other);
}

//  reads the data member QList<QByteArray> QByteDataBuffer::buffers
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_15QByteDataBuffer7buffers(
    QByteDataBuffer *self) {
  return &self->buffers;
}

//  writes the data member QList<QByteArray> QByteDataBuffer::buffers
extern "C" Q_DECL_EXPORT
void ritual_set_15QByteDataBuffer7buffers(
    QByteDataBuffer *self,
    const QList<QByteArray> *value) {
  self->buffers = *value;
}

//  reads the data member qint64 QByteDataBuffer::bufferCompleteSize
extern "C" Q_DECL_EXPORT
qint64 ritual_get_15QByteDataBuffer18bufferCompleteSize(
    QByteDataBuffer *self) {
  return self->bufferCompleteSize;
}

//  writes the data member qint64 QByteDataBuffer::bufferCompleteSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QByteDataBuffer18bufferCompleteSize(
    QByteDataBuffer *self,
    qint64 value) {
  self->bufferCompleteSize = value;
}

//  reads the data member qint64 QByteDataBuffer::firstPos
extern "C" Q_DECL_EXPORT
qint64 ritual_get_15QByteDataBuffer8firstPos(QByteDataBuffer *self) {
  return self->firstPos;
}

//  writes the data member qint64 QByteDataBuffer::firstPos
extern "C" Q_DECL_EXPORT
void ritual_set_15QByteDataBuffer8firstPos(
    QByteDataBuffer *self,
    qint64 value) {
  self->firstPos = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QByteDataBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QByteDataBuffer() {
  return new QMetaType(QMetaType::fromType<QByteDataBuffer>());
}
