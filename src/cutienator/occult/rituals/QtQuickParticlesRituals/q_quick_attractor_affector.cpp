//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickpointattractor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickpointattractor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Only a class built on QQuickAttractorAffector may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickAttractorAffector : QQuickAttractorAffector {
  using QQuickAttractorAffector::affectParticle;
};

//  const QMetaObject *QQuickAttractorAffector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickAttractorAffector10metaObjectEv(
    const QQuickAttractorAffector *self) {
  return self->metaObject();
}

//  void *QQuickAttractorAffector::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickAttractorAffector11qt_metacastEPKc(
    QQuickAttractorAffector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickAttractorAffector::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickAttractorAffector11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickAttractorAffector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickAttractorAffector::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickAttractorAffector2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickAttractorAffector::tr(s, c, n));
}

//  QQuickAttractorAffector::QQuickAttractorAffector(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickAttractorAffector *ritual_ZN23QQuickAttractorAffectorC1EP10QQuickItem(
    QQuickItem *parent) {
  return new QQuickAttractorAffector(parent);
}

//  qreal QQuickAttractorAffector::strength() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK23QQuickAttractorAffector8strengthEv(
    const QQuickAttractorAffector *self) {
  return self->strength();
}

//  qreal QQuickAttractorAffector::pointX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK23QQuickAttractorAffector6pointXEv(
    const QQuickAttractorAffector *self) {
  return self->pointX();
}

//  qreal QQuickAttractorAffector::pointY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK23QQuickAttractorAffector6pointYEv(
    const QQuickAttractorAffector *self) {
  return self->pointY();
}

//  AffectableParameters QQuickAttractorAffector::affectedParameter() const
extern "C" Q_DECL_EXPORT
QQuickAttractorAffector::AffectableParameters ritual_ZNK23QQuickAttractorAffector17affectedParameterEv(
    const QQuickAttractorAffector *self) {
  return self->affectedParameter();
}

//  Proportion QQuickAttractorAffector::proportionalToDistance() const
extern "C" Q_DECL_EXPORT
QQuickAttractorAffector::Proportion ritual_ZNK23QQuickAttractorAffector22proportionalToDistanceEv(
    const QQuickAttractorAffector *self) {
  return self->proportionalToDistance();
}

//  void QQuickAttractorAffector::strengthChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector15strengthChangedEd(
    QQuickAttractorAffector *self,
    qreal arg) {
  self->strengthChanged(arg);
}

//  void QQuickAttractorAffector::pointXChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector13pointXChangedEd(
    QQuickAttractorAffector *self,
    qreal arg) {
  self->pointXChanged(arg);
}

//  void QQuickAttractorAffector::pointYChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector13pointYChangedEd(
    QQuickAttractorAffector *self,
    qreal arg) {
  self->pointYChanged(arg);
}

//  void
//      QQuickAttractorAffector::affectedParameterChanged(AffectableParameter
//      s arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector24affectedParameterChangedENS_20AffectableParametersE(
    QQuickAttractorAffector *self,
    QQuickAttractorAffector::AffectableParameters arg) {
  self->affectedParameterChanged(arg);
}

//  void QQuickAttractorAffector::proportionalToDistanceChanged(Proportion
//      arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector29proportionalToDistanceChangedENS_10ProportionE(
    QQuickAttractorAffector *self,
    QQuickAttractorAffector::Proportion arg) {
  self->proportionalToDistanceChanged(arg);
}

//  void QQuickAttractorAffector::setStrength(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector11setStrengthEd(
    QQuickAttractorAffector *self,
    qreal arg) {
  self->setStrength(arg);
}

//  void QQuickAttractorAffector::setPointX(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector9setPointXEd(
    QQuickAttractorAffector *self,
    qreal arg) {
  self->setPointX(arg);
}

//  void QQuickAttractorAffector::setPointY(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector9setPointYEd(
    QQuickAttractorAffector *self,
    qreal arg) {
  self->setPointY(arg);
}

//  void QQuickAttractorAffector::setAffectedParameter(AffectableParameters
//      arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector20setAffectedParameterENS_20AffectableParametersE(
    QQuickAttractorAffector *self,
    QQuickAttractorAffector::AffectableParameters arg) {
  self->setAffectedParameter(arg);
}

//  void QQuickAttractorAffector::setProportionalToDistance(Proportion arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAttractorAffector25setProportionalToDistanceENS_10ProportionE(
    QQuickAttractorAffector *self,
    QQuickAttractorAffector::Proportion arg) {
  self->setProportionalToDistance(arg);
}

//  bool QQuickAttractorAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQuickAttractorAffector14affectParticleEP18QQuickParticleDatad(
    QQuickAttractorAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return self->affectParticle(d, dt);
}

//  bool QQuickAttractorAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QQuickAttractorAffector14affectParticleEP18QQuickParticleDatad(
    QQuickAttractorAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return static_cast<OwnQQuickAttractorAffector *>(self)->OwnQQuickAttractorAffector::affectParticle(
      d,
      dt);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickAttractorAffector::m_strength
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QQuickAttractorAffector10m_strength(
    QQuickAttractorAffector *self) {
  return self->m_strength;
}

//  writes the data member qreal QQuickAttractorAffector::m_strength
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickAttractorAffector10m_strength(
    QQuickAttractorAffector *self,
    qreal value) {
  self->m_strength = value;
}

//  reads the data member qreal QQuickAttractorAffector::m_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QQuickAttractorAffector3m_x(
    QQuickAttractorAffector *self) {
  return self->m_x;
}

//  writes the data member qreal QQuickAttractorAffector::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickAttractorAffector3m_x(
    QQuickAttractorAffector *self,
    qreal value) {
  self->m_x = value;
}

//  reads the data member qreal QQuickAttractorAffector::m_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QQuickAttractorAffector3m_y(
    QQuickAttractorAffector *self) {
  return self->m_y;
}

//  writes the data member qreal QQuickAttractorAffector::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickAttractorAffector3m_y(
    QQuickAttractorAffector *self,
    qreal value) {
  self->m_y = value;
}

//  reads the data member AffectableParameters
//      QQuickAttractorAffector::m_physics
extern "C" Q_DECL_EXPORT
QQuickAttractorAffector::AffectableParameters ritual_get_23QQuickAttractorAffector9m_physics(
    QQuickAttractorAffector *self) {
  return self->m_physics;
}

//  writes the data member AffectableParameters
//      QQuickAttractorAffector::m_physics
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickAttractorAffector9m_physics(
    QQuickAttractorAffector *self,
    QQuickAttractorAffector::AffectableParameters value) {
  self->m_physics = value;
}

//  reads the data member Proportion
//      QQuickAttractorAffector::m_proportionalToDistance
extern "C" Q_DECL_EXPORT
QQuickAttractorAffector::Proportion ritual_get_23QQuickAttractorAffector24m_proportionalToDistance(
    QQuickAttractorAffector *self) {
  return self->m_proportionalToDistance;
}

//  writes the data member Proportion
//      QQuickAttractorAffector::m_proportionalToDistance
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickAttractorAffector24m_proportionalToDistance(
    QQuickAttractorAffector *self,
    QQuickAttractorAffector::Proportion value) {
  self->m_proportionalToDistance = value;
}
