//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstracteventdispatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qabstracteventdispatcher.h>

//  QAbstractEventDispatcher::TimerInfoV2::~TimerInfoV2()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher11TimerInfoV2D1Ev(
    QAbstractEventDispatcher::TimerInfoV2 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QAbstractEventDispatcher::TimerInfoV2::TimerInfoV2()
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfoV2 *ritual_ZN24QAbstractEventDispatcher11TimerInfoV2C1Ev() {
  return new QAbstractEventDispatcher::TimerInfoV2();
}

//  QAbstractEventDispatcher::TimerInfoV2::TimerInfoV2(const
//      QAbstractEventDispatcher::TimerInfoV2 &other)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfoV2 *ritual_ZN24QAbstractEventDispatcher11TimerInfoV2C1ERKS0_(
    const QAbstractEventDispatcher::TimerInfoV2 *other) {
  return new QAbstractEventDispatcher::TimerInfoV2(*other);
}

//  reads the data member Duration
//      QAbstractEventDispatcher::TimerInfoV2::interval
extern "C" Q_DECL_EXPORT
long long ritual_get_24QAbstractEventDispatcher11TimerInfoV28interval(
    QAbstractEventDispatcher::TimerInfoV2 *self) {
  return static_cast<long long>(self->interval.count());
}

//  writes the data member Duration
//      QAbstractEventDispatcher::TimerInfoV2::interval
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractEventDispatcher11TimerInfoV28interval(
    QAbstractEventDispatcher::TimerInfoV2 *self,
    long long value) {
  self->interval = QAbstractEventDispatcher::Duration(value);
}

//  reads the data member Qt::TimerId
//      QAbstractEventDispatcher::TimerInfoV2::timerId
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_get_24QAbstractEventDispatcher11TimerInfoV27timerId(
    QAbstractEventDispatcher::TimerInfoV2 *self) {
  return self->timerId;
}

//  writes the data member Qt::TimerId
//      QAbstractEventDispatcher::TimerInfoV2::timerId
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractEventDispatcher11TimerInfoV27timerId(
    QAbstractEventDispatcher::TimerInfoV2 *self,
    Qt::TimerId value) {
  self->timerId = value;
}

//  reads the data member Qt::TimerType
//      QAbstractEventDispatcher::TimerInfoV2::timerType
extern "C" Q_DECL_EXPORT
Qt::TimerType ritual_get_24QAbstractEventDispatcher11TimerInfoV29timerType(
    QAbstractEventDispatcher::TimerInfoV2 *self) {
  return self->timerType;
}

//  writes the data member Qt::TimerType
//      QAbstractEventDispatcher::TimerInfoV2::timerType
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractEventDispatcher11TimerInfoV29timerType(
    QAbstractEventDispatcher::TimerInfoV2 *self,
    Qt::TimerType value) {
  self->timerType = value;
}

//  QList<QAbstractEventDispatcher::TimerInfoV2>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractEventDispatcher::TimerInfoV2> *ritual_list_make_QAbstractEventDispatcher__TimerInfoV2() {
  return new QList<QAbstractEventDispatcher::TimerInfoV2>();
}

//  void QList<QAbstractEventDispatcher::TimerInfoV2>::append(const
//      QAbstractEventDispatcher::TimerInfoV2 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractEventDispatcher__TimerInfoV2(
    QList<QAbstractEventDispatcher::TimerInfoV2> *self,
    const QAbstractEventDispatcher::TimerInfoV2 *element) {
  self->append(*element);
}

//  qsizetype QList<QAbstractEventDispatcher::TimerInfoV2>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractEventDispatcher__TimerInfoV2(
    const QList<QAbstractEventDispatcher::TimerInfoV2> *self) {
  return self->size();
}

//  const QAbstractEventDispatcher::TimerInfoV2
//      &QList<QAbstractEventDispatcher::TimerInfoV2>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfoV2 *ritual_list_at_QAbstractEventDispatcher__TimerInfoV2(
    const QList<QAbstractEventDispatcher::TimerInfoV2> *self,
    long long index) {
  return new QAbstractEventDispatcher::TimerInfoV2(self->at(index));
}

//  QList<QAbstractEventDispatcher::TimerInfoV2>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractEventDispatcher__TimerInfoV2(
    QList<QAbstractEventDispatcher::TimerInfoV2> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractEventDispatcher::TimerInfoV2, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractEventDispatcher_TimerInfoV2() {
  return new QMetaType(QMetaType::fromType<QAbstractEventDispatcher::TimerInfoV2>());
}

//  the QMetaType of QList<QAbstractEventDispatcher::TimerInfoV2>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractEventDispatcher__TimerInfoV2() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractEventDispatcher::TimerInfoV2>>());
}

//  the QMetaSequence of QList<QAbstractEventDispatcher::TimerInfoV2>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractEventDispatcher__TimerInfoV2() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractEventDispatcher::TimerInfoV2>>());
}
