//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qsysteminformationservice_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QTaskLogger::QTaskLogger(QSystemInformationService *service,
//      const JobId &jobId, Type type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QTaskLogger *ritual_ZN8Qt3DCore11QTaskLoggerC1EPNS_25QSystemInformationServiceERKNS_5JobIdENS0_4TypeE(
    Qt3DCore::QSystemInformationService *service,
    const Qt3DCore::JobId *jobId,
    Qt3DCore::QTaskLogger::Type type) {
  return new Qt3DCore::QTaskLogger(service, *jobId, type);
}

//  Qt3DCore::QTaskLogger::QTaskLogger(QSystemInformationService *service,
//      const quint32 jobType, const quint32 instance, Type type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QTaskLogger *ritual_ZN8Qt3DCore11QTaskLoggerC1EPNS_25QSystemInformationServiceEjjNS0_4TypeE(
    Qt3DCore::QSystemInformationService *service,
    quint32 jobType,
    quint32 instance,
    Qt3DCore::QTaskLogger::Type type) {
  return new Qt3DCore::QTaskLogger(service, jobType, instance, type);
}

//  Qt3DCore::QTaskLogger::~QTaskLogger()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore11QTaskLoggerD1Ev(Qt3DCore::QTaskLogger *self) {
  delete self;
}

//  void Qt3DCore::QTaskLogger::end(qint64 t)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore11QTaskLogger3endEx(
    Qt3DCore::QTaskLogger *self,
    qint64 t) {
  self->end(t);
}

//  qint64 Qt3DCore::QTaskLogger::restart()
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN8Qt3DCore11QTaskLogger7restartEv(
    Qt3DCore::QTaskLogger *self) {
  return self->restart();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::QTaskLogger::QTaskLogger(const Qt3DCore::QTaskLogger &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QTaskLogger *ritual_ZN8Qt3DCore11QTaskLoggerC1ERKS0_(
    const Qt3DCore::QTaskLogger *other) {
  return new Qt3DCore::QTaskLogger(*other);
}

//  reads the data member QSystemInformationService *
//      Qt3DCore::QTaskLogger::m_service
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationService *ritual_get_8Qt3DCore11QTaskLogger9m_service(
    Qt3DCore::QTaskLogger *self) {
  return self->m_service;
}

//  writes the data member QSystemInformationService *
//      Qt3DCore::QTaskLogger::m_service
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore11QTaskLogger9m_service(
    Qt3DCore::QTaskLogger *self,
    Qt3DCore::QSystemInformationService *value) {
  self->m_service = value;
}

//  reads the data member QSystemInformationServicePrivate::JobRunStats
//      Qt3DCore::QTaskLogger::m_stats
extern "C" Q_DECL_EXPORT
Qt3DCore::QSystemInformationServicePrivate::JobRunStats *ritual_get_8Qt3DCore11QTaskLogger7m_stats(
    Qt3DCore::QTaskLogger *self) {
  return &self->m_stats;
}

//  writes the data member QSystemInformationServicePrivate::JobRunStats
//      Qt3DCore::QTaskLogger::m_stats
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore11QTaskLogger7m_stats(
    Qt3DCore::QTaskLogger *self,
    const Qt3DCore::QSystemInformationServicePrivate::JobRunStats *value) {
  self->m_stats = *value;
}

//  reads the data member Type Qt3DCore::QTaskLogger::m_type
extern "C" Q_DECL_EXPORT
Qt3DCore::QTaskLogger::Type ritual_get_8Qt3DCore11QTaskLogger6m_type(
    Qt3DCore::QTaskLogger *self) {
  return self->m_type;
}

//  writes the data member Type Qt3DCore::QTaskLogger::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore11QTaskLogger6m_type(
    Qt3DCore::QTaskLogger *self,
    Qt3DCore::QTaskLogger::Type value) {
  self->m_type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QTaskLogger, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QTaskLogger() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QTaskLogger>());
}
