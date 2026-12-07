//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcbormap.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcbormap.h>
#include <QtCore/qcborvalue.h>
#include <QtCore/qcompare.h>
#include <QtCore/QCborMap>

//  QCborMap::Iterator::Iterator(QCborContainerPrivate *dd, qsizetype ii)
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratorC1EP21QCborContainerPrivatex(
    QCborContainerPrivate *dd,
    qsizetype ii) {
  return new QCborMap::Iterator(dd, ii);
}

//  QCborMap::Iterator::Iterator()
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratorC1Ev() {
  return new QCborMap::Iterator();
}

//  QCborMap::Iterator::Iterator(const Iterator &a0)
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratorC1ERKS0_(
    const QCborMap::Iterator *a0) {
  return new QCborMap::Iterator(*a0);
}

//  QCborMap::Iterator::~Iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCborMap8IteratorD1Ev(QCborMap::Iterator *self) {
  delete self;
}

//  Iterator &QCborMap::Iterator::operator=(const Iterator &other)
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratoraSERKS0_(
    QCborMap::Iterator *self,
    const QCborMap::Iterator *other) {
  return &(self->operator=(*other));
}

//  value_type QCborMap::Iterator::operator*() const
extern "C" Q_DECL_EXPORT
QCborMap::Iterator::value_type *ritual_ZNK8QCborMap8IteratordeEv(
    const QCborMap::Iterator *self) {
  return new QCborMap::Iterator::value_type(self->operator*());
}

//  value_type QCborMap::Iterator::operator[](qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborMap::Iterator::value_type *ritual_ZNK8QCborMap8IteratorixEx(
    const QCborMap::Iterator *self,
    qsizetype j) {
  return new QCborMap::Iterator::value_type(self->operator[](j));
}

//  QCborValueRef *QCborMap::Iterator::operator->()
extern "C" Q_DECL_EXPORT
QCborValueRef *ritual_ZN8QCborMap8IteratorptEv(QCborMap::Iterator *self) {
  return self->operator->();
}

//  const QCborValueConstRef *QCborMap::Iterator::operator->() const
extern "C" Q_DECL_EXPORT
const QCborValueConstRef *ritual_ZNK8QCborMap8IteratorptEv(
    const QCborMap::Iterator *self) {
  return self->operator->();
}

//  QCborValue QCborMap::Iterator::key() const
extern "C" Q_DECL_EXPORT
QCborValue *ritual_ZNK8QCborMap8Iterator3keyEv(
    const QCborMap::Iterator *self) {
  return new QCborValue(self->key());
}

//  QCborValueConstRef QCborMap::Iterator::keyRef() const
extern "C" Q_DECL_EXPORT
QCborValueConstRef *ritual_ZNK8QCborMap8Iterator6keyRefEv(
    const QCborMap::Iterator *self) {
  return new QCborValueConstRef(self->keyRef());
}

//  QCborValueRef QCborMap::Iterator::value() const
extern "C" Q_DECL_EXPORT
QCborValueRef *ritual_ZNK8QCborMap8Iterator5valueEv(
    const QCborMap::Iterator *self) {
  return new QCborValueRef(self->value());
}

//  Iterator &QCborMap::Iterator::operator++()
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratorppEv(
    QCborMap::Iterator *self) {
  return &(self->operator++());
}

//  Iterator QCborMap::Iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratorppEi(
    QCborMap::Iterator *self,
    int a0) {
  return new QCborMap::Iterator(self->operator++(a0));
}

//  Iterator &QCborMap::Iterator::operator--()
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratormmEv(
    QCborMap::Iterator *self) {
  return &(self->operator--());
}

//  Iterator QCborMap::Iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZN8QCborMap8IteratormmEi(
    QCborMap::Iterator *self,
    int a0) {
  return new QCborMap::Iterator(self->operator--(a0));
}

//  Iterator &QCborMap::Iterator::operator+=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCborMap8IteratorpLEx(QCborMap::Iterator *self, qsizetype j) {
  self->operator+=(j);
}

//  Iterator &QCborMap::Iterator::operator-=(qsizetype j)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCborMap8IteratormIEx(QCborMap::Iterator *self, qsizetype j) {
  self->operator-=(j);
}

