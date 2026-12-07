//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/quuid.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  instances of templates of the class: 2. Kept as it is when the generator
//  runs again. Edited by hand on 2026-12-05: ritual_drop_QUuid__quint128
//  wrapped in QT_SUPPORTS_INT128 like the rituals giving a quint128, since
//  quint128 does not exist where that is not defined (MSVC on Windows).
//  Edited by hand on 2026-12-07, at the end of the file:
//  ritual_cute_uuid_id128_bytes_byte_array_view, for
//  QByteArrayView.__init__.
#include <QtCore/qset.h>
#include <iterator>
#include <QtCore/quuid.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qnamespace.h>
#include <QtCore/qcompare.h>

//  QUuid::QUuid(Qt::Initialization a0)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuidC1EN2Qt14InitializationE(Qt::Initialization a0) {
  return new QUuid(a0);
}

//  QUuid::QUuid()
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuidC1Ev() {
  return new QUuid();
}

//  QUuid::QUuid(uint l, ushort w1, ushort w2, uchar b1, uchar b2, uchar b3,
//      uchar b4, uchar b5, uchar b6, uchar b7, uchar b8)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuidC1Ejtthhhhhhhh(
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
  return new QUuid(l, w1, w2, b1, b2, b3, b4, b5, b6, b7, b8);
}

//  QUuid::QUuid(Id128Bytes id128, QSysInfo::Endian order)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuidC1ENS_10Id128BytesEN8QSysInfo6EndianE(
    const QUuid::Id128Bytes *id128,
    QSysInfo::Endian order) {
  return new QUuid(*id128, order);
}

//  QUuid::QUuid(QAnyStringView string)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuidC1E14QAnyStringView(const QString *string) {
  return new QUuid(QAnyStringView(*string));
}

//  QUuid QUuid::fromString(QAnyStringView string)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid10fromStringE14QAnyStringView(const QString *string) {
  return new QUuid(QUuid::fromString(QAnyStringView(*string)));
}

//  QString QUuid::toString(StringFormat mode) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5QUuid8toStringENS_12StringFormatE(
    const QUuid *self,
    QUuid::StringFormat mode) {
  return new QString(self->toString(mode));
}

//  QByteArray QUuid::toByteArray(StringFormat mode) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK5QUuid11toByteArrayENS_12StringFormatE(
    const QUuid *self,
    QUuid::StringFormat mode) {
  return new QByteArray(self->toByteArray(mode));
}

//  Id128Bytes QUuid::toBytes(QSysInfo::Endian order) const
extern "C" Q_DECL_EXPORT
QUuid::Id128Bytes *ritual_ZNK5QUuid7toBytesEN8QSysInfo6EndianE(
    const QUuid *self,
    QSysInfo::Endian order) {
  return new QUuid::Id128Bytes(self->toBytes(order));
}

//  QByteArray QUuid::toRfc4122() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK5QUuid9toRfc4122Ev(const QUuid *self) {
  return new QByteArray(self->toRfc4122());
}

//  QUuid QUuid::fromBytes(const void *bytes, QSysInfo::Endian order)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid9fromBytesEPKvN8QSysInfo6EndianE(
    const void *bytes,
    QSysInfo::Endian order) {
  return new QUuid(QUuid::fromBytes(bytes, order));
}

//  QUuid QUuid::fromRfc4122(QByteArrayView a0)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid11fromRfc4122E14QByteArrayView(
    const QByteArrayView *a0) {
  return new QUuid(QUuid::fromRfc4122(*a0));
}

//  bool QUuid::isNull(Qt::Disambiguated_t a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QUuid6isNullEN2Qt15Disambiguated_tE(
    const QUuid *self,
    const Qt::Disambiguated_t *a0) {
  return self->isNull(*a0);
}

//  Qt::strong_ordering QUuid::compareThreeWay_helper(const QUuid &lhs, const
//      QUuid &rhs)
extern "C" Q_DECL_EXPORT
Qt::strong_ordering *ritual_ZN5QUuid22compareThreeWay_helperERKS_S1_(
    const QUuid *lhs,
    const QUuid *rhs) {
  return new Qt::strong_ordering(QUuid::compareThreeWay_helper(*lhs, *rhs));
}

