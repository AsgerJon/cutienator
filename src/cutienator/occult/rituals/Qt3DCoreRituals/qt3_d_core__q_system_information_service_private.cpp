//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Qt3DCore::QSystemInformationServicePrivate::QSystemInformationServicePriv
//      ate(QAspectEngine *aspectEngine, const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationServicePrivate *ritual_ZN8Qt3DCore32QSystemInformationServicePrivateC1EPNS_13QAspectEngineERK7QString(
    Qt3DCore::QAspectEngine *aspectEngine,
    const QString *description) {
  return new Qt3DCore::QSystemInformationServicePrivate(
      aspectEngine,
      *description);
}

//  Qt3DCore::QSystemInformationServicePrivate::~QSystemInformationServicePri
//      vate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore32QSystemInformationServicePrivateD1Ev(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  delete self;
}

//  QSystemInformationServicePrivate *Qt3DCore::QSystemInformationServicePriv
//      ate::get(QSystemInformationService *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationServicePrivate *ritual_ZN8Qt3DCore32QSystemInformationServicePrivate3getEPNS_25QSystemInformationServiceE(
    Qt3DCore::QSystemInformationService *q) {
  return Qt3DCore::QSystemInformationServicePrivate::get(q);
}

//  void Qt3DCore::QSystemInformationServicePrivate::addJobLogStatsEntry(JobR
//      unStats &stats)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore32QSystemInformationServicePrivate19addJobLogStatsEntryERNS0_11JobRunStatsE(
    Qt3DCore::QSystemInformationServicePrivate *self,
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *stats) {
  self->addJobLogStatsEntry(*stats);
}

//  void Qt3DCore::QSystemInformationServicePrivate::addSubmissionLogStatsEnt
//      ry(JobRunStats &stats)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore32QSystemInformationServicePrivate26addSubmissionLogStatsEntryERNS0_11JobRunStatsE(
    Qt3DCore::QSystemInformationServicePrivate *self,
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats *stats) {
  self->addSubmissionLogStatsEntry(*stats);
}

//  void Qt3DCore::QSystemInformationServicePrivate::writeFrameJobLogStats()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore32QSystemInformationServicePrivate21writeFrameJobLogStatsEv(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  self->writeFrameJobLogStats();
}

//  void Qt3DCore::QSystemInformationServicePrivate::updateTracing()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore32QSystemInformationServicePrivate13updateTracingEv(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  self->updateTracing();
}

//  QSystemInformationService
//      *Qt3DCore::QSystemInformationServicePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationService *ritual_ZN8Qt3DCore32QSystemInformationServicePrivate6q_funcEv(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->q_func();
}

//  const QSystemInformationService
//      *Qt3DCore::QSystemInformationServicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QSystemInformationService *ritual_ZNK8Qt3DCore32QSystemInformationServicePrivate6q_funcEv(
    const Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qelapsedtimer.h>

//  reads the data member QAspectEngine *
//      Qt3DCore::QSystemInformationServicePrivate::m_aspectEngine
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine *ritual_get_8Qt3DCore32QSystemInformationServicePrivate14m_aspectEngine(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->m_aspectEngine;
}

//  writes the data member QAspectEngine *
//      Qt3DCore::QSystemInformationServicePrivate::m_aspectEngine
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate14m_aspectEngine(
    Qt3DCore::QSystemInformationServicePrivate *self,
    Qt3DCore::QAspectEngine *value) {
  self->m_aspectEngine = value;
}

//  reads the data member bool
//      Qt3DCore::QSystemInformationServicePrivate::m_traceEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore32QSystemInformationServicePrivate14m_traceEnabled(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->m_traceEnabled;
}

//  writes the data member bool
//      Qt3DCore::QSystemInformationServicePrivate::m_traceEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate14m_traceEnabled(
    Qt3DCore::QSystemInformationServicePrivate *self,
    bool value) {
  self->m_traceEnabled = value;
}

//  reads the data member bool
//      Qt3DCore::QSystemInformationServicePrivate::m_graphicsTraceEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore32QSystemInformationServicePrivate22m_graphicsTraceEnabled(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->m_graphicsTraceEnabled;
}

//  writes the data member bool
//      Qt3DCore::QSystemInformationServicePrivate::m_graphicsTraceEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate22m_graphicsTraceEnabled(
    Qt3DCore::QSystemInformationServicePrivate *self,
    bool value) {
  self->m_graphicsTraceEnabled = value;
}

//  reads the data member QElapsedTimer
//      Qt3DCore::QSystemInformationServicePrivate::m_jobsStatTimer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_8Qt3DCore32QSystemInformationServicePrivate15m_jobsStatTimer(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return &self->m_jobsStatTimer;
}

//  writes the data member QElapsedTimer
//      Qt3DCore::QSystemInformationServicePrivate::m_jobsStatTimer
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate15m_jobsStatTimer(
    Qt3DCore::QSystemInformationServicePrivate *self,
    const QElapsedTimer *value) {
  self->m_jobsStatTimer = *value;
}

//  reads the data member QList<JobRunStats> *
//      Qt3DCore::QSystemInformationServicePrivate::m_submissionStorage
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QSystemInformationServicePrivate::JobRunStats> *ritual_get_8Qt3DCore32QSystemInformationServicePrivate19m_submissionStorage(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->m_submissionStorage;
}

//  writes the data member QList<JobRunStats> *
//      Qt3DCore::QSystemInformationServicePrivate::m_submissionStorage
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate19m_submissionStorage(
    Qt3DCore::QSystemInformationServicePrivate *self,
    QList<Qt3DCore::QSystemInformationServicePrivate::JobRunStats> *value) {
  self->m_submissionStorage = value;
}

//  reads the data member quint32
//      Qt3DCore::QSystemInformationServicePrivate::m_frameId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8Qt3DCore32QSystemInformationServicePrivate9m_frameId(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->m_frameId;
}

//  writes the data member quint32
//      Qt3DCore::QSystemInformationServicePrivate::m_frameId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate9m_frameId(
    Qt3DCore::QSystemInformationServicePrivate *self,
    quint32 value) {
  self->m_frameId = value;
}

//  reads the data member Debug::AspectCommandDebugger *
//      Qt3DCore::QSystemInformationServicePrivate::m_commandDebugger
extern "C" Q_DECL_EXPORT
Qt3DCore::Debug::AspectCommandDebugger *ritual_get_8Qt3DCore32QSystemInformationServicePrivate17m_commandDebugger(
    Qt3DCore::QSystemInformationServicePrivate *self) {
  return self->m_commandDebugger;
}

//  writes the data member Debug::AspectCommandDebugger *
//      Qt3DCore::QSystemInformationServicePrivate::m_commandDebugger
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore32QSystemInformationServicePrivate17m_commandDebugger(
    Qt3DCore::QSystemInformationServicePrivate *self,
    Qt3DCore::Debug::AspectCommandDebugger *value) {
  self->m_commandDebugger = value;
}
