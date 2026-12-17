//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcborarray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcborarray.h>
#include <QtCore/qcborvalue.h>
#include <QtCore/qcompare.h>


//  QCborArray::ConstIterator::ConstIterator()
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratorC1Ev() {
  return new QCborArray::ConstIterator();
}

//  QCborArray::ConstIterator::ConstIterator(const ConstIterator &a0)
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratorC1ERKS0_(
    const QCborArray::ConstIterator *a0) {
  return new QCborArray::ConstIterator(*a0);
}

//  ConstIterator &QCborArray::ConstIterator::operator=(const ConstIterator
//      &other)
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratoraSERKS0_(
    QCborArray::ConstIterator *self,
    const QCborArray::ConstIterator *other) {
  return &(self->operator=(*other));
}

//  QCborValueConstRef QCborArray::ConstIterator::operator*() const
extern "C" Q_DECL_EXPORT
QCborValueConstRef *ritual_ZNK10QCborArray13ConstIteratordeEv(
    const QCborArray::ConstIterator *self) {
  return new QCborValueConstRef(self->operator*());
}

//  const QCborValueConstRef *QCborArray::ConstIterator::operator->() const
extern "C" Q_DECL_EXPORT
const QCborValueConstRef *ritual_ZNK10QCborArray13ConstIteratorptEv(
    const QCborArray::ConstIterator *self) {
  return self->operator->();
}

//  QCborValueConstRef QCborArray::ConstIterator::operator[](qsizetype j)
//      const
extern "C" Q_DECL_EXPORT
QCborValueConstRef *ritual_ZNK10QCborArray13ConstIteratorixEx(
    const QCborArray::ConstIterator *self,
    qsizetype j) {
  return new QCborValueConstRef(self->operator[](j));
}

//  ConstIterator &QCborArray::ConstIterator::operator++()
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratorppEv(
    QCborArray::ConstIterator *self) {
  return &(self->operator++());
}

//  ConstIterator QCborArray::ConstIterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratorppEi(
    QCborArray::ConstIterator *self,
    int a0) {
  return new QCborArray::ConstIterator(self->operator++(a0));
}

//  ConstIterator &QCborArray::ConstIterator::operator--()
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratormmEv(
    QCborArray::ConstIterator *self) {
  return &(self->operator--());
}

//  ConstIterator QCborArray::ConstIterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZN10QCborArray13ConstIteratormmEi(
    QCborArray::ConstIterator *self,
    int a0) {
  return new QCborArray::ConstIterator(self->operator--(a0));
}

//  ConstIterator &QCborArray::ConstIterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCborArray13ConstIteratorpLEx(
    QCborArray::ConstIterator *self,
    qsizetype j) {
  self->operator+=(j);
}

//  ConstIterator &QCborArray::ConstIterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCborArray13ConstIteratormIEx(
    QCborArray::ConstIterator *self,
    qsizetype j) {
  self->operator-=(j);
}

//  ConstIterator QCborArray::ConstIterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZNK10QCborArray13ConstIteratorplEx(
    const QCborArray::ConstIterator *self,
    qsizetype j) {
  return new QCborArray::ConstIterator(self->operator+(j));
}

//  ConstIterator QCborArray::ConstIterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborArray::ConstIterator *ritual_ZNK10QCborArray13ConstIteratormiEx(
    const QCborArray::ConstIterator *self,
    qsizetype j) {
  return new QCborArray::ConstIterator(self->operator-(j));
}

//  qsizetype QCborArray::ConstIterator::operator-(ConstIterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QCborArray13ConstIteratormiES0_(
    const QCborArray::ConstIterator *self,
    const QCborArray::ConstIterator *j) {
  return self->operator-(*j);
}



//  bool operator==(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN10QCborArray13ConstIteratorES2_(
    const QCborArray::ConstIterator *lhs,
    const QCborArray::ConstIterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN10QCborArray13ConstIteratorES2_(
    const QCborArray::ConstIterator *lhs,
    const QCborArray::ConstIterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN10QCborArray13ConstIteratorES2_(
    const QCborArray::ConstIterator *lhs,
    const QCborArray::ConstIterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN10QCborArray13ConstIteratorES2_(
    const QCborArray::ConstIterator *lhs,
    const QCborArray::ConstIterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN10QCborArray13ConstIteratorES2_(
    const QCborArray::ConstIterator *lhs,
    const QCborArray::ConstIterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const ConstIterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN10QCborArray13ConstIteratorES2_(
    const QCborArray::ConstIterator *lhs,
    const QCborArray::ConstIterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  QCborArray::ConstIterator::~ConstIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCborArray13ConstIteratorD1Ev(
    QCborArray::ConstIterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.


//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCborArray::ConstIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCborArray_ConstIterator() {
  return new QMetaType(QMetaType::fromType<QCborArray::ConstIterator>());
}

#include <QtCore/qcborarray.h>
#include <QtCore/qnumeric.h>
#include <type_traits>

//  Looks where an iterator stands in the QCborArray it was taken from,
//  as Qt's own '-' counts it, and points it at the QCborArray as it is
//  now. Gives the place, or -1 where the place 'offset' from it holds
//  no value of the QCborArray; 'extra' 1 lets the end count. Nothing is read
//  before the place is found. Written by hand on 2026-12-18.
extern "C" Q_DECL_EXPORT
long long ritual_cute_cbor_array_const_iterator_find(
    QCborArray::ConstIterator *self,
    QCborArray *box,
    long long offset,
    long long extra) {
  static_assert(
      std::is_trivially_destructible<QCborArray::ConstIterator>::value,
      "removed without reading its container");
  const QCborArray::ConstIterator first = box->constBegin();
  const qsizetype place = *self - first;
  qsizetype at = 0;
  if (qAddOverflow<qsizetype>(place, offset, &at) || at < 0
      || at >= box->size() + extra)
    return -1;
  *self = first + place;
  return place;
}