//  Iterator QCborMap::Iterator::operator+(qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZNK8QCborMap8IteratorplEx(
    const QCborMap::Iterator *self,
    qsizetype j) {
  return new QCborMap::Iterator(self->operator+(j));
}

//  Iterator QCborMap::Iterator::operator-(qsizetype j) const
extern "C" Q_DECL_EXPORT
QCborMap::Iterator *ritual_ZNK8QCborMap8IteratormiEx(
    const QCborMap::Iterator *self,
    qsizetype j) {
  return new QCborMap::Iterator(self->operator-(j));
}

//  qsizetype QCborMap::Iterator::operator-(Iterator j) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK8QCborMap8IteratormiES0_(
    const QCborMap::Iterator *self,
    const QCborMap::Iterator *j) {
  return self->operator-(*j);
}

//  bool QCborMap::Iterator::comparesEqual_helper(const Iterator &lhs, const
//      Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QCborMap8Iterator20comparesEqual_helperERKS0_S2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return QCborMap::Iterator::comparesEqual_helper(*lhs, *rhs);
}

//  bool QCborMap::Iterator::comparesEqual_helper(const Iterator &lhs, const
//      ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QCborMap8Iterator20comparesEqual_helperERKS0_RKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return QCborMap::Iterator::comparesEqual_helper(*lhs, *rhs);
}

//  Qt::strong_ordering QCborMap::Iterator::compareThreeWay_helper(const
//      Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
Qt::strong_ordering *ritual_ZN8QCborMap8Iterator22compareThreeWay_helperERKS0_S2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return new Qt::strong_ordering(
      QCborMap::Iterator::compareThreeWay_helper(
          *lhs,
          *rhs));
}

//  Qt::strong_ordering QCborMap::Iterator::compareThreeWay_helper(const
//      Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
Qt::strong_ordering *ritual_ZN8QCborMap8Iterator22compareThreeWay_helperERKS0_RKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return new Qt::strong_ordering(
      QCborMap::Iterator::compareThreeWay_helper(
          *lhs,
          *rhs));
}

//  bool operator==(const Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN8QCborMap8IteratorES2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN8QCborMap8IteratorES2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN8QCborMap8IteratorES2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN8QCborMap8IteratorES2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN8QCborMap8IteratorES2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const Iterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN8QCborMap8IteratorES2_(
    const QCborMap::Iterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN8QCborMap8IteratorERKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN8QCborMap8IteratorERKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN8QCborMap8IteratorERKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN8QCborMap8IteratorERKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN8QCborMap8IteratorERKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const Iterator &lhs, const ConstIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN8QCborMap8IteratorERKNS_13ConstIteratorE(
    const QCborMap::Iterator *lhs,
    const QCborMap::ConstIterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const ConstIterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN8QCborMap13ConstIteratorERKNS_8IteratorE(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ConstIterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN8QCborMap13ConstIteratorERKNS_8IteratorE(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const ConstIterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN8QCborMap13ConstIteratorERKNS_8IteratorE(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const ConstIterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN8QCborMap13ConstIteratorERKNS_8IteratorE(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const ConstIterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN8QCborMap13ConstIteratorERKNS_8IteratorE(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const ConstIterator &lhs, const Iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN8QCborMap13ConstIteratorERKNS_8IteratorE(
    const QCborMap::ConstIterator *lhs,
    const QCborMap::Iterator *rhs) {
  return operator>=(*lhs, *rhs);
}

//  a QCborMap::Iterator::value_type a ritual of QCborMap::Iterator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCborMap_Iterator__QCborMap_Iterator_value_type(
    QCborMap::Iterator::value_type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QCborValueRef QCborMap::Iterator::item
extern "C" Q_DECL_EXPORT
QCborValueRef *ritual_get_8QCborMap8Iterator4item(QCborMap::Iterator *self) {
  return &self->item;
}

//  writes the data member QCborValueRef QCborMap::Iterator::item
extern "C" Q_DECL_EXPORT
void ritual_set_8QCborMap8Iterator4item(
    QCborMap::Iterator *self,
    const QCborValueRef *value) {
  self->item = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCborMap::Iterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCborMap_Iterator() {
  return new QMetaType(QMetaType::fromType<QCborMap::Iterator>());
}
