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

//  HPack::CodeEntry::~CodeEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN5HPack9CodeEntryD1Ev(HPack::CodeEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  HPack::CodeEntry::CodeEntry()
extern "C" Q_DECL_EXPORT
HPack::CodeEntry *ritual_ZN5HPack9CodeEntryC1Ev() {
  return new HPack::CodeEntry();
}

//  HPack::CodeEntry::CodeEntry(const HPack::CodeEntry &other)
extern "C" Q_DECL_EXPORT
HPack::CodeEntry *ritual_ZN5HPack9CodeEntryC1ERKS0_(
    const HPack::CodeEntry *other) {
  return new HPack::CodeEntry(*other);
}

//  reads the data member quint32 HPack::CodeEntry::byteValue
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack9CodeEntry9byteValue(HPack::CodeEntry *self) {
  return self->byteValue;
}

//  writes the data member quint32 HPack::CodeEntry::byteValue
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack9CodeEntry9byteValue(
    HPack::CodeEntry *self,
    quint32 value) {
  self->byteValue = value;
}

//  reads the data member quint32 HPack::CodeEntry::huffmanCode
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack9CodeEntry11huffmanCode(HPack::CodeEntry *self) {
  return self->huffmanCode;
}

//  writes the data member quint32 HPack::CodeEntry::huffmanCode
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack9CodeEntry11huffmanCode(
    HPack::CodeEntry *self,
    quint32 value) {
  self->huffmanCode = value;
}

//  reads the data member quint32 HPack::CodeEntry::bitLength
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack9CodeEntry9bitLength(HPack::CodeEntry *self) {
  return self->bitLength;
}

//  writes the data member quint32 HPack::CodeEntry::bitLength
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack9CodeEntry9bitLength(
    HPack::CodeEntry *self,
    quint32 value) {
  self->bitLength = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of HPack::CodeEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_HPack_CodeEntry() {
  return new QMetaType(QMetaType::fromType<HPack::CodeEntry>());
}

#endif  // QT_CONFIG(http)
