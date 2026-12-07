//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcompare.h>
#include <QtCore/qflags.h>

//  bool operator==(partial_ordering lhs,
//      QtPrivate::CompareAgainstLiteralZero a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqENS_16partial_orderingEN9QtPrivate25CompareAgainstLiteralZeroE(
    const Qt::partial_ordering *lhs,
    const QtPrivate::CompareAgainstLiteralZero *a1) {
  return operator==(*lhs, *a1);
}

//  bool operator!=(partial_ordering lhs,
//      QtPrivate::CompareAgainstLiteralZero a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneENS_16partial_orderingEN9QtPrivate25CompareAgainstLiteralZeroE(
    const Qt::partial_ordering *lhs,
    const QtPrivate::CompareAgainstLiteralZero *a1) {
  return operator!=(*lhs, *a1);
}

//  bool operator<(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero
//      a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtltENS_16partial_orderingEN9QtPrivate25CompareAgainstLiteralZeroE(
    const Qt::partial_ordering *lhs,
    const QtPrivate::CompareAgainstLiteralZero *a1) {
  return operator<(*lhs, *a1);
}

//  bool operator<=(partial_ordering lhs,
//      QtPrivate::CompareAgainstLiteralZero a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtleENS_16partial_orderingEN9QtPrivate25CompareAgainstLiteralZeroE(
    const Qt::partial_ordering *lhs,
    const QtPrivate::CompareAgainstLiteralZero *a1) {
  return operator<=(*lhs, *a1);
}

//  bool operator>(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero
//      a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtgtENS_16partial_orderingEN9QtPrivate25CompareAgainstLiteralZeroE(
    const Qt::partial_ordering *lhs,
    const QtPrivate::CompareAgainstLiteralZero *a1) {
  return operator>(*lhs, *a1);
}

//  bool operator>=(partial_ordering lhs,
//      QtPrivate::CompareAgainstLiteralZero a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtgeENS_16partial_orderingEN9QtPrivate25CompareAgainstLiteralZeroE(
    const Qt::partial_ordering *lhs,
    const QtPrivate::CompareAgainstLiteralZero *a1) {
  return operator>=(*lhs, *a1);
}

//  bool operator==(QtPrivate::CompareAgainstLiteralZero a0, partial_ordering
//      rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqEN9QtPrivate25CompareAgainstLiteralZeroENS_16partial_orderingE(
    const QtPrivate::CompareAgainstLiteralZero *a0,
    const Qt::partial_ordering *rhs) {
  return operator==(*a0, *rhs);
}

//  bool operator!=(QtPrivate::CompareAgainstLiteralZero a0, partial_ordering
//      rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneEN9QtPrivate25CompareAgainstLiteralZeroENS_16partial_orderingE(
    const QtPrivate::CompareAgainstLiteralZero *a0,
    const Qt::partial_ordering *rhs) {
  return operator!=(*a0, *rhs);
}

//  bool operator<(QtPrivate::CompareAgainstLiteralZero a0, partial_ordering
//      rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtltEN9QtPrivate25CompareAgainstLiteralZeroENS_16partial_orderingE(
    const QtPrivate::CompareAgainstLiteralZero *a0,
    const Qt::partial_ordering *rhs) {
  return operator<(*a0, *rhs);
}

//  bool operator<=(QtPrivate::CompareAgainstLiteralZero a0, partial_ordering
//      rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtleEN9QtPrivate25CompareAgainstLiteralZeroENS_16partial_orderingE(
    const QtPrivate::CompareAgainstLiteralZero *a0,
    const Qt::partial_ordering *rhs) {
  return operator<=(*a0, *rhs);
}

//  bool operator>(QtPrivate::CompareAgainstLiteralZero a0, partial_ordering
//      rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtgtEN9QtPrivate25CompareAgainstLiteralZeroENS_16partial_orderingE(
    const QtPrivate::CompareAgainstLiteralZero *a0,
    const Qt::partial_ordering *rhs) {
  return operator>(*a0, *rhs);
}

//  bool operator>=(QtPrivate::CompareAgainstLiteralZero a0, partial_ordering
//      rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtgeEN9QtPrivate25CompareAgainstLiteralZeroENS_16partial_orderingE(
    const QtPrivate::CompareAgainstLiteralZero *a0,
    const Qt::partial_ordering *rhs) {
  return operator>=(*a0, *rhs);
}

//  bool operator==(partial_ordering lhs, partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqENS_16partial_orderingES0_(
    const Qt::partial_ordering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(partial_ordering lhs, partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneENS_16partial_orderingES0_(
    const Qt::partial_ordering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator!=(*lhs, *rhs);
}

//  Qt::partial_ordering::partial_ordering(QtPrivate::Ordering order)
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_ZN2Qt16partial_orderingC1EN9QtPrivate8OrderingE(
    QtPrivate::Ordering order) {
  return new Qt::partial_ordering(order);
}

//  Qt::partial_ordering::partial_ordering(QtPrivate::Uncomparable order)
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_ZN2Qt16partial_orderingC1EN9QtPrivate12UncomparableE(
    QtPrivate::Uncomparable order) {
  return new Qt::partial_ordering(order);
}

//  bool Qt::partial_ordering::isOrdered() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK2Qt16partial_ordering9isOrderedEv(
    const Qt::partial_ordering *self) {
  return self->isOrdered();
}

//  Qt::partial_ordering::~partial_ordering()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt16partial_orderingD1Ev(Qt::partial_ordering *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt::partial_ordering::partial_ordering(const Qt::partial_ordering &other)
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_ZN2Qt16partial_orderingC1ERKS0_(
    const Qt::partial_ordering *other) {
  return new Qt::partial_ordering(*other);
}

//  reads the data member QtPrivate::CompareUnderlyingType
//      Qt::partial_ordering::m_order
extern "C" Q_DECL_EXPORT
QtPrivate::CompareUnderlyingType ritual_get_2Qt16partial_ordering7m_order(
    Qt::partial_ordering *self) {
  return self->m_order;
}

//  writes the data member QtPrivate::CompareUnderlyingType
//      Qt::partial_ordering::m_order
extern "C" Q_DECL_EXPORT
void ritual_set_2Qt16partial_ordering7m_order(
    Qt::partial_ordering *self,
    QtPrivate::CompareUnderlyingType value) {
  self->m_order = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt::partial_ordering, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt_partial_ordering() {
  return new QMetaType(QMetaType::fromType<Qt::partial_ordering>());
}
