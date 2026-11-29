//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesystemlogging_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesystemlogging_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuick3DParticleSystemLogging::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QQuick3DParticleSystemLogging10metaObjectEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->metaObject();
}

//  void *QQuick3DParticleSystemLogging::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QQuick3DParticleSystemLogging11qt_metacastEPKc(
    QQuick3DParticleSystemLogging *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DParticleSystemLogging::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QQuick3DParticleSystemLogging11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DParticleSystemLogging *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DParticleSystemLogging::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QQuick3DParticleSystemLogging2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DParticleSystemLogging::tr(s, c, n));
}

//  void QQuick3DParticleSystemLogging::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging22qt_qmlMarker_anonymousEv(
    QQuick3DParticleSystemLogging *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuick3DParticleSystemLogging::QQuick3DParticleSystemLogging(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleSystemLogging *ritual_ZN29QQuick3DParticleSystemLoggingC1EP7QObject(
    QObject *parent) {
  return new QQuick3DParticleSystemLogging(parent);
}

//  int QQuick3DParticleSystemLogging::loggingInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQuick3DParticleSystemLogging15loggingIntervalEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->loggingInterval();
}

//  int QQuick3DParticleSystemLogging::updates() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQuick3DParticleSystemLogging7updatesEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->updates();
}

//  int QQuick3DParticleSystemLogging::particlesMax() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQuick3DParticleSystemLogging12particlesMaxEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->particlesMax();
}

//  int QQuick3DParticleSystemLogging::particlesUsed() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQuick3DParticleSystemLogging13particlesUsedEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->particlesUsed();
}

//  float QQuick3DParticleSystemLogging::time() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK29QQuick3DParticleSystemLogging4timeEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->time();
}

//  float QQuick3DParticleSystemLogging::timeAverage() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK29QQuick3DParticleSystemLogging11timeAverageEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->timeAverage();
}

//  float QQuick3DParticleSystemLogging::timeDeviation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK29QQuick3DParticleSystemLogging13timeDeviationEv(
    const QQuick3DParticleSystemLogging *self) {
  return self->timeDeviation();
}

//  void QQuick3DParticleSystemLogging::setLoggingInterval(int interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging18setLoggingIntervalEi(
    QQuick3DParticleSystemLogging *self,
    int interval) {
  self->setLoggingInterval(interval);
}

//  void QQuick3DParticleSystemLogging::loggingIntervalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging22loggingIntervalChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->loggingIntervalChanged();
}

//  void QQuick3DParticleSystemLogging::updatesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging14updatesChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->updatesChanged();
}

//  void QQuick3DParticleSystemLogging::particlesMaxChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging19particlesMaxChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->particlesMaxChanged();
}

//  void QQuick3DParticleSystemLogging::particlesUsedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging20particlesUsedChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->particlesUsedChanged();
}

//  void QQuick3DParticleSystemLogging::timeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging11timeChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->timeChanged();
}

//  void QQuick3DParticleSystemLogging::timeAverageChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging18timeAverageChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->timeAverageChanged();
}

//  void QQuick3DParticleSystemLogging::timeDeviationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging20timeDeviationChangedEv(
    QQuick3DParticleSystemLogging *self) {
  self->timeDeviationChanged();
}

//  void QQuick3DParticleSystemLogging::updateTimes(qint64 time)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging11updateTimesEx(
    QQuick3DParticleSystemLogging *self,
    qint64 time) {
  self->updateTimes(time);
}

//  void QQuick3DParticleSystemLogging::resetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleSystemLogging9resetDataEv(
    QQuick3DParticleSystemLogging *self) {
  self->resetData();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member int
//      QQuick3DParticleSystemLogging::m_loggingInterval
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleSystemLogging17m_loggingInterval(
    QQuick3DParticleSystemLogging *self) {
  return self->m_loggingInterval;
}

//  writes the data member int
//      QQuick3DParticleSystemLogging::m_loggingInterval
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging17m_loggingInterval(
    QQuick3DParticleSystemLogging *self,
    int value) {
  self->m_loggingInterval = value;
}

//  reads the data member int QQuick3DParticleSystemLogging::m_updates
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleSystemLogging9m_updates(
    QQuick3DParticleSystemLogging *self) {
  return self->m_updates;
}

//  writes the data member int QQuick3DParticleSystemLogging::m_updates
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging9m_updates(
    QQuick3DParticleSystemLogging *self,
    int value) {
  self->m_updates = value;
}

//  reads the data member int QQuick3DParticleSystemLogging::m_particlesMax
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleSystemLogging14m_particlesMax(
    QQuick3DParticleSystemLogging *self) {
  return self->m_particlesMax;
}

//  writes the data member int QQuick3DParticleSystemLogging::m_particlesMax
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging14m_particlesMax(
    QQuick3DParticleSystemLogging *self,
    int value) {
  self->m_particlesMax = value;
}

//  reads the data member int QQuick3DParticleSystemLogging::m_particlesUsed
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleSystemLogging15m_particlesUsed(
    QQuick3DParticleSystemLogging *self) {
  return self->m_particlesUsed;
}

//  writes the data member int QQuick3DParticleSystemLogging::m_particlesUsed
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging15m_particlesUsed(
    QQuick3DParticleSystemLogging *self,
    int value) {
  self->m_particlesUsed = value;
}

//  reads the data member float QQuick3DParticleSystemLogging::m_time
extern "C" Q_DECL_EXPORT
float ritual_get_29QQuick3DParticleSystemLogging6m_time(
    QQuick3DParticleSystemLogging *self) {
  return self->m_time;
}

//  writes the data member float QQuick3DParticleSystemLogging::m_time
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging6m_time(
    QQuick3DParticleSystemLogging *self,
    float value) {
  self->m_time = value;
}

//  reads the data member float QQuick3DParticleSystemLogging::m_timeAverage
extern "C" Q_DECL_EXPORT
float ritual_get_29QQuick3DParticleSystemLogging13m_timeAverage(
    QQuick3DParticleSystemLogging *self) {
  return self->m_timeAverage;
}

//  writes the data member float QQuick3DParticleSystemLogging::m_timeAverage
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging13m_timeAverage(
    QQuick3DParticleSystemLogging *self,
    float value) {
  self->m_timeAverage = value;
}

//  reads the data member float
//      QQuick3DParticleSystemLogging::m_timeDeviation
extern "C" Q_DECL_EXPORT
float ritual_get_29QQuick3DParticleSystemLogging15m_timeDeviation(
    QQuick3DParticleSystemLogging *self) {
  return self->m_timeDeviation;
}

//  writes the data member float
//      QQuick3DParticleSystemLogging::m_timeDeviation
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging15m_timeDeviation(
    QQuick3DParticleSystemLogging *self,
    float value) {
  self->m_timeDeviation = value;
}

//  reads the data member QList<float>
//      QQuick3DParticleSystemLogging::m_totalTimesList
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_29QQuick3DParticleSystemLogging16m_totalTimesList(
    QQuick3DParticleSystemLogging *self) {
  return &self->m_totalTimesList;
}

//  writes the data member QList<float>
//      QQuick3DParticleSystemLogging::m_totalTimesList
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleSystemLogging16m_totalTimesList(
    QQuick3DParticleSystemLogging *self,
    const QList<float> *value) {
  self->m_totalTimesList = *value;
}
