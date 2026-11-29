//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlewander_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlewander_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Only a class built on QQuick3DParticleWander may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DParticleWander : QQuick3DParticleWander {
  using QQuick3DParticleWander::affectParticle;
};

//  const QMetaObject *QQuick3DParticleWander::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQuick3DParticleWander10metaObjectEv(
    const QQuick3DParticleWander *self) {
  return self->metaObject();
}

//  void *QQuick3DParticleWander::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQuick3DParticleWander11qt_metacastEPKc(
    QQuick3DParticleWander *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DParticleWander::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuick3DParticleWander11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DParticleWander *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DParticleWander::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QQuick3DParticleWander2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DParticleWander::tr(s, c, n));
}

//  QQuick3DParticleWander::QQuick3DParticleWander(QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleWander *ritual_ZN22QQuick3DParticleWanderC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new QQuick3DParticleWander(parent);
}

//  const QVector3D &QQuick3DParticleWander::globalAmount() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK22QQuick3DParticleWander12globalAmountEv(
    const QQuick3DParticleWander *self) {
  return new QVector3D(self->globalAmount());
}

//  const QVector3D &QQuick3DParticleWander::globalPace() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK22QQuick3DParticleWander10globalPaceEv(
    const QQuick3DParticleWander *self) {
  return new QVector3D(self->globalPace());
}

//  const QVector3D &QQuick3DParticleWander::globalPaceStart() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK22QQuick3DParticleWander15globalPaceStartEv(
    const QQuick3DParticleWander *self) {
  return new QVector3D(self->globalPaceStart());
}

//  const QVector3D &QQuick3DParticleWander::uniqueAmount() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK22QQuick3DParticleWander12uniqueAmountEv(
    const QQuick3DParticleWander *self) {
  return new QVector3D(self->uniqueAmount());
}

//  const QVector3D &QQuick3DParticleWander::uniquePace() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK22QQuick3DParticleWander10uniquePaceEv(
    const QQuick3DParticleWander *self) {
  return new QVector3D(self->uniquePace());
}

//  float QQuick3DParticleWander::uniqueAmountVariation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK22QQuick3DParticleWander21uniqueAmountVariationEv(
    const QQuick3DParticleWander *self) {
  return self->uniqueAmountVariation();
}

//  float QQuick3DParticleWander::uniquePaceVariation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK22QQuick3DParticleWander19uniquePaceVariationEv(
    const QQuick3DParticleWander *self) {
  return self->uniquePaceVariation();
}

//  int QQuick3DParticleWander::fadeInDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuick3DParticleWander14fadeInDurationEv(
    const QQuick3DParticleWander *self) {
  return self->fadeInDuration();
}

//  int QQuick3DParticleWander::fadeOutDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuick3DParticleWander15fadeOutDurationEv(
    const QQuick3DParticleWander *self) {
  return self->fadeOutDuration();
}

//  void QQuick3DParticleWander::setGlobalAmount(const QVector3D
//      &globalAmount)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander15setGlobalAmountERK9QVector3D(
    QQuick3DParticleWander *self,
    const QVector3D *globalAmount) {
  self->setGlobalAmount(*globalAmount);
}

//  void QQuick3DParticleWander::setGlobalPace(const QVector3D &globalPace)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander13setGlobalPaceERK9QVector3D(
    QQuick3DParticleWander *self,
    const QVector3D *globalPace) {
  self->setGlobalPace(*globalPace);
}

//  void QQuick3DParticleWander::setGlobalPaceStart(const QVector3D
//      &globalPaceStart)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander18setGlobalPaceStartERK9QVector3D(
    QQuick3DParticleWander *self,
    const QVector3D *globalPaceStart) {
  self->setGlobalPaceStart(*globalPaceStart);
}

//  void QQuick3DParticleWander::setUniqueAmount(const QVector3D
//      &uniqueAmount)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander15setUniqueAmountERK9QVector3D(
    QQuick3DParticleWander *self,
    const QVector3D *uniqueAmount) {
  self->setUniqueAmount(*uniqueAmount);
}

