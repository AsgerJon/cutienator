//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtimerinfo_unix_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtimerinfo_unix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTimerInfo::QTimerInfo(Qt::TimerId timerId, Duration interval,
//      Qt::TimerType type, QObject *obj)
extern "C" Q_DECL_EXPORT
QTimerInfo *ritual_ZN10QTimerInfoC1EN2Qt7TimerIdENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7QObject(
    Qt::TimerId timerId,
    long long interval,
    Qt::TimerType type,
    QObject *obj) {
  return new QTimerInfo(timerId, QTimerInfo::Duration(interval), type, obj);
}

//  QTimerInfo::~QTimerInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTimerInfoD1Ev(QTimerInfo *self) {
  delete self;
}

#endif  // defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_UNIX)
#include <QtCore/qlist.h>

//  QTimerInfo::QTimerInfo(const QTimerInfo &other)
extern "C" Q_DECL_EXPORT
QTimerInfo *ritual_ZN10QTimerInfoC1ERKS_(const QTimerInfo *other) {
  return new QTimerInfo(*other);
}

//  reads the data member Duration QTimerInfo::interval
extern "C" Q_DECL_EXPORT
long long ritual_get_10QTimerInfo8interval(QTimerInfo *self) {
  return static_cast<long long>(self->interval.count());
}

//  writes the data member Duration QTimerInfo::interval
extern "C" Q_DECL_EXPORT
void ritual_set_10QTimerInfo8interval(QTimerInfo *self, long long value) {
  self->interval = QTimerInfo::Duration(value);
}

//  reads the data member Qt::TimerId QTimerInfo::id
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_get_10QTimerInfo2id(QTimerInfo *self) {
  return self->id;
}

//  writes the data member Qt::TimerId QTimerInfo::id
extern "C" Q_DECL_EXPORT
void ritual_set_10QTimerInfo2id(QTimerInfo *self, Qt::TimerId value) {
  self->id = value;
}

//  reads the data member Qt::TimerType QTimerInfo::timerType
extern "C" Q_DECL_EXPORT
Qt::TimerType ritual_get_10QTimerInfo9timerType(QTimerInfo *self) {
  return self->timerType;
}

//  writes the data member Qt::TimerType QTimerInfo::timerType
extern "C" Q_DECL_EXPORT
void ritual_set_10QTimerInfo9timerType(
    QTimerInfo *self,
    Qt::TimerType value) {
  self->timerType = value;
}

//  reads the data member QObject * QTimerInfo::obj
extern "C" Q_DECL_EXPORT
QObject *ritual_get_10QTimerInfo3obj(QTimerInfo *self) {
  return self->obj;
}

//  writes the data member QObject * QTimerInfo::obj
extern "C" Q_DECL_EXPORT
void ritual_set_10QTimerInfo3obj(QTimerInfo *self, QObject *value) {
  self->obj = value;
}

//  reads the data member QTimerInfo ** QTimerInfo::activateRef
extern "C" Q_DECL_EXPORT
QTimerInfo **ritual_get_10QTimerInfo11activateRef(QTimerInfo *self) {
  return self->activateRef;
}

//  writes the data member QTimerInfo ** QTimerInfo::activateRef
extern "C" Q_DECL_EXPORT
void ritual_set_10QTimerInfo11activateRef(
    QTimerInfo *self,
    QTimerInfo **value) {
  self->activateRef = value;
}

//  QList<QTimerInfo *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTimerInfo *> *ritual_list_make_QTimerInfo_ptr() {
  return new QList<QTimerInfo *>();
}

//  void QList<QTimerInfo *>::append(const QTimerInfo * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTimerInfo_ptr(
    QList<QTimerInfo *> *self,
    QTimerInfo *element) {
  self->append(element);
}

//  qsizetype QList<QTimerInfo *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTimerInfo_ptr(const QList<QTimerInfo *> *self) {
  return self->size();
}

//  const QTimerInfo * &QList<QTimerInfo *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTimerInfo *ritual_list_at_QTimerInfo_ptr(
    const QList<QTimerInfo *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTimerInfo *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTimerInfo_ptr(QList<QTimerInfo *> *self) {
  delete self;
}

#endif  // defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX)

//  the QMetaType of QTimerInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTimerInfo() {
  return new QMetaType(QMetaType::fromType<QTimerInfo>());
}

//  the QMetaType of QList<QTimerInfo *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTimerInfo_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTimerInfo *>>());
}

//  the QMetaSequence of QList<QTimerInfo *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTimerInfo_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTimerInfo *>>());
}

#endif  // defined(Q_OS_UNIX)
