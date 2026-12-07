//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qregularexpression.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(regularexpression)
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator::QRegular
//      ExpressionMatchIteratorRangeBasedForIterator()
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *ritual_ZN9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratorC1Ev() {
  return new QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator();
}

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator::QRegular
//      ExpressionMatchIteratorRangeBasedForIterator(const
//      QRegularExpressionMatchIterator &iterator)
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *ritual_ZN9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratorC1ERK31QRegularExpressionMatchIterator(
    const QRegularExpressionMatchIterator *iterator) {
  return new QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator(
      *iterator);
}

//  const QRegularExpressionMatch &QtPrivate::QRegularExpressionMatchIterator
//      RangeBasedForIterator::operator*() const
extern "C" Q_DECL_EXPORT
QRegularExpressionMatch *ritual_ZNK9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratordeEv(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self) {
  return new QRegularExpressionMatch(self->operator*());
}

//  QRegularExpressionMatchIteratorRangeBasedForIterator &QtPrivate::QRegular
//      ExpressionMatchIteratorRangeBasedForIterator::operator++()
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *ritual_ZN9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratorppEv(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self) {
  return &(self->operator++());
}

//  QRegularExpressionMatchIteratorRangeBasedForIterator QtPrivate::QRegularE
//      xpressionMatchIteratorRangeBasedForIterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *ritual_ZN9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratorppEi(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self,
    int a0) {
  return new QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator(
      self->operator++(
          a0));
}

//  bool operator==(const
//      QRegularExpressionMatchIteratorRangeBasedForIterator &lhs, const
//      QRegularExpressionMatchIteratorRangeBasedForIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateeqERKNS_52QRegularExpressionMatchIteratorRangeBasedForIteratorES2_(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *lhs,
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const
//      QRegularExpressionMatchIteratorRangeBasedForIterator &lhs, const
//      QRegularExpressionMatchIteratorRangeBasedForIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateneERKNS_52QRegularExpressionMatchIteratorRangeBasedForIteratorES2_(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *lhs,
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const
//      QRegularExpressionMatchIteratorRangeBasedForIterator &lhs, const
//      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateeqERKNS_52QRegularExpressionMatchIteratorRangeBasedForIteratorERKNS_60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelE(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *lhs,
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const
//      QRegularExpressionMatchIteratorRangeBasedForIterator &lhs, const
//      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateneERKNS_52QRegularExpressionMatchIteratorRangeBasedForIteratorERKNS_60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelE(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *lhs,
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const
//      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel &lhs,
//      const QRegularExpressionMatchIteratorRangeBasedForIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateeqERKNS_60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelERKNS_52QRegularExpressionMatchIteratorRangeBasedForIteratorE(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *lhs,
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const
//      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel &lhs,
//      const QRegularExpressionMatchIteratorRangeBasedForIterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateneERKNS_60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelERKNS_52QRegularExpressionMatchIteratorRangeBasedForIteratorE(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *lhs,
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator::~QRegula
//      rExpressionMatchIteratorRangeBasedForIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratorD1Ev(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self) {
  delete self;
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(regularexpression)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(regularexpression)
#if QT_CONFIG(regularexpression)

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator::QRegular
//      ExpressionMatchIteratorRangeBasedForIterator(const
//      QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *ritual_ZN9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIteratorC1ERKS0_(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *other) {
  return new QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator(
      *other);
}

//  reads the data member QRegularExpressionMatchIterator QtPrivate::QRegular
//      ExpressionMatchIteratorRangeBasedForIterator::m_matchIterator
extern "C" Q_DECL_EXPORT
QRegularExpressionMatchIterator *ritual_get_9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIterator15m_matchIterator(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self) {
  return &self->m_matchIterator;
}

//  writes the data member QRegularExpressionMatchIterator QtPrivate::QRegula
//      rExpressionMatchIteratorRangeBasedForIterator::m_matchIterator
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIterator15m_matchIterator(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self,
    const QRegularExpressionMatchIterator *value) {
  self->m_matchIterator = *value;
}

//  reads the data member QRegularExpressionMatch QtPrivate::QRegularExpressi
//      onMatchIteratorRangeBasedForIterator::m_currentMatch
extern "C" Q_DECL_EXPORT
QRegularExpressionMatch *ritual_get_9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIterator14m_currentMatch(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self) {
  return &self->m_currentMatch;
}

//  writes the data member QRegularExpressionMatch QtPrivate::QRegularExpress
//      ionMatchIteratorRangeBasedForIterator::m_currentMatch
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIterator14m_currentMatch(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self,
    const QRegularExpressionMatch *value) {
  self->m_currentMatch = *value;
}

//  reads the data member bool
//      QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator::m_at
//      End
extern "C" Q_DECL_EXPORT
bool ritual_get_9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIterator7m_atEnd(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self) {
  return self->m_atEnd;
}

//  writes the data member bool
//      QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator::m_at
//      End
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate52QRegularExpressionMatchIteratorRangeBasedForIterator7m_atEnd(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator *self,
    bool value) {
  self->m_atEnd = value;
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(regularexpression)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(regularexpression)
#if QT_CONFIG(regularexpression)

//  the QMetaType of
//      QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QRegularExpressionMatchIteratorRangeBasedForIterator() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIterator>());
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(regularexpression)
