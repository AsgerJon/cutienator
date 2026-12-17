//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qjsonobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qmetatype.h>

//  QJsonObject::const_iterator::const_iterator()
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratorC1Ev() {
  return new QJsonObject::const_iterator();
}

//  QJsonObject::const_iterator::const_iterator(const QJsonObject *obj,
//      qsizetype index)
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratorC1EPKS_x(
    const QJsonObject *obj,
    qsizetype index) {
  return new QJsonObject::const_iterator(obj, index);
}

//  QJsonObject::const_iterator::const_iterator(const iterator &other)
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratorC1ERKNS_8iteratorE(
    const QJsonObject::iterator *other) {
  return new QJsonObject::const_iterator(*other);
}

//  QJsonObject::const_iterator::const_iterator(const const_iterator &other)
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratorC1ERKS0_(
    const QJsonObject::const_iterator *other) {
  return new QJsonObject::const_iterator(*other);
}

//  const_iterator &QJsonObject::const_iterator::operator=(const
//      const_iterator &other)
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratoraSERKS0_(
    QJsonObject::const_iterator *self,
    const QJsonObject::const_iterator *other) {
  return &(self->operator=(*other));
}

//  QString QJsonObject::const_iterator::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QJsonObject14const_iterator3keyEv(
    const QJsonObject::const_iterator *self) {
  return new QString(self->key());
}

//  QAnyStringView QJsonObject::const_iterator::keyView() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QJsonObject14const_iterator7keyViewEv(
    const QJsonObject::const_iterator *self) {
  return new QString(self->keyView().toString());
}

//  QJsonValueConstRef QJsonObject::const_iterator::value() const
extern "C" Q_DECL_EXPORT
QJsonValueConstRef *ritual_ZNK11QJsonObject14const_iterator5valueEv(
    const QJsonObject::const_iterator *self) {
  return new QJsonValueConstRef(self->value());
}

//  const QJsonValueConstRef QJsonObject::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QJsonValueConstRef *ritual_ZNK11QJsonObject14const_iteratordeEv(
    const QJsonObject::const_iterator *self) {
  return new QJsonValueConstRef(self->operator*());
}

//  const QJsonValueConstRef *QJsonObject::const_iterator::operator->() const
extern "C" Q_DECL_EXPORT
const QJsonValueConstRef *ritual_ZNK11QJsonObject14const_iteratorptEv(
    const QJsonObject::const_iterator *self) {
  return self->operator->();
}

//  QJsonValueConstRef QJsonObject::const_iterator::operator[](qsizetype j)
//      const
extern "C" Q_DECL_EXPORT
QJsonValueConstRef *ritual_ZNK11QJsonObject14const_iteratorixEx(
    const QJsonObject::const_iterator *self,
    qsizetype j) {
  return new QJsonValueConstRef(self->operator[](j));
}

//  const_iterator &QJsonObject::const_iterator::operator++()
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratorppEv(
    QJsonObject::const_iterator *self) {
  return &(self->operator++());
}

//  const_iterator QJsonObject::const_iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratorppEi(
    QJsonObject::const_iterator *self,
    int a0) {
  return new QJsonObject::const_iterator(self->operator++(a0));
}

//  const_iterator &QJsonObject::const_iterator::operator--()
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratormmEv(
    QJsonObject::const_iterator *self) {
  return &(self->operator--());
}

//  const_iterator QJsonObject::const_iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZN11QJsonObject14const_iteratormmEi(
    QJsonObject::const_iterator *self,
    int a0) {
  return new QJsonObject::const_iterator(self->operator--(a0));
}

//  const_iterator QJsonObject::const_iterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject14const_iteratorplEx(
    const QJsonObject::const_iterator *self,
    qsizetype j) {
  return new QJsonObject::const_iterator(self->operator+(j));
}

//  const_iterator QJsonObject::const_iterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject14const_iteratormiEx(
    const QJsonObject::const_iterator *self,
    qsizetype j) {
  return new QJsonObject::const_iterator(self->operator-(j));
}

//  const_iterator &QJsonObject::const_iterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject14const_iteratorpLEx(
    QJsonObject::const_iterator *self,
    qsizetype j) {
  self->operator+=(j);
}

//  const_iterator &QJsonObject::const_iterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject14const_iteratormIEx(
    QJsonObject::const_iterator *self,
    qsizetype j) {
  self->operator-=(j);
}

//  qsizetype QJsonObject::const_iterator::operator-(const_iterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QJsonObject14const_iteratormiES0_(
    const QJsonObject::const_iterator *self,
    const QJsonObject::const_iterator *j) {
  return self->operator-(*j);
}

//  bool operator==(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN11QJsonObject14const_iteratorES2_(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN11QJsonObject14const_iteratorES2_(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN11QJsonObject14const_iteratorES2_(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN11QJsonObject14const_iteratorES2_(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN11QJsonObject14const_iteratorES2_(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN11QJsonObject14const_iteratorES2_(
    const QJsonObject::const_iterator *lhs,
    const QJsonObject::const_iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  QJsonObject::const_iterator::~const_iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject14const_iteratorD1Ev(
    QJsonObject::const_iterator *self) {
  delete self;
}

//  the QMetaType of QJsonObject::const_iterator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonObject_const_iterator() {
  return new QMetaType(QMetaType::fromType<QJsonObject::const_iterator>());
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
long long ritual_cute_json_object_const_iterator_find(
    QJsonObject::const_iterator *self,
    QJsonObject *box,
    long long offset,
    long long extra) {
  static_assert(
      std::is_trivially_destructible<QJsonObject::const_iterator>::value,
      "removed without reading its container");
  const QJsonObject::const_iterator first = box->constBegin();
  const qsizetype place = *self - first;
  qsizetype at = 0;
  if (qAddOverflow<qsizetype>(place, offset, &at) || at < 0
      || at >= box->size() + extra)
    return -1;
  *self = first + place;
  return place;
}
