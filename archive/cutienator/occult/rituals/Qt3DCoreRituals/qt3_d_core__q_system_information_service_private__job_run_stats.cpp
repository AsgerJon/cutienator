//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qsysteminformationservice_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QSystemInformationServicePrivate::JobRunStats::JobRunStats()
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationServicePrivate::JobRunStats *ritual_ZN8Qt3DCore32QSystemInformationServicePrivate11JobRunStatsC1Ev() {
  return new Qt3DCore::QSystemInformationServicePrivate::JobRunStats();
}

//  Qt3DCore::QSystemInformationServicePrivate::JobRunStats::~JobRunStats()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore32QSystemInformationServicePrivate11JobRunStatsD1Ev(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::QSystemInformationServicePrivate::JobRunStats::JobRunStats(cons
//      t Qt3DCore::QSystemInformationServicePrivate::JobRunStats &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationServicePrivate::JobRunStats *ritual_ZN8Qt3DCore32QSystemInformationServicePrivate11JobRunStatsC1ERKS1_(
    const Qt3DCore::QSystemInformationServicePrivate::JobRunStats *other) {
  return new Qt3DCore::QSystemInformationServicePrivate::JobRunStats(*other);
}

//  reads the data member qint64
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::startTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats9startTime(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self) {
  return self->startTime;
}

//  writes the data member qint64
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::startTime
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats9startTime(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self,
    qint64 value) {
  self->startTime = value;
}

//  reads the data member qint64
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::endTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats7endTime(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self) {
  return self->endTime;
}

//  writes the data member qint64
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::endTime
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats7endTime(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self,
    qint64 value) {
  self->endTime = value;
}

//  reads the data member JobId
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::jobId
extern "C" Q_DECL_EXPORT
Qt3DCore::JobId *ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats5jobId(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self) {
  return &self->jobId;
}

//  writes the data member JobId
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::jobId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats5jobId(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self,
    const Qt3DCore::JobId *value) {
  self->jobId = *value;
}

//  reads the data member quint64
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::threadId
extern "C" Q_DECL_EXPORT
quint64 ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats8threadId(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self) {
  return self->threadId;
}

//  writes the data member quint64
//      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::threadId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunStats8threadId(
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *self,
    quint64 value) {
  self->threadId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QSystemInformationServicePrivate::JobRunStats,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QSystemInformationServicePrivate_JobRunStats() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QSystemInformationServicePrivate::JobRunStats>());
}