//  void QQuick3DParticleWander::setUniquePace(const QVector3D &uniquePace)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander13setUniquePaceERK9QVector3D(
    QQuick3DParticleWander *self,
    const QVector3D *uniquePace) {
  self->setUniquePace(*uniquePace);
}

//  void QQuick3DParticleWander::setUniqueAmountVariation(float
//      uniqueAmountVariation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander24setUniqueAmountVariationEf(
    QQuick3DParticleWander *self,
    float uniqueAmountVariation) {
  self->setUniqueAmountVariation(uniqueAmountVariation);
}

//  void QQuick3DParticleWander::setUniquePaceVariation(float
//      uniquePaceVariation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander22setUniquePaceVariationEf(
    QQuick3DParticleWander *self,
    float uniquePaceVariation) {
  self->setUniquePaceVariation(uniquePaceVariation);
}

//  void QQuick3DParticleWander::setFadeInDuration(int fadeInDuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander17setFadeInDurationEi(
    QQuick3DParticleWander *self,
    int fadeInDuration) {
  self->setFadeInDuration(fadeInDuration);
}

//  void QQuick3DParticleWander::setFadeOutDuration(int fadeOutDuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander18setFadeOutDurationEi(
    QQuick3DParticleWander *self,
    int fadeOutDuration) {
  self->setFadeOutDuration(fadeOutDuration);
}

//  void QQuick3DParticleWander::globalAmountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander19globalAmountChangedEv(
    QQuick3DParticleWander *self) {
  self->globalAmountChanged();
}

//  void QQuick3DParticleWander::globalPaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander17globalPaceChangedEv(
    QQuick3DParticleWander *self) {
  self->globalPaceChanged();
}

//  void QQuick3DParticleWander::globalPaceStartChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander22globalPaceStartChangedEv(
    QQuick3DParticleWander *self) {
  self->globalPaceStartChanged();
}

//  void QQuick3DParticleWander::uniqueAmountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander19uniqueAmountChangedEv(
    QQuick3DParticleWander *self) {
  self->uniqueAmountChanged();
}

//  void QQuick3DParticleWander::uniquePaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander17uniquePaceChangedEv(
    QQuick3DParticleWander *self) {
  self->uniquePaceChanged();
}

//  void QQuick3DParticleWander::uniqueAmountVariationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander28uniqueAmountVariationChangedEv(
    QQuick3DParticleWander *self) {
  self->uniqueAmountVariationChanged();
}

//  void QQuick3DParticleWander::uniquePaceVariationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander26uniquePaceVariationChangedEv(
    QQuick3DParticleWander *self) {
  self->uniquePaceVariationChanged();
}

//  void QQuick3DParticleWander::fadeInDurationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander21fadeInDurationChangedEv(
    QQuick3DParticleWander *self) {
  self->fadeInDurationChanged();
}

//  void QQuick3DParticleWander::fadeOutDurationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander22fadeOutDurationChangedEv(
    QQuick3DParticleWander *self) {
  self->fadeOutDurationChanged();
}

//  void QQuick3DParticleWander::affectParticle(const QQuick3DParticleData
//      &sd, QQuick3DParticleDataCurrent *d, float time)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleWander14affectParticleERK20QQuick3DParticleDataP27QQuick3DParticleDataCurrentf(
    QQuick3DParticleWander *self,
    const QQuick3DParticleData *sd,
    QQuick3DParticleDataCurrent *d,
    float time) {
  self->affectParticle(*sd, d, time);
}

