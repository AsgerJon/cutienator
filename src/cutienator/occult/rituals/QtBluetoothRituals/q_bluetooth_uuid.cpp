//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qbluetoothuuid.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  the ritual of toUInt128(QSysInfo::Endian) is taken out, as Qt declares it
//  but its library does not define it where Qt has QT_SUPPORTS_INT128.
//  Edited by hand on 2026-11-30: the ritual of toUInt128(QSysInfo::Endian)
//  is back at the end, with Qt's code for it taken from qbluetoothuuid.cpp:
//  the rituals are compiled without QT_SUPPORTS_INT128 (-std=c++17 with
//  libstdc++). Kept as it is when the generator runs again. Also added by
//  hand on 2026-11-25, instances of templates of the class: 2.
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/quuid.h>
#include <QtCore/qdebug.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QBluetoothUuid::QBluetoothUuid()
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1Ev() {
  return new QBluetoothUuid();
}

//  QBluetoothUuid::QBluetoothUuid(ProtocolUuid uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1ENS_12ProtocolUuidE(
    QBluetoothUuid::ProtocolUuid uuid) {
  return new QBluetoothUuid(uuid);
}

//  QBluetoothUuid::QBluetoothUuid(ServiceClassUuid uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1ENS_16ServiceClassUuidE(
    QBluetoothUuid::ServiceClassUuid uuid) {
  return new QBluetoothUuid(uuid);
}

//  QBluetoothUuid::QBluetoothUuid(CharacteristicType uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1ENS_18CharacteristicTypeE(
    QBluetoothUuid::CharacteristicType uuid) {
  return new QBluetoothUuid(uuid);
}

//  QBluetoothUuid::QBluetoothUuid(DescriptorType uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1ENS_14DescriptorTypeE(
    QBluetoothUuid::DescriptorType uuid) {
  return new QBluetoothUuid(uuid);
}

//  QBluetoothUuid::QBluetoothUuid(quint16 uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1Et(quint16 uuid) {
  return new QBluetoothUuid(uuid);
}

//  QBluetoothUuid::QBluetoothUuid(quint32 uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1Ej(quint32 uuid) {
  return new QBluetoothUuid(uuid);
}

//  QBluetoothUuid::QBluetoothUuid(const QBluetoothUuid &uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1ERKS_(
    const QBluetoothUuid *uuid) {
  return new QBluetoothUuid(*uuid);
}

//  QBluetoothUuid::QBluetoothUuid(const QUuid &uuid)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidC1ERK5QUuid(const QUuid *uuid) {
  return new QBluetoothUuid(*uuid);
}

//  QBluetoothUuid::~QBluetoothUuid()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBluetoothUuidD1Ev(QBluetoothUuid *self) {
  delete self;
}

//  QBluetoothUuid &QBluetoothUuid::operator=(const QBluetoothUuid &other)
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZN14QBluetoothUuidaSERKS_(
    QBluetoothUuid *self,
    const QBluetoothUuid *other) {
  return &(self->operator=(*other));
}

//  bool operator==(const QBluetoothUuid &a, const QBluetoothUuid &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK14QBluetoothUuidS1_(
    const QBluetoothUuid *a,
    const QBluetoothUuid *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QBluetoothUuid &a, const QBluetoothUuid &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK14QBluetoothUuidS1_(
    const QBluetoothUuid *a,
    const QBluetoothUuid *b) {
  return operator!=(*a, *b);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QBluetoothUuid &uuid)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK14QBluetoothUuid(
    const QDebug *debug,
    const QBluetoothUuid *uuid) {
  return new QDebug(operator<<(*debug, *uuid));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  int QBluetoothUuid::minimumSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QBluetoothUuid11minimumSizeEv(const QBluetoothUuid *self) {
  return self->minimumSize();
}

//  quint16 QBluetoothUuid::toUInt16(bool *ok) const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK14QBluetoothUuid8toUInt16EPb(
    const QBluetoothUuid *self,
    bool *ok) {
  return self->toUInt16(ok);
}

//  quint32 QBluetoothUuid::toUInt32(bool *ok) const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK14QBluetoothUuid8toUInt32EPb(
    const QBluetoothUuid *self,
    bool *ok) {
  return self->toUInt32(ok);
}

//  QString QBluetoothUuid::serviceClassToString(ServiceClassUuid uuid)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBluetoothUuid20serviceClassToStringENS_16ServiceClassUuidE(
    QBluetoothUuid::ServiceClassUuid uuid) {
  return new QString(QBluetoothUuid::serviceClassToString(uuid));
}

//  QString QBluetoothUuid::protocolToString(ProtocolUuid uuid)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBluetoothUuid16protocolToStringENS_12ProtocolUuidE(
    QBluetoothUuid::ProtocolUuid uuid) {
  return new QString(QBluetoothUuid::protocolToString(uuid));
}

//  QString QBluetoothUuid::characteristicToString(CharacteristicType uuid)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBluetoothUuid22characteristicToStringENS_18CharacteristicTypeE(
    QBluetoothUuid::CharacteristicType uuid) {
  return new QString(QBluetoothUuid::characteristicToString(uuid));
}

//  QString QBluetoothUuid::descriptorToString(DescriptorType uuid)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBluetoothUuid18descriptorToStringENS_14DescriptorTypeE(
    QBluetoothUuid::DescriptorType uuid) {
  return new QString(QBluetoothUuid::descriptorToString(uuid));
}

//  QList<QBluetoothUuid>::QList()
extern "C" Q_DECL_EXPORT
QList<QBluetoothUuid> *ritual_list_make_QBluetoothUuid() {
  return new QList<QBluetoothUuid>();
}

