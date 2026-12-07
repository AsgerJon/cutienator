//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstringiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qstringiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  bool QStringIterator::less(const QChar *lhs, const QChar *rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QStringIterator4lessEPK5QCharS2_(
    const QChar *lhs,
    const QChar *rhs) {
  return QStringIterator::less(lhs, rhs);
}

//  QStringIterator::QStringIterator(QStringView string, qsizetype idx)
extern "C" Q_DECL_EXPORT
QStringIterator *ritual_ZN15QStringIteratorC1E11QStringViewx(
    const QString *string,
    qsizetype idx) {
  return new QStringIterator(QStringView(*string), idx);
}

//  QStringIterator::QStringIterator(const QChar *begin, const QChar *end)
extern "C" Q_DECL_EXPORT
QStringIterator *ritual_ZN15QStringIteratorC1EPK5QCharS2_(
    const QChar *begin,
    const QChar *end) {
  return new QStringIterator(begin, end);
}

//  QStringIterator::QStringIterator(const QChar *begin, qsizetype idx, const
//      QChar *end)
extern "C" Q_DECL_EXPORT
QStringIterator *ritual_ZN15QStringIteratorC1EPK5QCharxS2_(
    const QChar *begin,
    qsizetype idx,
    const QChar *end) {
  return new QStringIterator(begin, idx, end);
}

//  QString::const_iterator QStringIterator::position() const
extern "C" Q_DECL_EXPORT
QString::const_iterator ritual_ZNK15QStringIterator8positionEv(
    const QStringIterator *self) {
  return self->position();
}

//  qsizetype QStringIterator::index() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QStringIterator5indexEv(const QStringIterator *self) {
  return self->index();
}

//  void QStringIterator::setPosition(QString::const_iterator position)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringIterator11setPositionEPK5QChar(
    QStringIterator *self,
    QString::const_iterator position) {
  self->setPosition(position);
}

//  bool QStringIterator::hasNext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringIterator7hasNextEv(const QStringIterator *self) {
  return self->hasNext();
}

//  void QStringIterator::advance()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringIterator7advanceEv(QStringIterator *self) {
  self->advance();
}

//  void QStringIterator::advanceUnchecked()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringIterator16advanceUncheckedEv(QStringIterator *self) {
  self->advanceUnchecked();
}

//  char32_t QStringIterator::peekNextUnchecked() const
extern "C" Q_DECL_EXPORT
char32_t ritual_ZNK15QStringIterator17peekNextUncheckedEv(
    const QStringIterator *self) {
  return self->peekNextUnchecked();
}

//  char32_t QStringIterator::peekNext(char32_t invalidAs) const
extern "C" Q_DECL_EXPORT
char32_t ritual_ZNK15QStringIterator8peekNextEDi(
    const QStringIterator *self,
    char32_t invalidAs) {
  return self->peekNext(invalidAs);
}

//  char32_t QStringIterator::nextUnchecked()
extern "C" Q_DECL_EXPORT
char32_t ritual_ZN15QStringIterator13nextUncheckedEv(QStringIterator *self) {
  return self->nextUnchecked();
}

//  char32_t QStringIterator::next(char32_t invalidAs)
extern "C" Q_DECL_EXPORT
char32_t ritual_ZN15QStringIterator4nextEDi(
    QStringIterator *self,
    char32_t invalidAs) {
  return self->next(invalidAs);
}

//  char32_t QStringIterator::nextOrRawCodeUnit()
extern "C" Q_DECL_EXPORT
char32_t ritual_ZN15QStringIterator17nextOrRawCodeUnitEv(
    QStringIterator *self) {
  return self->nextOrRawCodeUnit();
}

//  bool QStringIterator::hasPrevious() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringIterator11hasPreviousEv(
    const QStringIterator *self) {
  return self->hasPrevious();
}

//  void QStringIterator::recede()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringIterator6recedeEv(QStringIterator *self) {
  self->recede();
}

//  void QStringIterator::recedeUnchecked()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringIterator15recedeUncheckedEv(QStringIterator *self) {
  self->recedeUnchecked();
}

//  char32_t QStringIterator::peekPreviousUnchecked() const
extern "C" Q_DECL_EXPORT
char32_t ritual_ZNK15QStringIterator21peekPreviousUncheckedEv(
    const QStringIterator *self) {
  return self->peekPreviousUnchecked();
}

//  char32_t QStringIterator::peekPrevious(char32_t invalidAs) const
extern "C" Q_DECL_EXPORT
char32_t ritual_ZNK15QStringIterator12peekPreviousEDi(
    const QStringIterator *self,
    char32_t invalidAs) {
  return self->peekPrevious(invalidAs);
}

//  char32_t QStringIterator::previousUnchecked()
extern "C" Q_DECL_EXPORT
char32_t ritual_ZN15QStringIterator17previousUncheckedEv(
    QStringIterator *self) {
  return self->previousUnchecked();
}

//  char32_t QStringIterator::previous(char32_t invalidAs)
extern "C" Q_DECL_EXPORT
char32_t ritual_ZN15QStringIterator8previousEDi(
    QStringIterator *self,
    char32_t invalidAs) {
  return self->previous(invalidAs);
}

//  char32_t QStringIterator::previousOrRawCodeUnit()
extern "C" Q_DECL_EXPORT
char32_t ritual_ZN15QStringIterator21previousOrRawCodeUnitEv(
    QStringIterator *self) {
  return self->previousOrRawCodeUnit();
}

//  QStringIterator::~QStringIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringIteratorD1Ev(QStringIterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStringIterator::QStringIterator(const QStringIterator &other)
extern "C" Q_DECL_EXPORT
QStringIterator *ritual_ZN15QStringIteratorC1ERKS_(
    const QStringIterator *other) {
  return new QStringIterator(*other);
}

//  reads the data member QString::const_iterator QStringIterator::i
extern "C" Q_DECL_EXPORT
QString::const_iterator ritual_get_15QStringIterator1i(
    QStringIterator *self) {
  return self->i;
}

//  writes the data member QString::const_iterator QStringIterator::i
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringIterator1i(
    QStringIterator *self,
    QString::const_iterator value) {
  self->i = value;
}

//  reads the data member QString::const_iterator QStringIterator::pos
extern "C" Q_DECL_EXPORT
QString::const_iterator ritual_get_15QStringIterator3pos(
    QStringIterator *self) {
  return self->pos;
}

//  writes the data member QString::const_iterator QStringIterator::pos
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringIterator3pos(
    QStringIterator *self,
    QString::const_iterator value) {
  self->pos = value;
}

//  reads the data member QString::const_iterator QStringIterator::e
extern "C" Q_DECL_EXPORT
QString::const_iterator ritual_get_15QStringIterator1e(
    QStringIterator *self) {
  return self->e;
}

//  writes the data member QString::const_iterator QStringIterator::e
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringIterator1e(
    QStringIterator *self,
    QString::const_iterator value) {
  self->e = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStringIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringIterator() {
  return new QMetaType(QMetaType::fromType<QStringIterator>());
}
