//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcanbusframe.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qcanbusframe.h>

//  QCanBusFrame::TimeStamp::TimeStamp(qint64 s, qint64 usec)
extern "C" Q_DECL_EXPORT
QCanBusFrame::TimeStamp *ritual_ZN12QCanBusFrame9TimeStampC1Exx(
    qint64 s,
    qint64 usec) {
  return new QCanBusFrame::TimeStamp(s, usec);
}

//  TimeStamp QCanBusFrame::TimeStamp::fromMicroSeconds(qint64 usec)
extern "C" Q_DECL_EXPORT
QCanBusFrame::TimeStamp *ritual_ZN12QCanBusFrame9TimeStamp16fromMicroSecondsEx(
    qint64 usec) {
  return new QCanBusFrame::TimeStamp(
      QCanBusFrame::TimeStamp::fromMicroSeconds(
          usec));
}

//  qint64 QCanBusFrame::TimeStamp::seconds() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QCanBusFrame9TimeStamp7secondsEv(
    const QCanBusFrame::TimeStamp *self) {
  return self->seconds();
}

//  qint64 QCanBusFrame::TimeStamp::microSeconds() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QCanBusFrame9TimeStamp12microSecondsEv(
    const QCanBusFrame::TimeStamp *self) {
  return self->microSeconds();
}

//  QCanBusFrame::TimeStamp::~TimeStamp()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame9TimeStampD1Ev(QCanBusFrame::TimeStamp *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCanBusFrame::TimeStamp::TimeStamp(const QCanBusFrame::TimeStamp &other)
extern "C" Q_DECL_EXPORT
QCanBusFrame::TimeStamp *ritual_ZN12QCanBusFrame9TimeStampC1ERKS0_(
    const QCanBusFrame::TimeStamp *other) {
  return new QCanBusFrame::TimeStamp(*other);
}

//  reads the data member qint64 QCanBusFrame::TimeStamp::secs
extern "C" Q_DECL_EXPORT
qint64 ritual_get_12QCanBusFrame9TimeStamp4secs(
    QCanBusFrame::TimeStamp *self) {
  return self->secs;
}

//  writes the data member qint64 QCanBusFrame::TimeStamp::secs
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame9TimeStamp4secs(
    QCanBusFrame::TimeStamp *self,
    qint64 value) {
  self->secs = value;
}

//  reads the data member qint64 QCanBusFrame::TimeStamp::usecs
extern "C" Q_DECL_EXPORT
qint64 ritual_get_12QCanBusFrame9TimeStamp5usecs(
    QCanBusFrame::TimeStamp *self) {
  return self->usecs;
}

//  writes the data member qint64 QCanBusFrame::TimeStamp::usecs
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame9TimeStamp5usecs(
    QCanBusFrame::TimeStamp *self,
    qint64 value) {
  self->usecs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanBusFrame::TimeStamp, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanBusFrame_TimeStamp() {
  return new QMetaType(QMetaType::fromType<QCanBusFrame::TimeStamp>());
}
