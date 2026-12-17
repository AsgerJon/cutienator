//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcbormap.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcbormap.h>
#include <QtCore/qcborvalue.h>
#include <QtCore/qcompare.h>
#include <QtCore/QCborMap>



//  QCborMap::ConstIterator::ConstIterator()
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratorC1Ev() {
  return new QCborMap::ConstIterator();
}

//  QCborMap::ConstIterator::ConstIterator(const ConstIterator &a0)
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratorC1ERKS0_(
    const QCborMap::ConstIterator *a0) {
  return new QCborMap::ConstIterator(*a0);
}

//  QCborMap::ConstIterator::~ConstIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCborMap13ConstIteratorD1Ev(QCborMap::ConstIterator *self) {
  delete self;
}

//  ConstIterator &QCborMap::ConstIterator::operator=(const ConstIterator
//      &other)
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratoraSERKS0_(
    QCborMap::ConstIterator *self,
    const QCborMap::ConstIterator *other) {
  return &(self->operator=(*other));
}

//  value_type QCborMap::ConstIterator::operator*() const
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator::value_type *ritual_ZNK8QCborMap13ConstIteratordeEv(
    const QCborMap::ConstIterator *self) {
  return new QCborMap::ConstIterator::value_type(self->operator*());
}

//  value_type QCborMap::ConstIterator::operator[](qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator::value_type *ritual_ZNK8QCborMap13ConstIteratorixEx(
    const QCborMap::ConstIterator *self,
    qsizetype j) {
  return new QCborMap::ConstIterator::value_type(self->operator[](j));
}

//  const QCborValueConstRef *QCborMap::ConstIterator::operator->() const
extern "C" Q_DECL_EXPORT
const QCborValueConstRef *ritual_ZNK8QCborMap13ConstIteratorptEv(
    const QCborMap::ConstIterator *self) {
  return self->operator->();
}

//  QCborValue QCborMap::ConstIterator::key() const
extern "C" Q_DECL_EXPORT
QCborValue *ritual_ZNK8QCborMap13ConstIterator3keyEv(
    const QCborMap::ConstIterator *self) {
  return new QCborValue(self->key());
}

//  QCborValueConstRef QCborMap::ConstIterator::keyRef() const
extern "C" Q_DECL_EXPORT
QCborValueConstRef *ritual_ZNK8QCborMap13ConstIterator6keyRefEv(
    const QCborMap::ConstIterator *self) {
  return new QCborValueConstRef(self->keyRef());
}

//  QCborValueConstRef QCborMap::ConstIterator::value() const
extern "C" Q_DECL_EXPORT
QCborValueConstRef *ritual_ZNK8QCborMap13ConstIterator5valueEv(
    const QCborMap::ConstIterator *self) {
  return new QCborValueConstRef(self->value());
}

//  ConstIterator &QCborMap::ConstIterator::operator++()
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratorppEv(
    QCborMap::ConstIterator *self) {
  return &(self->operator++());
}

//  ConstIterator QCborMap::ConstIterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratorppEi(
    QCborMap::ConstIterator *self,
    int a0) {
  return new QCborMap::ConstIterator(self->operator++(a0));
}

//  ConstIterator &QCborMap::ConstIterator::operator--()
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratormmEv(
    QCborMap::ConstIterator *self) {
  return &(self->operator--());
}

//  ConstIterator QCborMap::ConstIterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZN8QCborMap13ConstIteratormmEi(
    QCborMap::ConstIterator *self,
    int a0) {
  return new QCborMap::ConstIterator(self->operator--(a0));
}

//  ConstIterator &QCborMap::ConstIterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCborMap13ConstIteratorpLEx(
    QCborMap::ConstIterator *self,
    qsizetype j) {
  self->operator+=(j);
}

//  ConstIterator &QCborMap::ConstIterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCborMap13ConstIteratormIEx(
    QCborMap::ConstIterator *self,
    qsizetype j) {
  self->operator-=(j);
}

//  ConstIterator QCborMap::ConstIterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZNK8QCborMap13ConstIteratorplEx(
    const QCborMap::ConstIterator *self,
    qsizetype j) {
  return new QCborMap::ConstIterator(self->operator+(j));
}

//  ConstIterator QCborMap::ConstIterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborMap::ConstIterator *ritual_ZNK8QCborMap13ConstIteratormiEx(
    const QCborMap::ConstIterator *self,
    qsizetype j) {
  return new QCborMap::ConstIterator(self->operator-(j));
}

//  qsizetype QCborMap::ConstIterator::operator-(ConstIterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK8QCborMap13ConstIteratormiES0_(
    const QCborMap::ConstIterator *self,
    const QCborMap::ConstIterator *j) {
  return self->operator-(*j);
}



//  bool operator==(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN8QCborMap13ConstIteratorES2_(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN8QCborMap13ConstIteratorES2_(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN8QCborMap13ConstIteratorES2_(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN8QCborMap13ConstIteratorES2_(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN8QCborMap13ConstIteratorES2_(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN8QCborMap13ConstIteratorES2_(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  a QCborMap::ConstIterator::value_type a ritual of QCborMap::ConstIterator
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCborMap_ConstIterator__QCborMap_ConstIterator_value_type(
    QCborMap::ConstIterator::value_type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.


//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCborMap::ConstIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCborMap_ConstIterator() {
  return new QMetaType(QMetaType::fromType<QCborMap::ConstIterator>());
}

#include <QtCore/qcbormap.h>
#include <QtCore/qnumeric.h>
#include <type_traits>

//  Looks where an iterator stands in the QCborMap it was taken from,
//  as Qt's own '-' counts it, and points it at the QCborMap as it is
//  now. Gives the place, or -1 where the place 'offset' from it holds
//  no pair of the QCborMap; 'extra' 1 lets the end count. Nothing is read
//  before the place is found. Written by hand on 2026-12-18.
extern "C" Q_DECL_EXPORT
long long ritual_cute_cbor_map_const_iterator_find(
    QCborMap::ConstIterator *self,
    QCborMap *box,
    long long offset,
    long long extra) {
  static_assert(
      std::is_trivially_destructible<QCborMap::ConstIterator>::value,
      "removed without reading its container");
  const QCborMap::ConstIterator first = box->constBegin();
  const qsizetype place = *self - first;
  qsizetype at = 0;
  if (qAddOverflow<qsizetype>(place, offset, &at) || at < 0
      || at >= box->size() + extra)
    return -1;
  *self = first + place;
  return place;
}