//  void QList<QBluetoothUuid>::append(const QBluetoothUuid &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QBluetoothUuid(
    QList<QBluetoothUuid> *self,
    const QBluetoothUuid *element) {
  self->append(*element);
}

//  qsizetype QList<QBluetoothUuid>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QBluetoothUuid(
    const QList<QBluetoothUuid> *self) {
  return self->size();
}

//  const QBluetoothUuid &QList<QBluetoothUuid>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_list_at_QBluetoothUuid(
    const QList<QBluetoothUuid> *self,
    long long index) {
  return new QBluetoothUuid(self->at(index));
}

//  QList<QBluetoothUuid>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QBluetoothUuid(QList<QBluetoothUuid> *self) {
  delete self;
}

//  QBluetoothUuid::QBluetoothUuid(QAnyStringView string)
extern "C" Q_DECL_EXPORT
QBluetoothUuid * ritual_ZN14QBluetoothUuidCI25QUuidE14QAnyStringView(
    const QString *string) {
  return new QBluetoothUuid(QAnyStringView(*string));
}

//  QBluetoothUuid::QBluetoothUuid(uint l, ushort w1, ushort w2, uchar b1,
//      uchar b2, uchar b3, uchar b4, uchar b5, uchar b6, uchar b7, uchar b8)
extern "C" Q_DECL_EXPORT
QBluetoothUuid * ritual_ZN14QBluetoothUuidCI25QUuidEjtthhhhhhhh(
    uint l,
    ushort w1,
    ushort w2,
    uchar b1,
    uchar b2,
    uchar b3,
    uchar b4,
    uchar b5,
    uchar b6,
    uchar b7,
    uchar b8) {
  return new QBluetoothUuid(l, w1, w2, b1, b2, b3, b4, b5, b6, b7, b8);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_QDOC) || !defined(QT_SUPPORTS_INT128)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source by hand, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/bluetooth/qbluetoothuuid.cpp, line 543, taken by hand: Qt
//  defines it where it has no QT_SUPPORTS_INT128, as its header declares
//  it; the rituals are compiled with -std=c++17, under which Qt's
//  headers take 128-bit numbers away with libstdc++, while Qt's library
//  for Linux has them, and so has no such function.
inline quint128 QBluetoothUuid::toUInt128(QSysInfo::Endian order) const noexcept
{
    quint128 r;
    const auto bytes = toBytes(order);
    static_assert(sizeof(quint128) == sizeof(decltype(bytes)));
    memcpy(&r, bytes.data, sizeof(quint128));
    return r;
}

//  -----------------------------------------------------------------------

//  quint128 QBluetoothUuid::toUInt128(QSysInfo::Endian order) const
extern "C" Q_DECL_EXPORT
quint128 *ritual_ZNK14QBluetoothUuid9toUInt128EN8QSysInfo6EndianE(
    const QBluetoothUuid *self,
    QSysInfo::Endian order) {
  return new quint128(self->toUInt128(order));
}
#endif  // defined(Q_QDOC) || !defined(QT_SUPPORTS_INT128)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMultiHash<QBluetoothUuid, QByteArray>: QMultiHash<QBluetoothUuid,
//      QByteArray>()
extern "C" Q_DECL_EXPORT
QMultiHash<QBluetoothUuid, QByteArray> *ritual_map_make_QMultiHash_QBluetoothUuid_QByteArray() {
  return new QMultiHash<QBluetoothUuid, QByteArray>();
}

//  QMultiHash<QBluetoothUuid, QByteArray>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QBluetoothUuid_QByteArray(
    QMultiHash<QBluetoothUuid, QByteArray> *self,
    const QBluetoothUuid *key,
    const QByteArray *value) {
  self->insert(*key, *value);
}

//  QMultiHash<QBluetoothUuid, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QBluetoothUuid_QByteArray(
    const QMultiHash<QBluetoothUuid, QByteArray> *self) {
  return self->size();
}

//  QMultiHash<QBluetoothUuid, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_map_key_QMultiHash_QBluetoothUuid_QByteArray(
    const QMultiHash<QBluetoothUuid, QByteArray> *self,
    long long index) {
  return new QBluetoothUuid(*std::next(self->keyBegin(), index));
}

//  QMultiHash<QBluetoothUuid, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QMultiHash_QBluetoothUuid_QByteArray(
    const QMultiHash<QBluetoothUuid, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QMultiHash<QBluetoothUuid, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QBluetoothUuid_QByteArray(
    const QMultiHash<QBluetoothUuid, QByteArray> *self,
    const QBluetoothUuid *key) {
  return self->contains(*key);
}

//  QMultiHash<QBluetoothUuid, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QMultiHash_QBluetoothUuid_QByteArray(
    const QMultiHash<QBluetoothUuid, QByteArray> *self,
    const QBluetoothUuid *key) {
  return new QByteArray(self->value(*key));
}

//  QMultiHash<QBluetoothUuid, QByteArray>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QBluetoothUuid_QByteArray(
    QMultiHash<QBluetoothUuid, QByteArray> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBluetoothUuid, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothUuid() {
  return new QMetaType(QMetaType::fromType<QBluetoothUuid>());
}

//  the QMetaType of QList<QBluetoothUuid>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QBluetoothUuid() {
  return new QMetaType(QMetaType::fromType<QList<QBluetoothUuid>>());
}

//  the QMetaSequence of QList<QBluetoothUuid>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QBluetoothUuid() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QBluetoothUuid>>());
}

//  the QMetaType of QMultiHash<QBluetoothUuid, QByteArray>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_QBluetoothUuid_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMultiHash<QBluetoothUuid, QByteArray>>());
}

//  the QMetaAssociation of QMultiHash<QBluetoothUuid, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_QBluetoothUuid_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<QBluetoothUuid, QByteArray>>());
}
