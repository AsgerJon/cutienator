//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/huffman_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/huffman_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  HPack::PrefixTableEntry::PrefixTableEntry()
extern "C" Q_DECL_EXPORT
HPack::PrefixTableEntry *ritual_ZN5HPack16PrefixTableEntryC1Ev() {
  return new HPack::PrefixTableEntry();
}

//  HPack::PrefixTableEntry::~PrefixTableEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN5HPack16PrefixTableEntryD1Ev(HPack::PrefixTableEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  HPack::PrefixTableEntry::PrefixTableEntry(const HPack::PrefixTableEntry
//      &other)
extern "C" Q_DECL_EXPORT
HPack::PrefixTableEntry *ritual_ZN5HPack16PrefixTableEntryC1ERKS0_(
    const HPack::PrefixTableEntry *other) {
  return new HPack::PrefixTableEntry(*other);
}

//  reads the data member quint32 HPack::PrefixTableEntry::bitLength
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack16PrefixTableEntry9bitLength(
    HPack::PrefixTableEntry *self) {
  return self->bitLength;
}

//  writes the data member quint32 HPack::PrefixTableEntry::bitLength
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack16PrefixTableEntry9bitLength(
    HPack::PrefixTableEntry *self,
    quint32 value) {
  self->bitLength = value;
}

//  reads the data member quint32 HPack::PrefixTableEntry::nextTable
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack16PrefixTableEntry9nextTable(
    HPack::PrefixTableEntry *self) {
  return self->nextTable;
}

//  writes the data member quint32 HPack::PrefixTableEntry::nextTable
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack16PrefixTableEntry9nextTable(
    HPack::PrefixTableEntry *self,
    quint32 value) {
  self->nextTable = value;
}

//  reads the data member quint32 HPack::PrefixTableEntry::byteValue
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack16PrefixTableEntry9byteValue(
    HPack::PrefixTableEntry *self) {
  return self->byteValue;
}

//  writes the data member quint32 HPack::PrefixTableEntry::byteValue
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack16PrefixTableEntry9byteValue(
    HPack::PrefixTableEntry *self,
    quint32 value) {
  self->byteValue = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of HPack::PrefixTableEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_HPack_PrefixTableEntry() {
  return new QMetaType(QMetaType::fromType<HPack::PrefixTableEntry>());
}

#endif  // QT_CONFIG(http)