//  void QQuick3DParticleWander::affectParticle(const QQuick3DParticleData
//      &sd, QQuick3DParticleDataCurrent *d, float time)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuick3DParticleWander14affectParticleERK20QQuick3DParticleDataP27QQuick3DParticleDataCurrentf(
    QQuick3DParticleWander *self,
    const QQuick3DParticleData *sd,
    QQuick3DParticleDataCurrent *d,
    float time) {
  static_cast<OwnQQuick3DParticleWander *>(self)->OwnQQuick3DParticleWander::affectParticle(
      *sd,
      d,
      time);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVector3D QQuick3DParticleWander::m_globalAmount
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QQuick3DParticleWander14m_globalAmount(
    QQuick3DParticleWander *self) {
  return &self->m_globalAmount;
}

//  writes the data member QVector3D QQuick3DParticleWander::m_globalAmount
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander14m_globalAmount(
    QQuick3DParticleWander *self,
    const QVector3D *value) {
  self->m_globalAmount = *value;
}

//  reads the data member QVector3D QQuick3DParticleWander::m_globalPace
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QQuick3DParticleWander12m_globalPace(
    QQuick3DParticleWander *self) {
  return &self->m_globalPace;
}

//  writes the data member QVector3D QQuick3DParticleWander::m_globalPace
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander12m_globalPace(
    QQuick3DParticleWander *self,
    const QVector3D *value) {
  self->m_globalPace = *value;
}

//  reads the data member QVector3D QQuick3DParticleWander::m_globalPaceStart
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QQuick3DParticleWander17m_globalPaceStart(
    QQuick3DParticleWander *self) {
  return &self->m_globalPaceStart;
}

//  writes the data member QVector3D
//      QQuick3DParticleWander::m_globalPaceStart
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander17m_globalPaceStart(
    QQuick3DParticleWander *self,
    const QVector3D *value) {
  self->m_globalPaceStart = *value;
}

//  reads the data member QVector3D QQuick3DParticleWander::m_uniqueAmount
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QQuick3DParticleWander14m_uniqueAmount(
    QQuick3DParticleWander *self) {
  return &self->m_uniqueAmount;
}

//  writes the data member QVector3D QQuick3DParticleWander::m_uniqueAmount
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander14m_uniqueAmount(
    QQuick3DParticleWander *self,
    const QVector3D *value) {
  self->m_uniqueAmount = *value;
}

//  reads the data member QVector3D QQuick3DParticleWander::m_uniquePace
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QQuick3DParticleWander12m_uniquePace(
    QQuick3DParticleWander *self) {
  return &self->m_uniquePace;
}

//  writes the data member QVector3D QQuick3DParticleWander::m_uniquePace
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander12m_uniquePace(
    QQuick3DParticleWander *self,
    const QVector3D *value) {
  self->m_uniquePace = *value;
}

//  reads the data member float
//      QQuick3DParticleWander::m_uniqueAmountVariation
extern "C" Q_DECL_EXPORT
float ritual_get_22QQuick3DParticleWander23m_uniqueAmountVariation(
    QQuick3DParticleWander *self) {
  return self->m_uniqueAmountVariation;
}

//  writes the data member float
//      QQuick3DParticleWander::m_uniqueAmountVariation
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander23m_uniqueAmountVariation(
    QQuick3DParticleWander *self,
    float value) {
  self->m_uniqueAmountVariation = value;
}

//  reads the data member float QQuick3DParticleWander::m_uniquePaceVariation
extern "C" Q_DECL_EXPORT
float ritual_get_22QQuick3DParticleWander21m_uniquePaceVariation(
    QQuick3DParticleWander *self) {
  return self->m_uniquePaceVariation;
}

//  writes the data member float
//      QQuick3DParticleWander::m_uniquePaceVariation
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander21m_uniquePaceVariation(
    QQuick3DParticleWander *self,
    float value) {
  self->m_uniquePaceVariation = value;
}

//  reads the data member int QQuick3DParticleWander::m_fadeInDuration
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuick3DParticleWander16m_fadeInDuration(
    QQuick3DParticleWander *self) {
  return self->m_fadeInDuration;
}

//  writes the data member int QQuick3DParticleWander::m_fadeInDuration
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander16m_fadeInDuration(
    QQuick3DParticleWander *self,
    int value) {
  self->m_fadeInDuration = value;
}

//  reads the data member int QQuick3DParticleWander::m_fadeOutDuration
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuick3DParticleWander17m_fadeOutDuration(
    QQuick3DParticleWander *self) {
  return self->m_fadeOutDuration;
}

//  writes the data member int QQuick3DParticleWander::m_fadeOutDuration
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleWander17m_fadeOutDuration(
    QQuick3DParticleWander *self,
    int value) {
  self->m_fadeOutDuration = value;
}
