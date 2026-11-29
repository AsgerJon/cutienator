//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlerepeller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlerepeller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Only a class built on QQuick3DParticleRepeller may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DParticleRepeller : QQuick3DParticleRepeller {
  using QQuick3DParticleRepeller::prepareToAffect;
  using QQuick3DParticleRepeller::affectParticle;
};

//  const QMetaObject *QQuick3DParticleRepeller::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuick3DParticleRepeller10metaObjectEv(
    const QQuick3DParticleRepeller *self) {
  return self->metaObject();
}

//  void *QQuick3DParticleRepeller::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuick3DParticleRepeller11qt_metacastEPKc(
    QQuick3DParticleRepeller *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DParticleRepeller::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuick3DParticleRepeller11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DParticleRepeller *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DParticleRepeller::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QQuick3DParticleRepeller2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DParticleRepeller::tr(s, c, n));
}

//  QQuick3DParticleRepeller::QQuick3DParticleRepeller(QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleRepeller *ritual_ZN24QQuick3DParticleRepellerC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new QQuick3DParticleRepeller(parent);
}

//  float QQuick3DParticleRepeller::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK24QQuick3DParticleRepeller6radiusEv(
    const QQuick3DParticleRepeller *self) {
  return self->radius();
}

//  float QQuick3DParticleRepeller::outerRadius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK24QQuick3DParticleRepeller11outerRadiusEv(
    const QQuick3DParticleRepeller *self) {
  return self->outerRadius();
}

//  float QQuick3DParticleRepeller::strength() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK24QQuick3DParticleRepeller8strengthEv(
    const QQuick3DParticleRepeller *self) {
  return self->strength();
}

//  void QQuick3DParticleRepeller::setRadius(float radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller9setRadiusEf(
    QQuick3DParticleRepeller *self,
    float radius) {
  self->setRadius(radius);
}

//  void QQuick3DParticleRepeller::setOuterRadius(float radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller14setOuterRadiusEf(
    QQuick3DParticleRepeller *self,
    float radius) {
  self->setOuterRadius(radius);
}

//  void QQuick3DParticleRepeller::setStrength(float strength)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller11setStrengthEf(
    QQuick3DParticleRepeller *self,
    float strength) {
  self->setStrength(strength);
}

//  void QQuick3DParticleRepeller::radiusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller13radiusChangedEv(
    QQuick3DParticleRepeller *self) {
  self->radiusChanged();
}

//  void QQuick3DParticleRepeller::outerRadiusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller18outerRadiusChangedEv(
    QQuick3DParticleRepeller *self) {
  self->outerRadiusChanged();
}

//  void QQuick3DParticleRepeller::strengthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller15strengthChangedEv(
    QQuick3DParticleRepeller *self) {
  self->strengthChanged();
}

//  void QQuick3DParticleRepeller::prepareToAffect()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller15prepareToAffectEv(
    QQuick3DParticleRepeller *self) {
  self->prepareToAffect();
}

//  void QQuick3DParticleRepeller::affectParticle(const QQuick3DParticleData
//      &sd, QQuick3DParticleDataCurrent *d, float time)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DParticleRepeller14affectParticleERK20QQuick3DParticleDataP27QQuick3DParticleDataCurrentf(
    QQuick3DParticleRepeller *self,
    const QQuick3DParticleData *sd,
    QQuick3DParticleDataCurrent *d,
    float time) {
  self->affectParticle(*sd, d, time);
}

//  void QQuick3DParticleRepeller::prepareToAffect()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuick3DParticleRepeller15prepareToAffectEv(
    QQuick3DParticleRepeller *self) {
  static_cast<OwnQQuick3DParticleRepeller *>(self)->OwnQQuick3DParticleRepeller::prepareToAffect();
}

//  void QQuick3DParticleRepeller::affectParticle(const QQuick3DParticleData
//      &sd, QQuick3DParticleDataCurrent *d, float time)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuick3DParticleRepeller14affectParticleERK20QQuick3DParticleDataP27QQuick3DParticleDataCurrentf(
    QQuick3DParticleRepeller *self,
    const QQuick3DParticleData *sd,
    QQuick3DParticleDataCurrent *d,
    float time) {
  static_cast<OwnQQuick3DParticleRepeller *>(self)->OwnQQuick3DParticleRepeller::affectParticle(
      *sd,
      d,
      time);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float QQuick3DParticleRepeller::m_radius
extern "C" Q_DECL_EXPORT
float ritual_get_24QQuick3DParticleRepeller8m_radius(
    QQuick3DParticleRepeller *self) {
  return self->m_radius;
}

//  writes the data member float QQuick3DParticleRepeller::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DParticleRepeller8m_radius(
    QQuick3DParticleRepeller *self,
    float value) {
  self->m_radius = value;
}

//  reads the data member float QQuick3DParticleRepeller::m_outerRadius
extern "C" Q_DECL_EXPORT
float ritual_get_24QQuick3DParticleRepeller13m_outerRadius(
    QQuick3DParticleRepeller *self) {
  return self->m_outerRadius;
}

//  writes the data member float QQuick3DParticleRepeller::m_outerRadius
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DParticleRepeller13m_outerRadius(
    QQuick3DParticleRepeller *self,
    float value) {
  self->m_outerRadius = value;
}

//  reads the data member float QQuick3DParticleRepeller::m_strength
extern "C" Q_DECL_EXPORT
float ritual_get_24QQuick3DParticleRepeller10m_strength(
    QQuick3DParticleRepeller *self) {
  return self->m_strength;
}

//  writes the data member float QQuick3DParticleRepeller::m_strength
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DParticleRepeller10m_strength(
    QQuick3DParticleRepeller *self,
    float value) {
  self->m_strength = value;
}
