//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtimezone.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qtimezone.h>
#include <QtCore/QTimeZone>

//  QTimeZone::ShortData::ShortData(Qt::TimeSpec spec, int secondsAhead)
extern "C" Q_DECL_EXPORT
QTimeZone::ShortData *ritual_ZN9QTimeZone9ShortDataC1EN2Qt8TimeSpecEi(
    Qt::TimeSpec spec,
    int secondsAhead) {
  return new QTimeZone::ShortData(spec, secondsAhead);
}

//  bool operator==(ShortData lhs, ShortData rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN9QTimeZone9ShortDataES0_(
    const QTimeZone::ShortData *lhs,
    const QTimeZone::ShortData *rhs) {
  return operator==(*lhs, *rhs);
}

//  Qt::TimeSpec QTimeZone::ShortData::spec() const
extern "C" Q_DECL_EXPORT
Qt::TimeSpec ritual_ZNK9QTimeZone9ShortData4specEv(
    const QTimeZone::ShortData *self) {
  return self->spec();
}

#if Q_BYTE_ORDER == Q_LITTLE_ENDIAN
//  reads the data member quintptr QTimeZone::ShortData::mode
extern "C" Q_DECL_EXPORT
quintptr ritual_get_9QTimeZone9ShortData4mode(QTimeZone::ShortData *self) {
  return self->mode;
}
#endif  // Q_BYTE_ORDER == Q_LITTLE_ENDIAN

#if Q_BYTE_ORDER == Q_LITTLE_ENDIAN
//  writes the data member quintptr QTimeZone::ShortData::mode
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone9ShortData4mode(
    QTimeZone::ShortData *self,
    quintptr value) {
  self->mode = value;
}
#endif  // Q_BYTE_ORDER == Q_LITTLE_ENDIAN

//  reads the data member qintptr QTimeZone::ShortData::offset
extern "C" Q_DECL_EXPORT
qintptr ritual_get_9QTimeZone9ShortData6offset(QTimeZone::ShortData *self) {
  return self->offset;
}

//  writes the data member qintptr QTimeZone::ShortData::offset
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone9ShortData6offset(
    QTimeZone::ShortData *self,
    qintptr value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QTimeZone::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTimeZone9ShortDataD1Ev(QTimeZone::ShortData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTimeZone::ShortData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTimeZone_ShortData() {
  return new QMetaType(QMetaType::fromType<QTimeZone::ShortData>());
}
