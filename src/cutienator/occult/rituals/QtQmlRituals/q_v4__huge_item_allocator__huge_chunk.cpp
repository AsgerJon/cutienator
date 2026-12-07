//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::HugeItemAllocator::HugeChunk::~HugeChunk()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV417HugeItemAllocator9HugeChunkD1Ev(
    QV4::HugeItemAllocator::HugeChunk *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::HugeItemAllocator::HugeChunk::HugeChunk()
extern "C" Q_DECL_EXPORT
QV4::HugeItemAllocator::HugeChunk *ritual_ZN3QV417HugeItemAllocator9HugeChunkC1Ev() {
  return new QV4::HugeItemAllocator::HugeChunk();
}

//  QV4::HugeItemAllocator::HugeChunk::HugeChunk(const
//      QV4::HugeItemAllocator::HugeChunk &other)
extern "C" Q_DECL_EXPORT
QV4::HugeItemAllocator::HugeChunk *ritual_ZN3QV417HugeItemAllocator9HugeChunkC1ERKS1_(
    const QV4::HugeItemAllocator::HugeChunk *other) {
  return new QV4::HugeItemAllocator::HugeChunk(*other);
}

//  reads the data member Chunk * QV4::HugeItemAllocator::HugeChunk::chunk
extern "C" Q_DECL_EXPORT
QV4::Chunk *ritual_get_3QV417HugeItemAllocator9HugeChunk5chunk(
    QV4::HugeItemAllocator::HugeChunk *self) {
  return self->chunk;
}

//  writes the data member Chunk * QV4::HugeItemAllocator::HugeChunk::chunk
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417HugeItemAllocator9HugeChunk5chunk(
    QV4::HugeItemAllocator::HugeChunk *self,
    QV4::Chunk *value) {
  self->chunk = value;
}

//  reads the data member size_t QV4::HugeItemAllocator::HugeChunk::size
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV417HugeItemAllocator9HugeChunk4size(
    QV4::HugeItemAllocator::HugeChunk *self) {
  return self->size;
}

//  writes the data member size_t QV4::HugeItemAllocator::HugeChunk::size
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417HugeItemAllocator9HugeChunk4size(
    QV4::HugeItemAllocator::HugeChunk *self,
    size_t value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::HugeItemAllocator::HugeChunk, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_HugeItemAllocator_HugeChunk() {
  return new QMetaType(QMetaType::fromType<QV4::HugeItemAllocator::HugeChunk>());
}
