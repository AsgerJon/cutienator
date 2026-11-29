//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickgravity_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickgravity_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Only a class built on QQuickGravityAffector may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickGravityAffector : QQuickGravityAffector {
  using QQuickGravityAffector::affectParticle;
};

//  const QMetaObject *QQuickGravityAffector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuickGravityAffector10metaObjectEv(
    const QQuickGravityAffector *self) {
  return self->metaObject();
}

//  void *QQuickGravityAffector::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuickGravityAffector11qt_metacastEPKc(
    QQuickGravityAffector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickGravityAffector::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuickGravityAffector11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickGravityAffector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickGravityAffector::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuickGravityAffector2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickGravityAffector::tr(s, c, n));
}

//  QQuickGravityAffector::QQuickGravityAffector(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickGravityAffector *ritual_ZN21QQuickGravityAffectorC1EP10QQuickItem(
    QQuickItem *parent) {
  return new QQuickGravityAffector(parent);
}

//  qreal QQuickGravityAffector::magnitude() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickGravityAffector9magnitudeEv(
    const QQuickGravityAffector *self) {
  return self->magnitude();
}

//  qreal QQuickGravityAffector::angle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickGravityAffector5angleEv(
    const QQuickGravityAffector *self) {
  return self->angle();
}

//  bool QQuickGravityAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickGravityAffector14affectParticleEP18QQuickParticleDatad(
    QQuickGravityAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return self->affectParticle(d, dt);
}

//  void QQuickGravityAffector::magnitudeChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickGravityAffector16magnitudeChangedEd(
    QQuickGravityAffector *self,
    qreal arg) {
  self->magnitudeChanged(arg);
}

//  void QQuickGravityAffector::angleChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickGravityAffector12angleChangedEd(
    QQuickGravityAffector *self,
    qreal arg) {
  self->angleChanged(arg);
}

//  void QQuickGravityAffector::setMagnitude(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickGravityAffector12setMagnitudeEd(
    QQuickGravityAffector *self,
    qreal arg) {
  self->setMagnitude(arg);
}

//  void QQuickGravityAffector::setAcceleration(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickGravityAffector15setAccelerationEd(
    QQuickGravityAffector *self,
    qreal arg) {
  self->setAcceleration(arg);
}

//  void QQuickGravityAffector::setAngle(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickGravityAffector8setAngleEd(
    QQuickGravityAffector *self,
    qreal arg) {
  self->setAngle(arg);
}

//  bool QQuickGravityAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QQuickGravityAffector14affectParticleEP18QQuickParticleDatad(
    QQuickGravityAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return static_cast<OwnQQuickGravityAffector *>(self)->OwnQQuickGravityAffector::affectParticle(
      d,
      dt);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickGravityAffector::m_magnitude
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickGravityAffector11m_magnitude(
    QQuickGravityAffector *self) {
  return self->m_magnitude;
}

//  writes the data member qreal QQuickGravityAffector::m_magnitude
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickGravityAffector11m_magnitude(
    QQuickGravityAffector *self,
    qreal value) {
  self->m_magnitude = value;
}

//  reads the data member qreal QQuickGravityAffector::m_angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickGravityAffector7m_angle(
    QQuickGravityAffector *self) {
  return self->m_angle;
}

//  writes the data member qreal QQuickGravityAffector::m_angle
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickGravityAffector7m_angle(
    QQuickGravityAffector *self,
    qreal value) {
  self->m_angle = value;
}

//  reads the data member bool QQuickGravityAffector::m_needRecalc
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickGravityAffector12m_needRecalc(
    QQuickGravityAffector *self) {
  return self->m_needRecalc;
}

//  writes the data member bool QQuickGravityAffector::m_needRecalc
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickGravityAffector12m_needRecalc(
    QQuickGravityAffector *self,
    bool value) {
  self->m_needRecalc = value;
}

//  reads the data member qreal QQuickGravityAffector::m_dx
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickGravityAffector4m_dx(QQuickGravityAffector *self) {
  return self->m_dx;
}

//  writes the data member qreal QQuickGravityAffector::m_dx
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickGravityAffector4m_dx(
    QQuickGravityAffector *self,
    qreal value) {
  self->m_dx = value;
}

//  reads the data member qreal QQuickGravityAffector::m_dy
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickGravityAffector4m_dy(QQuickGravityAffector *self) {
  return self->m_dy;
}

//  writes the data member qreal QQuickGravityAffector::m_dy
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickGravityAffector4m_dy(
    QQuickGravityAffector *self,
    qreal value) {
  self->m_dy = value;
}
