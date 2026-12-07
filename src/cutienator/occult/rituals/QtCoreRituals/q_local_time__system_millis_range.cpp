//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocaltime_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocaltime_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLocalTime::SystemMillisRange::~SystemMillisRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QLocalTime17SystemMillisRangeD1Ev(
    QLocalTime::SystemMillisRange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocalTime::SystemMillisRange::SystemMillisRange()
extern "C" Q_DECL_EXPORT
QLocalTime::SystemMillisRange *ritual_ZN10QLocalTime17SystemMillisRangeC1Ev() {
  return new QLocalTime::SystemMillisRange();
}

//  QLocalTime::SystemMillisRange::SystemMillisRange(const
//      QLocalTime::SystemMillisRange &other)
extern "C" Q_DECL_EXPORT
QLocalTime::SystemMillisRange *ritual_ZN10QLocalTime17SystemMillisRangeC1ERKS0_(
    const QLocalTime::SystemMillisRange *other) {
  return new QLocalTime::SystemMillisRange(*other);
}

//  reads the data member qint64 QLocalTime::SystemMillisRange::min
extern "C" Q_DECL_EXPORT
qint64 ritual_get_10QLocalTime17SystemMillisRange3min(
    QLocalTime::SystemMillisRange *self) {
  return self->min;
}

//  writes the data member qint64 QLocalTime::SystemMillisRange::min
extern "C" Q_DECL_EXPORT
void ritual_set_10QLocalTime17SystemMillisRange3min(
    QLocalTime::SystemMillisRange *self,
    qint64 value) {
  self->min = value;
}

//  reads the data member qint64 QLocalTime::SystemMillisRange::max
extern "C" Q_DECL_EXPORT
qint64 ritual_get_10QLocalTime17SystemMillisRange3max(
    QLocalTime::SystemMillisRange *self) {
  return self->max;
}

//  writes the data member qint64 QLocalTime::SystemMillisRange::max
extern "C" Q_DECL_EXPORT
void ritual_set_10QLocalTime17SystemMillisRange3max(
    QLocalTime::SystemMillisRange *self,
    qint64 value) {
  self->max = value;
}

//  reads the data member bool QLocalTime::SystemMillisRange::minClip
extern "C" Q_DECL_EXPORT
bool ritual_get_10QLocalTime17SystemMillisRange7minClip(
    QLocalTime::SystemMillisRange *self) {
  return self->minClip;
}

//  writes the data member bool QLocalTime::SystemMillisRange::minClip
extern "C" Q_DECL_EXPORT
void ritual_set_10QLocalTime17SystemMillisRange7minClip(
    QLocalTime::SystemMillisRange *self,
    bool value) {
  self->minClip = value;
}

//  reads the data member bool QLocalTime::SystemMillisRange::maxClip
extern "C" Q_DECL_EXPORT
bool ritual_get_10QLocalTime17SystemMillisRange7maxClip(
    QLocalTime::SystemMillisRange *self) {
  return self->maxClip;
}

//  writes the data member bool QLocalTime::SystemMillisRange::maxClip
extern "C" Q_DECL_EXPORT
void ritual_set_10QLocalTime17SystemMillisRange7maxClip(
    QLocalTime::SystemMillisRange *self,
    bool value) {
  self->maxClip = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocalTime::SystemMillisRange, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocalTime_SystemMillisRange() {
  return new QMetaType(QMetaType::fromType<QLocalTime::SystemMillisRange>());
}