#if !(QT_CORE_REMOVED_SINCE(6, 8))
//  bool operator==(const QUuid &lhs, const QUuid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK5QUuidS1_(const QUuid *lhs, const QUuid *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 8))

#if !(QT_CORE_REMOVED_SINCE(6, 8))
//  bool operator!=(const QUuid &lhs, const QUuid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK5QUuidS1_(const QUuid *lhs, const QUuid *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 8))

#if !(QT_CORE_REMOVED_SINCE(6, 8))
//  bool operator<(const QUuid &lhs, const QUuid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK5QUuidS1_(const QUuid *lhs, const QUuid *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 8))

#if !(QT_CORE_REMOVED_SINCE(6, 8))
//  bool operator>(const QUuid &lhs, const QUuid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK5QUuidS1_(const QUuid *lhs, const QUuid *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 8))

#if !(QT_CORE_REMOVED_SINCE(6, 8))
//  bool operator<=(const QUuid &lhs, const QUuid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK5QUuidS1_(const QUuid *lhs, const QUuid *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 8))

#if !(QT_CORE_REMOVED_SINCE(6, 8))
//  bool operator>=(const QUuid &lhs, const QUuid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK5QUuidS1_(const QUuid *lhs, const QUuid *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 8))

//  QUuid QUuid::createUuid()
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid10createUuidEv() {
  return new QUuid(QUuid::createUuid());
}

//  QUuid QUuid::createUuidV5(QUuid ns, QByteArrayView baseData)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid12createUuidV5ES_14QByteArrayView(
    const QUuid *ns,
    const QByteArrayView *baseData) {
  return new QUuid(QUuid::createUuidV5(*ns, *baseData));
}

#if !defined(QT_BOOTSTRAPPED)
//  QUuid QUuid::createUuidV3(QUuid ns, QByteArrayView baseData)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid12createUuidV3ES_14QByteArrayView(
    const QUuid *ns,
    const QByteArrayView *baseData) {
  return new QUuid(QUuid::createUuidV3(*ns, *baseData));
}
#endif  // !defined(QT_BOOTSTRAPPED)

//  QUuid QUuid::createUuidV7()
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid12createUuidV7Ev() {
  return new QUuid(QUuid::createUuidV7());
}

//  bool QUuid::isKnownVersion(Version v)
extern "C" Q_DECL_EXPORT
bool ritual_ZN5QUuid14isKnownVersionENS_7VersionE(QUuid::Version v) {
  return QUuid::isKnownVersion(v);
}

//  Variant QUuid::variant(Qt::Disambiguated_t a0) const
extern "C" Q_DECL_EXPORT
QUuid::Variant ritual_ZNK5QUuid7variantEN2Qt15Disambiguated_tE(
    const QUuid *self,
    const Qt::Disambiguated_t *a0) {
  return self->variant(*a0);
}

//  Version QUuid::version(Qt::Disambiguated_t a0) const
extern "C" Q_DECL_EXPORT
QUuid::Version ritual_ZNK5QUuid7versionEN2Qt15Disambiguated_tE(
    const QUuid *self,
    const Qt::Disambiguated_t *a0) {
  return self->version(*a0);
}

//  QUuid::~QUuid()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QUuidD1Ev(QUuid *self) {
  delete self;
}

#if !(QT_CORE_REMOVED_SINCE(6, 8))
#if !defined(QT_BOOTSTRAPPED)
//  static QUuid QUuid::createUuidV3<void>(const QUuid &ns,
//      const QString &baseData)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid12createUuidV3IvEES_RKS_RK7QString(
    const QUuid *ns,
    const QString *baseData) {
  return new QUuid(QUuid::createUuidV3<void>(*ns, *baseData));
}
#endif  // !defined(QT_BOOTSTRAPPED)

