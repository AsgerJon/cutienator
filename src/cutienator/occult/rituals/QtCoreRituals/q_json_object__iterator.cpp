//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qjsonobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qmetatype.h>

//  QJsonObject::iterator::iterator()
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratorC1Ev() {
  return new QJsonObject::iterator();
}

//  QJsonObject::iterator::iterator(QJsonObject *obj, qsizetype index)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratorC1EPS_x(
    QJsonObject *obj,
    qsizetype index) {
  return new QJsonObject::iterator(obj, index);
}

//  QJsonObject::iterator::iterator(const iterator &other)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratorC1ERKS0_(
    const QJsonObject::iterator *other) {
  return new QJsonObject::iterator(*other);
}

//  iterator &QJsonObject::iterator::operator=(const iterator &other)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratoraSERKS0_(
    QJsonObject::iterator *self,
    const QJsonObject::iterator *other) {
  return &(self->operator=(*other));
}

//  QString QJsonObject::iterator::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QJsonObject8iterator3keyEv(
    const QJsonObject::iterator *self) {
  return new QString(self->key());
}

//  QAnyStringView QJsonObject::iterator::keyView() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QJsonObject8iterator7keyViewEv(
    const QJsonObject::iterator *self) {
  return new QString(self->keyView().toString());
}

//  QJsonValueRef QJsonObject::iterator::value() const
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZNK11QJsonObject8iterator5valueEv(
    const QJsonObject::iterator *self) {
  return new QJsonValueRef(self->value());
}

//  QJsonValueRef QJsonObject::iterator::operator*() const
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZNK11QJsonObject8iteratordeEv(
    const QJsonObject::iterator *self) {
  return new QJsonValueRef(self->operator*());
}

//  const QJsonValueConstRef *QJsonObject::iterator::operator->() const
extern "C" Q_DECL_EXPORT
const QJsonValueConstRef *ritual_ZNK11QJsonObject8iteratorptEv(
    const QJsonObject::iterator *self) {
  return self->operator->();
}

//  QJsonValueRef *QJsonObject::iterator::operator->()
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZN11QJsonObject8iteratorptEv(
    QJsonObject::iterator *self) {
  return self->operator->();
}

//  QJsonValueRef QJsonObject::iterator::operator[](qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZNK11QJsonObject8iteratorixEx(
    const QJsonObject::iterator *self,
    qsizetype j) {
  return new QJsonValueRef(self->operator[](j));
}

//  iterator &QJsonObject::iterator::operator++()
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratorppEv(
    QJsonObject::iterator *self) {
  return &(self->operator++());
}

//  iterator QJsonObject::iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratorppEi(
    QJsonObject::iterator *self,
    int a0) {
  return new QJsonObject::iterator(self->operator++(a0));
}

//  iterator &QJsonObject::iterator::operator--()
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratormmEv(
    QJsonObject::iterator *self) {
  return &(self->operator--());
}

//  iterator QJsonObject::iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject8iteratormmEi(
    QJsonObject::iterator *self,
    int a0) {
  return new QJsonObject::iterator(self->operator--(a0));
}

//  iterator QJsonObject::iterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZNK11QJsonObject8iteratorplEx(
    const QJsonObject::iterator *self,
    qsizetype j) {
  return new QJsonObject::iterator(self->operator+(j));
}

//  iterator QJsonObject::iterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZNK11QJsonObject8iteratormiEx(
    const QJsonObject::iterator *self,
    qsizetype j) {
  return new QJsonObject::iterator(self->operator-(j));
}

//  iterator &QJsonObject::iterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject8iteratorpLEx(
    QJsonObject::iterator *self,
    qsizetype j) {
  self->operator+=(j);
}

//  iterator &QJsonObject::iterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject8iteratormIEx(
    QJsonObject::iterator *self,
    qsizetype j) {
  self->operator-=(j);
}

//  qsizetype QJsonObject::iterator::operator-(iterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QJsonObject8iteratormiES0_(
    const QJsonObject::iterator *self,
    const QJsonObject::iterator *j) {
  return self->operator-(*j);
}

//  bool operator==(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN11QJsonObject8iteratorES2_(
    const QJsonObject::iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN11QJsonObject8iteratorES2_(
    const QJsonObject::iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN11QJsonObject8iteratorES2_(
    const QJsonObject::iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN11QJsonObject8iteratorES2_(
    const QJsonObject::iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN11QJsonObject8iteratorES2_(
    const QJsonObject::iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN11QJsonObject8iteratorES2_(
    const QJsonObject::iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN11QJsonObject8iteratorERKNS_14const_iteratorE(
    const QJsonObject::iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN11QJsonObject8iteratorERKNS_14const_iteratorE(
    const QJsonObject::iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN11QJsonObject8iteratorERKNS_14const_iteratorE(
    const QJsonObject::iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN11QJsonObject8iteratorERKNS_14const_iteratorE(
    const QJsonObject::iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN11QJsonObject8iteratorERKNS_14const_iteratorE(
    const QJsonObject::iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN11QJsonObject8iteratorERKNS_14const_iteratorE(
    const QJsonObject::iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN11QJsonObject14const_iteratorERKNS_8iteratorE(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN11QJsonObject14const_iteratorERKNS_8iteratorE(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN11QJsonObject14const_iteratorERKNS_8iteratorE(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN11QJsonObject14const_iteratorERKNS_8iteratorE(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN11QJsonObject14const_iteratorERKNS_8iteratorE(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const const_iterator &lhs, const iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN11QJsonObject14const_iteratorERKNS_8iteratorE(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  QJsonObject::iterator::~iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject8iteratorD1Ev(QJsonObject::iterator *self) {
  delete self;
}

//  the QMetaType of QJsonObject::iterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonObject_iterator() {
  return new QMetaType(QMetaType::fromType<QJsonObject::iterator>());
}

#include <QtCore/qjsonobject.h>
#include <QtCore/qnumeric.h>
#include <type_traits>

//  Looks where an iterator stands in the QJsonObject it was taken from,
//  as Qt's own '-' counts it, and points it at the QJsonObject as it is
//  now. Gives the place, or -1 where the place 'offset' from it holds
//  no pair of the QJsonObject; 'extra' 1 lets the end count. Nothing is read
//  before the place is found. Written by hand on 2026-12-18.
extern "C" Q_DECL_EXPORT
long long ritual_cute_json_object_iterator_find(
    QJsonObject::iterator *self,
    QJsonObject *box,
    long long offset,
    long long extra) {
  static_assert(
      std::is_trivially_destructible<QJsonObject::iterator>::value,
      "removed without reading its container");
  const QJsonObject::iterator first = box->begin();
  const qsizetype place = *self - first;
  qsizetype at = 0;
  if (qAddOverflow<qsizetype>(place, offset, &at) || at < 0
      || at >= box->size() + extra)
    return -1;
  *self = first + place;
  return place;
}
