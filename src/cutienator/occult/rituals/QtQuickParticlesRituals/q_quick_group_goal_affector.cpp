//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickgroupgoal_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickgroupgoal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Only a class built on QQuickGroupGoalAffector may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickGroupGoalAffector : QQuickGroupGoalAffector {
  using QQuickGroupGoalAffector::affectParticle;
};

//  const QMetaObject *QQuickGroupGoalAffector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickGroupGoalAffector10metaObjectEv(
    const QQuickGroupGoalAffector *self) {
  return self->metaObject();
}

//  void *QQuickGroupGoalAffector::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickGroupGoalAffector11qt_metacastEPKc(
    QQuickGroupGoalAffector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickGroupGoalAffector::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickGroupGoalAffector11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickGroupGoalAffector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickGroupGoalAffector::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickGroupGoalAffector2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickGroupGoalAffector::tr(s, c, n));
}

//  QQuickGroupGoalAffector::QQuickGroupGoalAffector(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickGroupGoalAffector *ritual_ZN23QQuickGroupGoalAffectorC1EP10QQuickItem(
    QQuickItem *parent) {
  return new QQuickGroupGoalAffector(parent);
}

//  QString QQuickGroupGoalAffector::goalState() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QQuickGroupGoalAffector9goalStateEv(
    const QQuickGroupGoalAffector *self) {
  return new QString(self->goalState());
}

//  bool QQuickGroupGoalAffector::jump() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickGroupGoalAffector4jumpEv(
    const QQuickGroupGoalAffector *self) {
  return self->jump();
}

//  bool QQuickGroupGoalAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQuickGroupGoalAffector14affectParticleEP18QQuickParticleDatad(
    QQuickGroupGoalAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return self->affectParticle(d, dt);
}

//  void QQuickGroupGoalAffector::goalStateChanged(const QString &arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickGroupGoalAffector16goalStateChangedERK7QString(
    QQuickGroupGoalAffector *self,
    const QString *arg) {
  self->goalStateChanged(*arg);
}

//  void QQuickGroupGoalAffector::jumpChanged(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickGroupGoalAffector11jumpChangedEb(
    QQuickGroupGoalAffector *self,
    bool arg) {
  self->jumpChanged(arg);
}

//  void QQuickGroupGoalAffector::setGoalState(const QString &arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickGroupGoalAffector12setGoalStateERK7QString(
    QQuickGroupGoalAffector *self,
    const QString *arg) {
  self->setGoalState(*arg);
}

//  void QQuickGroupGoalAffector::setJump(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickGroupGoalAffector7setJumpEb(
    QQuickGroupGoalAffector *self,
    bool arg) {
  self->setJump(arg);
}

//  bool QQuickGroupGoalAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QQuickGroupGoalAffector14affectParticleEP18QQuickParticleDatad(
    QQuickGroupGoalAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return static_cast<OwnQQuickGroupGoalAffector *>(self)->OwnQQuickGroupGoalAffector::affectParticle(
      d,
      dt);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QQuickGroupGoalAffector::m_goalState
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QQuickGroupGoalAffector11m_goalState(
    QQuickGroupGoalAffector *self) {
  return new QString(self->m_goalState);
}

//  writes the data member QString QQuickGroupGoalAffector::m_goalState
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickGroupGoalAffector11m_goalState(
    QQuickGroupGoalAffector *self,
    const QString *value) {
  self->m_goalState = *value;
}

//  reads the data member bool QQuickGroupGoalAffector::m_jump
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuickGroupGoalAffector6m_jump(
    QQuickGroupGoalAffector *self) {
  return self->m_jump;
}

//  writes the data member bool QQuickGroupGoalAffector::m_jump
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickGroupGoalAffector6m_jump(
    QQuickGroupGoalAffector *self,
    bool value) {
  self->m_jump = value;
}
