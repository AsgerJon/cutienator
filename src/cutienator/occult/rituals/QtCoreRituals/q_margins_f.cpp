//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmargins.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmargins.h>

//  QMarginsF::QMarginsF()
extern "C" Q_DECL_EXPORT
QMarginsF *ritual_ZN9QMarginsFC1Ev() {
  return new QMarginsF();
}

//  QMarginsF::QMarginsF(qreal left, qreal top, qreal right, qreal bottom)
extern "C" Q_DECL_EXPORT
QMarginsF *ritual_ZN9QMarginsFC1Edddd(
    qreal left,
    qreal top,
    qreal right,
    qreal bottom) {
  return new QMarginsF(left, top, right, bottom);
}

//  QMarginsF::QMarginsF(const QMargins &margins)
extern "C" Q_DECL_EXPORT
QMarginsF *ritual_ZN9QMarginsFC1ERK8QMargins(const QMargins *margins) {
  return new QMarginsF(*margins);
}

//  bool QMarginsF::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QMarginsF6isNullEv(const QMarginsF *self) {
  return self->isNull();
}

//  qreal QMarginsF::left() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QMarginsF4leftEv(const QMarginsF *self) {
  return self->left();
}

//  qreal QMarginsF::top() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QMarginsF3topEv(const QMarginsF *self) {
  return self->top();
}

//  qreal QMarginsF::right() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QMarginsF5rightEv(const QMarginsF *self) {
  return self->right();
}

//  qreal QMarginsF::bottom() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QMarginsF6bottomEv(const QMarginsF *self) {
  return self->bottom();
}

//  void QMarginsF::setLeft(qreal aleft)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsF7setLeftEd(QMarginsF *self, qreal aleft) {
  self->setLeft(aleft);
}

//  void QMarginsF::setTop(qreal atop)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsF6setTopEd(QMarginsF *self, qreal atop) {
  self->setTop(atop);
}

//  void QMarginsF::setRight(qreal aright)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsF8setRightEd(QMarginsF *self, qreal aright) {
  self->setRight(aright);
}

//  void QMarginsF::setBottom(qreal abottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsF9setBottomEd(QMarginsF *self, qreal abottom) {
  self->setBottom(abottom);
}

//  QMarginsF &QMarginsF::operator+=(const QMarginsF &margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFpLERKS_(QMarginsF *self, const QMarginsF *margins) {
  self->operator+=(*margins);
}

//  QMarginsF &QMarginsF::operator-=(const QMarginsF &margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFmIERKS_(QMarginsF *self, const QMarginsF *margins) {
  self->operator-=(*margins);
}

//  QMarginsF &QMarginsF::operator+=(qreal addend)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFpLEd(QMarginsF *self, qreal addend) {
  self->operator+=(addend);
}

//  QMarginsF &QMarginsF::operator-=(qreal subtrahend)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFmIEd(QMarginsF *self, qreal subtrahend) {
  self->operator-=(subtrahend);
}

//  QMarginsF &QMarginsF::operator*=(qreal factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFmLEd(QMarginsF *self, qreal factor) {
  self->operator*=(factor);
}

//  QMarginsF &QMarginsF::operator/=(qreal divisor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFdVEd(QMarginsF *self, qreal divisor) {
  self->operator/=(divisor);
}

//  QMargins QMarginsF::toMargins() const
extern "C" Q_DECL_EXPORT
QMargins *ritual_ZNK9QMarginsF9toMarginsEv(const QMarginsF *self) {
  return new QMargins(self->toMargins());
}

//  bool operator==(const QMarginsF &lhs, const QMarginsF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK9QMarginsFS1_(const QMarginsF *lhs, const QMarginsF *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QMarginsF &lhs, const QMarginsF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK9QMarginsFS1_(const QMarginsF *lhs, const QMarginsF *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QMarginsF &lhs, const QMargins &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK9QMarginsFRK8QMargins(
    const QMarginsF *lhs,
    const QMargins *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QMarginsF &lhs, const QMargins &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK9QMarginsFRK8QMargins(
    const QMarginsF *lhs,
    const QMargins *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QMargins &lhs, const QMarginsF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8QMarginsRK9QMarginsF(
    const QMargins *lhs,
    const QMarginsF *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QMargins &lhs, const QMarginsF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8QMarginsRK9QMarginsF(
    const QMargins *lhs,
    const QMarginsF *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QMarginsF::~QMarginsF()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QMarginsFD1Ev(QMarginsF *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMarginsF::QMarginsF(const QMarginsF &other)
extern "C" Q_DECL_EXPORT
QMarginsF *ritual_ZN9QMarginsFC1ERKS_(const QMarginsF *other) {
  return new QMarginsF(*other);
}

//  reads the data member qreal QMarginsF::m_left
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QMarginsF6m_left(QMarginsF *self) {
  return self->m_left;
}

//  writes the data member qreal QMarginsF::m_left
extern "C" Q_DECL_EXPORT
void ritual_set_9QMarginsF6m_left(QMarginsF *self, qreal value) {
  self->m_left = value;
}

//  reads the data member qreal QMarginsF::m_top
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QMarginsF5m_top(QMarginsF *self) {
  return self->m_top;
}

//  writes the data member qreal QMarginsF::m_top
extern "C" Q_DECL_EXPORT
void ritual_set_9QMarginsF5m_top(QMarginsF *self, qreal value) {
  self->m_top = value;
}

//  reads the data member qreal QMarginsF::m_right
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QMarginsF7m_right(QMarginsF *self) {
  return self->m_right;
}

//  writes the data member qreal QMarginsF::m_right
extern "C" Q_DECL_EXPORT
void ritual_set_9QMarginsF7m_right(QMarginsF *self, qreal value) {
  self->m_right = value;
}

//  reads the data member qreal QMarginsF::m_bottom
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QMarginsF8m_bottom(QMarginsF *self) {
  return self->m_bottom;
}

//  writes the data member qreal QMarginsF::m_bottom
extern "C" Q_DECL_EXPORT
void ritual_set_9QMarginsF8m_bottom(QMarginsF *self, qreal value) {
  self->m_bottom = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMarginsF, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMarginsF() {
  return new QMetaType(QMetaType::fromType<QMarginsF>());
}
