//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/hpacktable_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/hpacktable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/hpacktable_p.h>
#include <QtCore/qdebug.h>
#include <algorithm>
#include <cstddef>
#include <cstring>
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/access/http2/hpacktable.cpp, line 41, as local:hpacktable.cpp:compare
namespace HPack {
namespace {
inline int compare(const QByteArray &lhs, const QByteArray &rhs)
{
    if (const int minLen = std::min(lhs.size(), rhs.size())) {
        // We use memcmp, since strings in headers are allowed
        // to contain '\0'.
        const int cmp = std::memcmp(lhs.constData(), rhs.constData(), std::size_t(minLen));
        if (cmp)
            return cmp;
    }

    return lhs.size() - rhs.size();
}
}  // namespace
}  // namespace HPack

//  from src/network/access/http2/hpacktable.cpp, line 353, as _ZNK5HPack16FieldLookupTable12indexOfChunkEPKSt6vectorINS_11HeaderFieldESaIS2_EE
namespace HPack {
inline quint32 FieldLookupTable::indexOfChunk(const Chunk *chunk) const
{
    Q_ASSERT(chunk);

    for (size_type i = 0; i < chunks.size(); ++i) {
        if (chunks[i].get() == chunk)
            return quint32(i);
    }

    Q_UNREACHABLE_RETURN(0);
}
}  // namespace HPack

//  from src/network/access/http2/hpacktable.cpp, line 56, as _ZN5HPack16FieldLookupTable11SearchEntryC1Ev
namespace HPack {
inline FieldLookupTable::SearchEntry::SearchEntry()
    : field(),
      chunk(),
      offset(),
      table()
{
}
}  // namespace HPack

//  from src/network/access/http2/hpacktable.cpp, line 64, as _ZN5HPack16FieldLookupTable11SearchEntryC1EPKNS_11HeaderFieldEPKSt6vectorIS2_SaIS2_EEjPKS0_
namespace HPack {
inline FieldLookupTable::SearchEntry::SearchEntry(const HeaderField *f,
                                           const Chunk *c,
                                           quint32 o,
                                           const FieldLookupTable *t)
    : field(f),
      chunk(c),
      offset(o),
      table(t)
{
    Q_ASSERT(field);
}
}  // namespace HPack

//  from src/network/access/http2/hpacktable.cpp, line 76, as _ZNK5HPack16FieldLookupTable11SearchEntryltERKS1_
namespace HPack {
inline bool FieldLookupTable::SearchEntry::operator < (const SearchEntry &rhs)const
{
    Q_ASSERT(field);
    Q_ASSERT(rhs.field);

    int cmp = compare(field->name, rhs.field->name);
    if (cmp)
        return cmp < 0;

    cmp = compare(field->value, rhs.field->value);
    if (cmp)
        return cmp < 0;

    if (!chunk) // 'this' is not in the searchIndex.
        return rhs.chunk;

    if (!rhs.chunk) // not in the searchIndex.
        return false;

    Q_ASSERT(table);
    Q_ASSERT(rhs.table == table);

    const quint32 leftChunkIndex = table->indexOfChunk(chunk);
    const quint32 rightChunkIndex = rhs.table->indexOfChunk(rhs.chunk);

    // Later added - smaller is chunk index (since we push_front).
    if (leftChunkIndex != rightChunkIndex)
        return leftChunkIndex > rightChunkIndex;

    // Later added - smaller is offset.
    return offset > rhs.offset;
}
}  // namespace HPack
//  -----------------------------------------------------------------------

//  HPack::FieldLookupTable::SearchEntry::SearchEntry()
extern "C" Q_DECL_EXPORT
HPack::FieldLookupTable::SearchEntry *ritual_ZN5HPack16FieldLookupTable11SearchEntryC1Ev() {
  return new HPack::FieldLookupTable::SearchEntry();
}

//  HPack::FieldLookupTable::SearchEntry::SearchEntry(const HeaderField *f,
//      const Chunk *c, quint32 o, const FieldLookupTable *t)
extern "C" Q_DECL_EXPORT
HPack::FieldLookupTable::SearchEntry *ritual_ZN5HPack16FieldLookupTable11SearchEntryC1EPKNS_11HeaderFieldEPKSt6vectorIS2_SaIS2_EEjPKS0_(
    const HPack::HeaderField *f,
    const HPack::FieldLookupTable::Chunk *c,
    quint32 o,
    const HPack::FieldLookupTable *t) {
  return new HPack::FieldLookupTable::SearchEntry(f, c, o, t);
}

//  bool HPack::FieldLookupTable::SearchEntry::operator<(const SearchEntry
//      &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5HPack16FieldLookupTable11SearchEntryltERKS1_(
    const HPack::FieldLookupTable::SearchEntry *self,
    const HPack::FieldLookupTable::SearchEntry *rhs) {
  return self->operator<(*rhs);
}

//  reads the data member const HeaderField *
//      HPack::FieldLookupTable::SearchEntry::field
extern "C" Q_DECL_EXPORT
const HPack::HeaderField *ritual_get_5HPack16FieldLookupTable11SearchEntry5field(
    HPack::FieldLookupTable::SearchEntry *self) {
  return self->field;
}

//  writes the data member const HeaderField *
//      HPack::FieldLookupTable::SearchEntry::field
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack16FieldLookupTable11SearchEntry5field(
    HPack::FieldLookupTable::SearchEntry *self,
    const HPack::HeaderField *value) {
  self->field = value;
}

//  reads the data member const Chunk *
//      HPack::FieldLookupTable::SearchEntry::chunk
extern "C" Q_DECL_EXPORT
const HPack::FieldLookupTable::Chunk *ritual_get_5HPack16FieldLookupTable11SearchEntry5chunk(
    HPack::FieldLookupTable::SearchEntry *self) {
  return self->chunk;
}

//  writes the data member const Chunk *
//      HPack::FieldLookupTable::SearchEntry::chunk
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack16FieldLookupTable11SearchEntry5chunk(
    HPack::FieldLookupTable::SearchEntry *self,
    const HPack::FieldLookupTable::Chunk *value) {
  self->chunk = value;
}

//  reads the data member const quint32
//      HPack::FieldLookupTable::SearchEntry::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack16FieldLookupTable11SearchEntry6offset(
    HPack::FieldLookupTable::SearchEntry *self) {
  return self->offset;
}

//  reads the data member const FieldLookupTable *
//      HPack::FieldLookupTable::SearchEntry::table
extern "C" Q_DECL_EXPORT
const HPack::FieldLookupTable *ritual_get_5HPack16FieldLookupTable11SearchEntry5table(
    HPack::FieldLookupTable::SearchEntry *self) {
  return self->table;
}

//  writes the data member const FieldLookupTable *
//      HPack::FieldLookupTable::SearchEntry::table
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack16FieldLookupTable11SearchEntry5table(
    HPack::FieldLookupTable::SearchEntry *self,
    const HPack::FieldLookupTable *value) {
  self->table = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(http)

//  HPack::FieldLookupTable::SearchEntry::~SearchEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN5HPack16FieldLookupTable11SearchEntryD1Ev(
    HPack::FieldLookupTable::SearchEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of HPack::FieldLookupTable::SearchEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_HPack_FieldLookupTable_SearchEntry() {
  return new QMetaType(QMetaType::fromType<HPack::FieldLookupTable::SearchEntry>());
}

#endif  // QT_CONFIG(http)
