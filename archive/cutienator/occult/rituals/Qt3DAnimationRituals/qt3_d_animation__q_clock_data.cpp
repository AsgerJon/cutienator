//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qclock_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qclock_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QClockData::~QClockData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation10QClockDataD1Ev(
    Qt3DAnimation::QClockData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::QClockData::QClockData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QClockData *ritual_ZN13Qt3DAnimation10QClockDataC1Ev() {
  return new Qt3DAnimation::QClockData();
}

//  Qt3DAnimation::QClockData::QClockData(const Qt3DAnimation::QClockData
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QClockData *ritual_ZN13Qt3DAnimation10QClockDataC1ERKS0_(
    const Qt3DAnimation::QClockData *other) {
  return new Qt3DAnimation::QClockData(*other);
}

//  reads the data member double Qt3DAnimation::QClockData::playbackRate
extern "C" Q_DECL_EXPORT
double ritual_get_13Qt3DAnimation10QClockData12playbackRate(
    Qt3DAnimation::QClockData *self) {
  return self->playbackRate;
}

//  writes the data member double Qt3DAnimation::QClockData::playbackRate
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation10QClockData12playbackRate(
    Qt3DAnimation::QClockData *self,
    double value) {
  self->playbackRate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QClockData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QClockData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QClockData>());
}