//  static QUuid QUuid::createUuidV5<void>(const QUuid &ns,
//      const QString &baseData)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid12createUuidV5IvEES_RKS_RK7QString(
    const QUuid *ns,
    const QString *baseData) {
  return new QUuid(QUuid::createUuidV5<void>(*ns, *baseData));
}
#endif

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUuid::QUuid(const QUuid &other)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuidC1ERKS_(const QUuid *other) {
  return new QUuid(*other);
}

//  reads the data member uint QUuid::data1
extern "C" Q_DECL_EXPORT
uint ritual_get_5QUuid5data1(QUuid *self) {
  return self->data1;
}

//  writes the data member uint QUuid::data1
extern "C" Q_DECL_EXPORT
void ritual_set_5QUuid5data1(QUuid *self, uint value) {
  self->data1 = value;
}

//  reads the data member ushort QUuid::data2
extern "C" Q_DECL_EXPORT
ushort ritual_get_5QUuid5data2(QUuid *self) {
  return self->data2;
}

//  writes the data member ushort QUuid::data2
extern "C" Q_DECL_EXPORT
void ritual_set_5QUuid5data2(QUuid *self, ushort value) {
  self->data2 = value;
}

//  reads the data member ushort QUuid::data3
extern "C" Q_DECL_EXPORT
ushort ritual_get_5QUuid5data3(QUuid *self) {
  return self->data3;
}

//  writes the data member ushort QUuid::data3
extern "C" Q_DECL_EXPORT
void ritual_set_5QUuid5data3(QUuid *self, ushort value) {
  self->data3 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QUuid>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QUuid> *ritual_qset_make_QUuid() {
  return new QSet<QUuid>();
}

//  void QSet<QUuid>::insert(const QUuid &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QUuid(QSet<QUuid> *self, const QUuid *element) {
  self->insert(*element);
}

//  qsizetype QSet<QUuid>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QUuid(const QSet<QUuid> *self) {
  return self->size();
}

//  const QUuid &QSet<QUuid>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QUuid *ritual_qset_at_QUuid(const QSet<QUuid> *self, long long index) {
  return new QUuid(*std::next(self->cbegin(), index));
}

//  QSet<QUuid>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QUuid(QSet<QUuid> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(QT_SUPPORTS_INT128)
//  QUuid QUuid::fromUInt128(quint128 uuid, QSysInfo::Endian order)
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZN5QUuid11fromUInt128EoN8QSysInfo6EndianE(
    const quint128 *uuid,
    QSysInfo::Endian order) {
  return new QUuid(QUuid::fromUInt128(*uuid, order));
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  quint128 QUuid::toUInt128(QSysInfo::Endian order) const
extern "C" Q_DECL_EXPORT
quint128 *ritual_ZNK5QUuid9toUInt128EN8QSysInfo6EndianE(
    const QUuid *self,
    QSysInfo::Endian order) {
  return new quint128(self->toUInt128(order));
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  a quint128 a ritual of QUuid gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QUuid__quint128(quint128 *self) {
  delete self;
}
#endif  // defined(QT_SUPPORTS_INT128)

//  Added by hand on 2026-12-07, for QByteArrayView.__init__: the
//  QByteArrayView Qt's 'QByteArrayView QUuid::Id128Bytes::operator
//  QByteArrayView() const' gives, the 16 bytes of the Id128Bytes, read
//  where they are. Qt declares the operator 'explicit': C++ makes a
//  QByteArrayView of an Id128Bytes only where it is asked to, as
//  'QByteArrayView(id128)'. The cute QByteArrayView keeps the cute
//  Id128Bytes for as long as it lives.
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_cute_uuid_id128_bytes_byte_array_view(
    const QUuid::Id128Bytes *self) {
  return new QByteArrayView(self->operator QByteArrayView());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUuid, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUuid() {
  return new QMetaType(QMetaType::fromType<QUuid>());
}

//  the QMetaType of QSet<QUuid>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QUuid() {
  return new QMetaType(QMetaType::fromType<QSet<QUuid>>());
}

//  the QMetaSequence of QSet<QUuid>, as QMetaSequence::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QUuid() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QUuid>>());
}
