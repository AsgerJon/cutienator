//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonarray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qmetatype.h>

//  QJsonArray::iterator::iterator()
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratorC1Ev() {
  return new QJsonArray::iterator();
}

//  QJsonArray::iterator::iterator(QJsonArray *array, qsizetype index)
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratorC1EPS_x(
    QJsonArray *array,
    qsizetype index) {
  return new QJsonArray::iterator(array, index);
}

//  QJsonArray::iterator::iterator(const iterator &other)
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratorC1ERKS0_(
    const QJsonArray::iterator *other) {
  return new QJsonArray::iterator(*other);
}

//  iterator &QJsonArray::iterator::operator=(const iterator &other)
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratoraSERKS0_(
    QJsonArray::iterator *self,
    const QJsonArray::iterator *other) {
  return &(self->operator=(*other));
}

//  QJsonValueRef QJsonArray::iterator::operator*() const
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZNK10QJsonArray8iteratordeEv(
    const QJsonArray::iterator *self) {
  return new QJsonValueRef(self->operator*());
}

//  const QJsonValueConstRef *QJsonArray::iterator::operator->() const
extern "C" Q_DECL_EXPORT
const QJsonValueConstRef *ritual_ZNK10QJsonArray8iteratorptEv(
    const QJsonArray::iterator *self) {
  return self->operator->();
}

//  QJsonValueRef *QJsonArray::iterator::operator->()
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZN10QJsonArray8iteratorptEv(
    QJsonArray::iterator *self) {
  return self->operator->();
}

//  QJsonValueRef QJsonArray::iterator::operator[](qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZNK10QJsonArray8iteratorixEx(
    const QJsonArray::iterator *self,
    qsizetype j) {
  return new QJsonValueRef(self->operator[](j));
}

//  iterator &QJsonArray::iterator::operator++()
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratorppEv(
    QJsonArray::iterator *self) {
  return &(self->operator++());
}

//  iterator QJsonArray::iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratorppEi(
    QJsonArray::iterator *self,
    int a0) {
  return new QJsonArray::iterator(self->operator++(a0));
}

//  iterator &QJsonArray::iterator::operator--()
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratormmEv(
    QJsonArray::iterator *self) {
  return &(self->operator--());
}

//  iterator QJsonArray::iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZN10QJsonArray8iteratormmEi(
    QJsonArray::iterator *self,
    int a0) {
  return new QJsonArray::iterator(self->operator--(a0));
}

//  iterator &QJsonArray::iterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QJsonArray8iteratorpLEx(
    QJsonArray::iterator *self,
    qsizetype j) {
  self->operator+=(j);
}

//  iterator &QJsonArray::iterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QJsonArray8iteratormIEx(
    QJsonArray::iterator *self,
    qsizetype j) {
  self->operator-=(j);
}

//  iterator QJsonArray::iterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZNK10QJsonArray8iteratorplEx(
    const QJsonArray::iterator *self,
    qsizetype j) {
  return new QJsonArray::iterator(self->operator+(j));
}

//  iterator QJsonArray::iterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonArray::iterator *ritual_ZNK10QJsonArray8iteratormiEx(
    const QJsonArray::iterator *self,
    qsizetype j) {
  return new QJsonArray::iterator(self->operator-(j));
}

//  qsizetype QJsonArray::iterator::operator-(iterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QJsonArray8iteratormiES0_(
    const QJsonArray::iterator *self,
    const QJsonArray::iterator *j) {
  return self->operator-(*j);
}

//  bool operator==(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN10QJsonArray8iteratorES2_(
    const QJsonArray::iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN10QJsonArray8iteratorES2_(
    const QJsonArray::iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN10QJsonArray8iteratorES2_(
    const QJsonArray::iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN10QJsonArray8iteratorES2_(
    const QJsonArray::iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN10QJsonArray8iteratorES2_(
    const QJsonArray::iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN10QJsonArray8iteratorES2_(
    const QJsonArray::iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN10QJsonArray8iteratorERKNS_14const_iteratorE(
    const QJsonArray::iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN10QJsonArray8iteratorERKNS_14const_iteratorE(
    const QJsonArray::iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN10QJsonArray8iteratorERKNS_14const_iteratorE(
    const QJsonArray::iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN10QJsonArray8iteratorERKNS_14const_iteratorE(
    const QJsonArray::iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN10QJsonArray8iteratorERKNS_14const_iteratorE(
    const QJsonArray::iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN10QJsonArray8iteratorERKNS_14const_iteratorE(
    const QJsonArray::iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN10QJsonArray14const_iteratorERKNS_8iteratorE(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN10QJsonArray14const_iteratorERKNS_8iteratorE(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN10QJsonArray14const_iteratorERKNS_8iteratorE(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN10QJsonArray14const_iteratorERKNS_8iteratorE(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN10QJsonArray14const_iteratorERKNS_8iteratorE(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN10QJsonArray14const_iteratorERKNS_8iteratorE(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  QJsonArray::iterator::~iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QJsonArray8iteratorD1Ev(QJsonArray::iterator *self) {
  delete self;
}

//  the QMetaType of QJsonArray::iterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonArray_iterator() {
  return new QMetaType(QMetaType::fromType<QJsonArray::iterator>());
}

#include <QtCore/qjsonarray.h>
#include <QtCore/qnumeric.h>
#include <type_traits>

//  Looks where an iterator stands in the QJsonArray it was taken from,
//  as Qt's own '-' counts it, and points it at the QJsonArray as it is
//  now. Gives the place, or -1 where the place 'offset' from it holds
//  no value of the QJsonArray; 'extra' 1 lets the end count. Nothing is read
//  before the place is found. Written by hand on 2026-12-18.
extern "C" Q_DECL_EXPORT
long long ritual_cute_json_array_iterator_find(
    QJsonArray::iterator *self,
    QJsonArray *box,
    long long offset,
    long long extra) {
  static_assert(
      std::is_trivially_destructible<QJsonArray::iterator>::value,
      "removed without reading its container");
  const QJsonArray::iterator first = box->begin();
  const qsizetype place = *self - first;
  qsizetype at = 0;
  if (qAddOverflow<qsizetype>(place, offset, &at) || at < 0
      || at >= box->size() + extra)
    return -1;
  *self = first + place;
  return place;
}
