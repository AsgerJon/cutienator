//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qmediatimerange.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qmediatimerange.h>

//  QMediaTimeRange::Interval::Interval()
extern "C" Q_DECL_EXPORT
QMediaTimeRange::Interval *ritual_ZN15QMediaTimeRange8IntervalC1Ev() {
  return new QMediaTimeRange::Interval();
}

//  QMediaTimeRange::Interval::Interval(qint64 start, qint64 end)
extern "C" Q_DECL_EXPORT
QMediaTimeRange::Interval *ritual_ZN15QMediaTimeRange8IntervalC1Exx(
    qint64 start,
    qint64 end) {
  return new QMediaTimeRange::Interval(start, end);
}

//  qint64 QMediaTimeRange::Interval::start() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK15QMediaTimeRange8Interval5startEv(
    const QMediaTimeRange::Interval *self) {
  return self->start();
}

//  qint64 QMediaTimeRange::Interval::end() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK15QMediaTimeRange8Interval3endEv(
    const QMediaTimeRange::Interval *self) {
  return self->end();
}

//  bool QMediaTimeRange::Interval::contains(qint64 time) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QMediaTimeRange8Interval8containsEx(
    const QMediaTimeRange::Interval *self,
    qint64 time) {
  return self->contains(time);
}

//  bool QMediaTimeRange::Interval::isNormal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QMediaTimeRange8Interval8isNormalEv(
    const QMediaTimeRange::Interval *self) {
  return self->isNormal();
}

//  Interval QMediaTimeRange::Interval::normalized() const
extern "C" Q_DECL_EXPORT
QMediaTimeRange::Interval *ritual_ZNK15QMediaTimeRange8Interval10normalizedEv(
    const QMediaTimeRange::Interval *self) {
  return new QMediaTimeRange::Interval(self->normalized());
}

//  Interval QMediaTimeRange::Interval::translated(qint64 offset) const
extern "C" Q_DECL_EXPORT
QMediaTimeRange::Interval *ritual_ZNK15QMediaTimeRange8Interval10translatedEx(
    const QMediaTimeRange::Interval *self,
    qint64 offset) {
  return new QMediaTimeRange::Interval(self->translated(offset));
}

//  bool operator==(Interval lhs, Interval rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN15QMediaTimeRange8IntervalES0_(
    const QMediaTimeRange::Interval *lhs,
    const QMediaTimeRange::Interval *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(Interval lhs, Interval rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN15QMediaTimeRange8IntervalES0_(
    const QMediaTimeRange::Interval *lhs,
    const QMediaTimeRange::Interval *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QMediaTimeRange::Interval::~Interval()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMediaTimeRange8IntervalD1Ev(
    QMediaTimeRange::Interval *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QMediaTimeRange::Interval::Interval(const QMediaTimeRange::Interval
//      &other)
extern "C" Q_DECL_EXPORT
QMediaTimeRange::Interval *ritual_ZN15QMediaTimeRange8IntervalC1ERKS0_(
    const QMediaTimeRange::Interval *other) {
  return new QMediaTimeRange::Interval(*other);
}

//  reads the data member qint64 QMediaTimeRange::Interval::s
extern "C" Q_DECL_EXPORT
qint64 ritual_get_15QMediaTimeRange8Interval1s(
    QMediaTimeRange::Interval *self) {
  return self->s;
}

//  writes the data member qint64 QMediaTimeRange::Interval::s
extern "C" Q_DECL_EXPORT
void ritual_set_15QMediaTimeRange8Interval1s(
    QMediaTimeRange::Interval *self,
    qint64 value) {
  self->s = value;
}

//  reads the data member qint64 QMediaTimeRange::Interval::e
extern "C" Q_DECL_EXPORT
qint64 ritual_get_15QMediaTimeRange8Interval1e(
    QMediaTimeRange::Interval *self) {
  return self->e;
}

//  writes the data member qint64 QMediaTimeRange::Interval::e
extern "C" Q_DECL_EXPORT
void ritual_set_15QMediaTimeRange8Interval1e(
    QMediaTimeRange::Interval *self,
    qint64 value) {
  self->e = value;
}

//  QList<QMediaTimeRange::Interval>::QList()
extern "C" Q_DECL_EXPORT
QList<QMediaTimeRange::Interval> *ritual_list_make_QMediaTimeRange__Interval() {
  return new QList<QMediaTimeRange::Interval>();
}

//  void QList<QMediaTimeRange::Interval>::append(const
//      QMediaTimeRange::Interval &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMediaTimeRange__Interval(
    QList<QMediaTimeRange::Interval> *self,
    const QMediaTimeRange::Interval *element) {
  self->append(*element);
}

//  qsizetype QList<QMediaTimeRange::Interval>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMediaTimeRange__Interval(
    const QList<QMediaTimeRange::Interval> *self) {
  return self->size();
}

//  const QMediaTimeRange::Interval
//      &QList<QMediaTimeRange::Interval>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMediaTimeRange::Interval *ritual_list_at_QMediaTimeRange__Interval(
    const QList<QMediaTimeRange::Interval> *self,
    long long index) {
  return new QMediaTimeRange::Interval(self->at(index));
}

//  QList<QMediaTimeRange::Interval>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMediaTimeRange__Interval(
    QList<QMediaTimeRange::Interval> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMediaTimeRange::Interval, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaTimeRange_Interval() {
  return new QMetaType(QMetaType::fromType<QMediaTimeRange::Interval>());
}

//  the QMetaType of QList<QMediaTimeRange::Interval>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMediaTimeRange__Interval() {
  return new QMetaType(QMetaType::fromType<QList<QMediaTimeRange::Interval>>());
}

//  the QMetaSequence of QList<QMediaTimeRange::Interval>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMediaTimeRange__Interval() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMediaTimeRange::Interval>>());
}
