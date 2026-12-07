//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qringbuffer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qringbuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qringbuffer_p.h>
#include <type_traits>
#include <string.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/tools/qringbuffer.cpp, line 18, as _ZN10QRingChunk8allocateEx
inline void QRingChunk::allocate(qsizetype alloc)
{
    Q_ASSERT(alloc > 0 && size() == 0);

    if (chunk.size() < alloc || isShared())
        chunk = QByteArray(alloc, Qt::Uninitialized);
}
//  -----------------------------------------------------------------------

//  QRingChunk::QRingChunk()
extern "C" Q_DECL_EXPORT
QRingChunk *ritual_ZN10QRingChunkC1Ev() {
  return new QRingChunk();
}

//  QRingChunk::QRingChunk(qsizetype alloc)
extern "C" Q_DECL_EXPORT
QRingChunk *ritual_ZN10QRingChunkC1Ex(qsizetype alloc) {
  return new QRingChunk(alloc);
}

//  QRingChunk::QRingChunk(const QByteArray &qba)
extern "C" Q_DECL_EXPORT
QRingChunk *ritual_ZN10QRingChunkC1ERK10QByteArray(const QByteArray *qba) {
  return new QRingChunk(*qba);
}

//  QRingChunk::QRingChunk(QByteArray &&qba)
extern "C" Q_DECL_EXPORT
QRingChunk *ritual_ZN10QRingChunkC1EO10QByteArray(QByteArray *qba) {
  return new QRingChunk(std::move(*qba));
}

//  void QRingChunk::swap(QRingChunk &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk4swapERS_(QRingChunk *self, QRingChunk *other) {
  self->swap(*other);
}

//  void QRingChunk::allocate(qsizetype alloc)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk8allocateEx(QRingChunk *self, qsizetype alloc) {
  self->allocate(alloc);
}

//  bool QRingChunk::isShared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRingChunk8isSharedEv(const QRingChunk *self) {
  return self->isShared();
}

//  void QRingChunk::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk6detachEv(QRingChunk *self) {
  self->detach();
}

//  qsizetype QRingChunk::head() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QRingChunk4headEv(const QRingChunk *self) {
  return self->head();
}

//  qsizetype QRingChunk::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QRingChunk4sizeEv(const QRingChunk *self) {
  return self->size();
}

//  qsizetype QRingChunk::capacity() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QRingChunk8capacityEv(const QRingChunk *self) {
  return self->capacity();
}

//  qsizetype QRingChunk::available() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QRingChunk9availableEv(const QRingChunk *self) {
  return self->available();
}

//  const char *QRingChunk::data() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK10QRingChunk4dataEv(const QRingChunk *self) {
  return self->data();
}

//  char *QRingChunk::data()
extern "C" Q_DECL_EXPORT
char *ritual_ZN10QRingChunk4dataEv(QRingChunk *self) {
  return self->data();
}

//  void QRingChunk::advance(qsizetype offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk7advanceEx(QRingChunk *self, qsizetype offset) {
  self->advance(offset);
}

//  void QRingChunk::grow(qsizetype offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk4growEx(QRingChunk *self, qsizetype offset) {
  self->grow(offset);
}

//  void QRingChunk::assign(const QByteArray &qba)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk6assignERK10QByteArray(
    QRingChunk *self,
    const QByteArray *qba) {
  self->assign(*qba);
}

//  void QRingChunk::assign(QByteArray &&qba)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk6assignEO10QByteArray(
    QRingChunk *self,
    QByteArray *qba) {
  self->assign(std::move(*qba));
}

//  void QRingChunk::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk5resetEv(QRingChunk *self) {
  self->reset();
}

//  void QRingChunk::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunk5clearEv(QRingChunk *self) {
  self->clear();
}

//  QRingChunk::~QRingChunk()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRingChunkD1Ev(QRingChunk *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QRingChunk::QRingChunk(const QRingChunk &other)
extern "C" Q_DECL_EXPORT
QRingChunk *ritual_ZN10QRingChunkC1ERKS_(const QRingChunk *other) {
  return new QRingChunk(*other);
}

//  reads the data member QByteArray QRingChunk::chunk
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10QRingChunk5chunk(QRingChunk *self) {
  return &self->chunk;
}

//  writes the data member QByteArray QRingChunk::chunk
extern "C" Q_DECL_EXPORT
void ritual_set_10QRingChunk5chunk(
    QRingChunk *self,
    const QByteArray *value) {
  self->chunk = *value;
}

//  reads the data member qsizetype QRingChunk::headOffset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_10QRingChunk10headOffset(QRingChunk *self) {
  return self->headOffset;
}

//  writes the data member qsizetype QRingChunk::headOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10QRingChunk10headOffset(QRingChunk *self, qsizetype value) {
  self->headOffset = value;
}

//  reads the data member qsizetype QRingChunk::tailOffset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_10QRingChunk10tailOffset(QRingChunk *self) {
  return self->tailOffset;
}

//  writes the data member qsizetype QRingChunk::tailOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10QRingChunk10tailOffset(QRingChunk *self, qsizetype value) {
  self->tailOffset = value;
}

//  QList<QRingChunk>::QList()
extern "C" Q_DECL_EXPORT
QList<QRingChunk> *ritual_list_make_QRingChunk() {
  return new QList<QRingChunk>();
}

//  void QList<QRingChunk>::append(const QRingChunk &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRingChunk(
    QList<QRingChunk> *self,
    const QRingChunk *element) {
  self->append(*element);
}

//  qsizetype QList<QRingChunk>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRingChunk(const QList<QRingChunk> *self) {
  return self->size();
}

//  const QRingChunk &QList<QRingChunk>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRingChunk *ritual_list_at_QRingChunk(
    const QList<QRingChunk> *self,
    long long index) {
  return new QRingChunk(self->at(index));
}

//  QList<QRingChunk>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRingChunk(QList<QRingChunk> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRingChunk, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRingChunk() {
  return new QMetaType(QMetaType::fromType<QRingChunk>());
}

//  the QMetaType of QList<QRingChunk>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRingChunk() {
  return new QMetaType(QMetaType::fromType<QList<QRingChunk>>());
}

//  the QMetaSequence of QList<QRingChunk>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRingChunk() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRingChunk>>());
}
