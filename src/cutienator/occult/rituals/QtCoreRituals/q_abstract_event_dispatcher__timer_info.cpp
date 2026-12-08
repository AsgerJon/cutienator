//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstracteventdispatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

#if !defined(Q_QDOC)
#if !defined(__cpp_aggregate_paren_init)
//  QAbstractEventDispatcher::TimerInfo::TimerInfo()
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfo *ritual_ZN24QAbstractEventDispatcher9TimerInfoC1Ev() {
  return new QAbstractEventDispatcher::TimerInfo();
}
#endif  // !defined(__cpp_aggregate_paren_init)
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
#if !defined(__cpp_aggregate_paren_init)
//  QAbstractEventDispatcher::TimerInfo::TimerInfo(int id, int i,
//      Qt::TimerType t)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfo *ritual_ZN24QAbstractEventDispatcher9TimerInfoC1EiiN2Qt9TimerTypeE(
    int id,
    int i,
    Qt::TimerType t) {
  return new QAbstractEventDispatcher::TimerInfo(id, i, t);
}
#endif  // !defined(__cpp_aggregate_paren_init)
#endif  // !defined(Q_QDOC)

//  QAbstractEventDispatcher::TimerInfo::TimerInfo(const
//      QAbstractEventDispatcher::TimerInfo &other)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfo *ritual_ZN24QAbstractEventDispatcher9TimerInfoC1ERKS0_(
    const QAbstractEventDispatcher::TimerInfo *other) {
  return new QAbstractEventDispatcher::TimerInfo(*other);
}

//  QAbstractEventDispatcher::TimerInfo::~TimerInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher9TimerInfoD1Ev(
    QAbstractEventDispatcher::TimerInfo *self) {
  delete self;
}

//  reads the data member int QAbstractEventDispatcher::TimerInfo::timerId
extern "C" Q_DECL_EXPORT
int ritual_get_24QAbstractEventDispatcher9TimerInfo7timerId(
    QAbstractEventDispatcher::TimerInfo *self) {
  return self->timerId;
}

//  writes the data member int QAbstractEventDispatcher::TimerInfo::timerId
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractEventDispatcher9TimerInfo7timerId(
    QAbstractEventDispatcher::TimerInfo *self,
    int value) {
  self->timerId = value;
}

//  reads the data member int QAbstractEventDispatcher::TimerInfo::interval
extern "C" Q_DECL_EXPORT
int ritual_get_24QAbstractEventDispatcher9TimerInfo8interval(
    QAbstractEventDispatcher::TimerInfo *self) {
  return self->interval;
}

//  writes the data member int QAbstractEventDispatcher::TimerInfo::interval
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractEventDispatcher9TimerInfo8interval(
    QAbstractEventDispatcher::TimerInfo *self,
    int value) {
  self->interval = value;
}

//  reads the data member Qt::TimerType
//      QAbstractEventDispatcher::TimerInfo::timerType
extern "C" Q_DECL_EXPORT
Qt::TimerType ritual_get_24QAbstractEventDispatcher9TimerInfo9timerType(
    QAbstractEventDispatcher::TimerInfo *self) {
  return self->timerType;
}

//  writes the data member Qt::TimerType
//      QAbstractEventDispatcher::TimerInfo::timerType
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractEventDispatcher9TimerInfo9timerType(
    QAbstractEventDispatcher::TimerInfo *self,
    Qt::TimerType value) {
  self->timerType = value;
}

//  the QMetaType of QAbstractEventDispatcher::TimerInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractEventDispatcher_TimerInfo() {
  return new QMetaType(QMetaType::fromType<QAbstractEventDispatcher::TimerInfo>());
}

//  QList<QAbstractEventDispatcher::TimerInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractEventDispatcher::TimerInfo> *ritual_list_make_QAbstractEventDispatcher__TimerInfo() {
  return new QList<QAbstractEventDispatcher::TimerInfo>();
}

//  void QList<QAbstractEventDispatcher::TimerInfo>::append(const
//      QAbstractEventDispatcher::TimerInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractEventDispatcher__TimerInfo(
    QList<QAbstractEventDispatcher::TimerInfo> *self,
    const QAbstractEventDispatcher::TimerInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QAbstractEventDispatcher::TimerInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractEventDispatcher__TimerInfo(
    const QList<QAbstractEventDispatcher::TimerInfo> *self) {
  return self->size();
}

//  const QAbstractEventDispatcher::TimerInfo
//      &QList<QAbstractEventDispatcher::TimerInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher::TimerInfo *ritual_list_at_QAbstractEventDispatcher__TimerInfo(
    const QList<QAbstractEventDispatcher::TimerInfo> *self,
    long long index) {
  return new QAbstractEventDispatcher::TimerInfo(self->at(index));
}

//  QList<QAbstractEventDispatcher::TimerInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractEventDispatcher__TimerInfo(
    QList<QAbstractEventDispatcher::TimerInfo> *self) {
  delete self;
}

//  the QMetaType of QList<QAbstractEventDispatcher::TimerInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractEventDispatcher__TimerInfo() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractEventDispatcher::TimerInfo>>());
}

//  the QMetaSequence of QList<QAbstractEventDispatcher::TimerInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractEventDispatcher__TimerInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractEventDispatcher::TimerInfo>>());
}
