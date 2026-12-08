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

//  HPack::PrefixTable::PrefixTable()
extern "C" Q_DECL_EXPORT
HPack::PrefixTable *ritual_ZN5HPack11PrefixTableC1Ev() {
  return new HPack::PrefixTable();
}

//  HPack::PrefixTable::PrefixTable(quint32 prefix, quint32 index)
extern "C" Q_DECL_EXPORT
HPack::PrefixTable *ritual_ZN5HPack11PrefixTableC1Ejj(
    quint32 prefix,
    quint32 index) {
  return new HPack::PrefixTable(prefix, index);
}

//  quint32 HPack::PrefixTable::size() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK5HPack11PrefixTable4sizeEv(
    const HPack::PrefixTable *self) {
  return self->size();
}

//  HPack::PrefixTable::~PrefixTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN5HPack11PrefixTableD1Ev(HPack::PrefixTable *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  HPack::PrefixTable::PrefixTable(const HPack::PrefixTable &other)
extern "C" Q_DECL_EXPORT
HPack::PrefixTable *ritual_ZN5HPack11PrefixTableC1ERKS0_(
    const HPack::PrefixTable *other) {
  return new HPack::PrefixTable(*other);
}

//  reads the data member quint32 HPack::PrefixTable::prefixLength
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack11PrefixTable12prefixLength(
    HPack::PrefixTable *self) {
  return self->prefixLength;
}

//  writes the data member quint32 HPack::PrefixTable::prefixLength
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack11PrefixTable12prefixLength(
    HPack::PrefixTable *self,
    quint32 value) {
  self->prefixLength = value;
}

//  reads the data member quint32 HPack::PrefixTable::indexLength
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack11PrefixTable11indexLength(
    HPack::PrefixTable *self) {
  return self->indexLength;
}

//  writes the data member quint32 HPack::PrefixTable::indexLength
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack11PrefixTable11indexLength(
    HPack::PrefixTable *self,
    quint32 value) {
  self->indexLength = value;
}

//  reads the data member quint32 HPack::PrefixTable::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5HPack11PrefixTable6offset(HPack::PrefixTable *self) {
  return self->offset;
}

//  writes the data member quint32 HPack::PrefixTable::offset
extern "C" Q_DECL_EXPORT
void ritual_set_5HPack11PrefixTable6offset(
    HPack::PrefixTable *self,
    quint32 value) {
  self->offset = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of HPack::PrefixTable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_HPack_PrefixTable() {
  return new QMetaType(QMetaType::fromType<HPack::PrefixTable>());
}

#endif  // QT_CONFIG(http)
