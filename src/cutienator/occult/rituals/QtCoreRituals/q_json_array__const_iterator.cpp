//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonarray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qcompare.h>

//  QJsonArray::const_iterator::const_iterator()
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratorC1Ev() {
  return new QJsonArray::const_iterator();
}

//  QJsonArray::const_iterator::const_iterator(const QJsonArray *array,
//      qsizetype index)
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratorC1EPKS_x(
    const QJsonArray *array,
    qsizetype index) {
  return new QJsonArray::const_iterator(array, index);
}

//  QJsonArray::const_iterator::const_iterator(const iterator &o)
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratorC1ERKNS_8iteratorE(
    const QJsonArray::iterator *o) {
  return new QJsonArray::const_iterator(*o);
}

//  QJsonArray::const_iterator::const_iterator(const const_iterator &other)
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratorC1ERKS0_(
    const QJsonArray::const_iterator *other) {
  return new QJsonArray::const_iterator(*other);
}

//  const_iterator &QJsonArray::const_iterator::operator=(const
//      const_iterator &other)
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratoraSERKS0_(
    QJsonArray::const_iterator *self,
    const QJsonArray::const_iterator *other) {
  return &(self->operator=(*other));
}

//  const QJsonValueConstRef QJsonArray::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QJsonValueConstRef *ritual_ZNK10QJsonArray14const_iteratordeEv(
    const QJsonArray::const_iterator *self) {
  return new QJsonValueConstRef(self->operator*());
}

//  const QJsonValueConstRef *QJsonArray::const_iterator::operator->() const
extern "C" Q_DECL_EXPORT
const QJsonValueConstRef *ritual_ZNK10QJsonArray14const_iteratorptEv(
    const QJsonArray::const_iterator *self) {
  return self->operator->();
}

//  QJsonValueConstRef QJsonArray::const_iterator::operator[](qsizetype j)
//      const
extern "C" Q_DECL_EXPORT
QJsonValueConstRef *ritual_ZNK10QJsonArray14const_iteratorixEx(
    const QJsonArray::const_iterator *self,
    qsizetype j) {
  return new QJsonValueConstRef(self->operator[](j));
}

//  const_iterator &QJsonArray::const_iterator::operator++()
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratorppEv(
    QJsonArray::const_iterator *self) {
  return &(self->operator++());
}

//  const_iterator QJsonArray::const_iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratorppEi(
    QJsonArray::const_iterator *self,
    int a0) {
  return new QJsonArray::const_iterator(self->operator++(a0));
}

//  const_iterator &QJsonArray::const_iterator::operator--()
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratormmEv(
    QJsonArray::const_iterator *self) {
  return &(self->operator--());
}

//  const_iterator QJsonArray::const_iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZN10QJsonArray14const_iteratormmEi(
    QJsonArray::const_iterator *self,
    int a0) {
  return new QJsonArray::const_iterator(self->operator--(a0));
}

//  const_iterator &QJsonArray::const_iterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QJsonArray14const_iteratorpLEx(
    QJsonArray::const_iterator *self,
    qsizetype j) {
  self->operator+=(j);
}

//  const_iterator &QJsonArray::const_iterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QJsonArray14const_iteratormIEx(
    QJsonArray::const_iterator *self,
    qsizetype j) {
  self->operator-=(j);
}

//  const_iterator QJsonArray::const_iterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZNK10QJsonArray14const_iteratorplEx(
    const QJsonArray::const_iterator *self,
    qsizetype j) {
  return new QJsonArray::const_iterator(self->operator+(j));
}

//  const_iterator QJsonArray::const_iterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QJsonArray::const_iterator *ritual_ZNK10QJsonArray14const_iteratormiEx(
    const QJsonArray::const_iterator *self,
    qsizetype j) {
  return new QJsonArray::const_iterator(self->operator-(j));
}

//  qsizetype QJsonArray::const_iterator::operator-(const_iterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QJsonArray14const_iteratormiES0_(
    const QJsonArray::const_iterator *self,
    const QJsonArray::const_iterator *j) {
  return self->operator-(*j);
}

//  bool QJsonArray::const_iterator::comparesEqual_helper(const
//      const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QJsonArray14const_iterator20comparesEqual_helperERKS0_S2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return QJsonArray::const_iterator::comparesEqual_helper(*lhs, *rhs);
}

//  Qt::strong_ordering
//      QJsonArray::const_iterator::compareThreeWay_helper(const
//      const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
Qt::strong_ordering *ritual_ZN10QJsonArray14const_iterator22compareThreeWay_helperERKS0_S2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return new Qt::strong_ordering(
      QJsonArray::const_iterator::compareThreeWay_helper(
          *lhs,
          *rhs));
}

//  bool operator==(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN10QJsonArray14const_iteratorES2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN10QJsonArray14const_iteratorES2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN10QJsonArray14const_iteratorES2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN10QJsonArray14const_iteratorES2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN10QJsonArray14const_iteratorES2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN10QJsonArray14const_iteratorES2_(
    const QJsonArray::const_iterator *lhs,
    const QJsonArray::const_iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  QJsonArray::const_iterator::~const_iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QJsonArray14const_iteratorD1Ev(
    QJsonArray::const_iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QJsonValueConstRef QJsonArray::const_iterator::item
extern "C" Q_DECL_EXPORT
QJsonValueConstRef *ritual_get_10QJsonArray14const_iterator4item(
    QJsonArray::const_iterator *self) {
  return &self->item;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJsonArray::const_iterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonArray_const_iterator() {
  return new QMetaType(QMetaType::fromType<QJsonArray::const_iterator>());
}
