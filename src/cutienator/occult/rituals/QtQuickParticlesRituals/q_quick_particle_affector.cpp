//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickparticleaffector_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticleaffector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Only a class built on QQuickParticleAffector may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickParticleAffector : QQuickParticleAffector {
  using QQuickParticleAffector::affectParticle;
  using QQuickParticleAffector::componentComplete;
};

//  const QMetaObject *QQuickParticleAffector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQuickParticleAffector10metaObjectEv(
    const QQuickParticleAffector *self) {
  return self->metaObject();
}

//  void *QQuickParticleAffector::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQuickParticleAffector11qt_metacastEPKc(
    QQuickParticleAffector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickParticleAffector::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickParticleAffector11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickParticleAffector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickParticleAffector::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QQuickParticleAffector2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickParticleAffector::tr(s, c, n));
}

//  void QQuickParticleAffector::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector24qt_qmlMarker_uncreatableEv(
    QQuickParticleAffector *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickParticleAffector::QQuickParticleAffector(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickParticleAffector *ritual_ZN22QQuickParticleAffectorC1EP10QQuickItem(
    QQuickItem *parent) {
  return new QQuickParticleAffector(parent);
}

//  void QQuickParticleAffector::affectSystem(qreal dt)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector12affectSystemEd(
    QQuickParticleAffector *self,
    qreal dt) {
  self->affectSystem(dt);
}

//  void QQuickParticleAffector::reset(QQuickParticleData *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector5resetEP18QQuickParticleData(
    QQuickParticleAffector *self,
    QQuickParticleData *a0) {
  self->reset(a0);
}

//  QQuickParticleSystem *QQuickParticleAffector::system() const
extern "C" Q_DECL_EXPORT
QQuickParticleSystem *ritual_ZNK22QQuickParticleAffector6systemEv(
    const QQuickParticleAffector *self) {
  return self->system();
}

//  QStringList QQuickParticleAffector::groups() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK22QQuickParticleAffector6groupsEv(
    const QQuickParticleAffector *self) {
  return new QList<QString>(self->groups());
}

//  bool QQuickParticleAffector::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickParticleAffector7enabledEv(
    const QQuickParticleAffector *self) {
  return self->enabled();
}

//  bool QQuickParticleAffector::onceOff() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickParticleAffector7onceOffEv(
    const QQuickParticleAffector *self) {
  return self->onceOff();
}

//  QQuickParticleExtruder *QQuickParticleAffector::shape() const
extern "C" Q_DECL_EXPORT
QQuickParticleExtruder *ritual_ZNK22QQuickParticleAffector5shapeEv(
    const QQuickParticleAffector *self) {
  return self->shape();
}

//  QStringList QQuickParticleAffector::whenCollidingWith() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK22QQuickParticleAffector17whenCollidingWithEv(
    const QQuickParticleAffector *self) {
  return new QList<QString>(self->whenCollidingWith());
}

//  void QQuickParticleAffector::systemChanged(QQuickParticleSystem *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector13systemChangedEP20QQuickParticleSystem(
    QQuickParticleAffector *self,
    QQuickParticleSystem *arg) {
  self->systemChanged(arg);
}

//  void QQuickParticleAffector::groupsChanged(const QStringList &arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector13groupsChangedERK5QListI7QStringE(
    QQuickParticleAffector *self,
    const QList<QString> *arg) {
  self->groupsChanged(*arg);
}

//  void QQuickParticleAffector::enabledChanged(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector14enabledChangedEb(
    QQuickParticleAffector *self,
    bool arg) {
  self->enabledChanged(arg);
}

//  void QQuickParticleAffector::onceChanged(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector11onceChangedEb(
    QQuickParticleAffector *self,
    bool arg) {
  self->onceChanged(arg);
}

//  void QQuickParticleAffector::shapeChanged(QQuickParticleExtruder *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector12shapeChangedEP22QQuickParticleExtruder(
    QQuickParticleAffector *self,
    QQuickParticleExtruder *arg) {
  self->shapeChanged(arg);
}

//  void QQuickParticleAffector::affected(qreal x, qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector8affectedEdd(
    QQuickParticleAffector *self,
    qreal x,
    qreal y) {
  self->affected(x, y);
}

//  void QQuickParticleAffector::whenCollidingWithChanged(const QStringList
//      &arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector24whenCollidingWithChangedERK5QListI7QStringE(
    QQuickParticleAffector *self,
    const QList<QString> *arg) {
  self->whenCollidingWithChanged(*arg);
}

//  void QQuickParticleAffector::setSystem(QQuickParticleSystem *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector9setSystemEP20QQuickParticleSystem(
    QQuickParticleAffector *self,
    QQuickParticleSystem *arg) {
  self->setSystem(arg);
}

//  void QQuickParticleAffector::setGroups(const QStringList &arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector9setGroupsERK5QListI7QStringE(
    QQuickParticleAffector *self,
    const QList<QString> *arg) {
  self->setGroups(*arg);
}

//  void QQuickParticleAffector::setEnabled(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector10setEnabledEb(
    QQuickParticleAffector *self,
    bool arg) {
  self->setEnabled(arg);
}

//  void QQuickParticleAffector::setOnceOff(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector10setOnceOffEb(
    QQuickParticleAffector *self,
    bool arg) {
  self->setOnceOff(arg);
}

//  void QQuickParticleAffector::setShape(QQuickParticleExtruder *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector8setShapeEP22QQuickParticleExtruder(
    QQuickParticleAffector *self,
    QQuickParticleExtruder *arg) {
  self->setShape(arg);
}

//  void QQuickParticleAffector::setWhenCollidingWith(const QStringList &arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector20setWhenCollidingWithERK5QListI7QStringE(
    QQuickParticleAffector *self,
    const QList<QString> *arg) {
  self->setWhenCollidingWith(*arg);
}

//  void QQuickParticleAffector::updateOffsets()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector13updateOffsetsEv(
    QQuickParticleAffector *self) {
  self->updateOffsets();
}

//  bool QQuickParticleAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickParticleAffector14affectParticleEP18QQuickParticleDatad(
    QQuickParticleAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return self->affectParticle(d, dt);
}

//  bool QQuickParticleAffector::activeGroup(int g)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickParticleAffector11activeGroupEi(
    QQuickParticleAffector *self,
    int g) {
  return self->activeGroup(g);
}

//  bool QQuickParticleAffector::shouldAffect(QQuickParticleData *datum)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickParticleAffector12shouldAffectEP18QQuickParticleData(
    QQuickParticleAffector *self,
    QQuickParticleData *datum) {
  return self->shouldAffect(datum);
}

//  void QQuickParticleAffector::postAffect(QQuickParticleData *datum)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector10postAffectEP18QQuickParticleData(
    QQuickParticleAffector *self,
    QQuickParticleData *datum) {
  self->postAffect(datum);
}

//  void QQuickParticleAffector::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleAffector17componentCompleteEv(
    QQuickParticleAffector *self) {
  self->componentComplete();
}

//  bool QQuickParticleAffector::isAffectedConnected()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickParticleAffector19isAffectedConnectedEv(
    QQuickParticleAffector *self) {
  return self->isAffectedConnected();
}

//  bool QQuickParticleAffector::isColliding(QQuickParticleData *d) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickParticleAffector11isCollidingEP18QQuickParticleData(
    const QQuickParticleAffector *self,
    QQuickParticleData *d) {
  return self->isColliding(d);
}

//  void QQuickParticleAffector::affectSystem(qreal dt)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickParticleAffector12affectSystemEd(
    QQuickParticleAffector *self,
    qreal dt) {
  self->QQuickParticleAffector::affectSystem(dt);
}

//  void QQuickParticleAffector::reset(QQuickParticleData *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickParticleAffector5resetEP18QQuickParticleData(
    QQuickParticleAffector *self,
    QQuickParticleData *a0) {
  self->QQuickParticleAffector::reset(a0);
}

//  bool QQuickParticleAffector::affectParticle(QQuickParticleData *d, qreal
//      dt)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN22QQuickParticleAffector14affectParticleEP18QQuickParticleDatad(
    QQuickParticleAffector *self,
    QQuickParticleData *d,
    qreal dt) {
  return static_cast<OwnQQuickParticleAffector *>(self)->OwnQQuickParticleAffector::affectParticle(
      d,
      dt);
}

//  void QQuickParticleAffector::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickParticleAffector17componentCompleteEv(
    QQuickParticleAffector *self) {
  static_cast<OwnQQuickParticleAffector *>(self)->OwnQQuickParticleAffector::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  reads the data member bool QQuickParticleAffector::m_needsReset
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickParticleAffector12m_needsReset(
    QQuickParticleAffector *self) {
  return self->m_needsReset;
}

//  writes the data member bool QQuickParticleAffector::m_needsReset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector12m_needsReset(
    QQuickParticleAffector *self,
    bool value) {
  self->m_needsReset = value;
}

//  reads the data member bool QQuickParticleAffector::m_ignoresTime
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickParticleAffector13m_ignoresTime(
    QQuickParticleAffector *self) {
  return self->m_ignoresTime;
}

//  writes the data member bool QQuickParticleAffector::m_ignoresTime
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector13m_ignoresTime(
    QQuickParticleAffector *self,
    bool value) {
  self->m_ignoresTime = value;
}

//  reads the data member bool QQuickParticleAffector::m_onceOff
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickParticleAffector9m_onceOff(
    QQuickParticleAffector *self) {
  return self->m_onceOff;
}

//  writes the data member bool QQuickParticleAffector::m_onceOff
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector9m_onceOff(
    QQuickParticleAffector *self,
    bool value) {
  self->m_onceOff = value;
}

//  reads the data member bool QQuickParticleAffector::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickParticleAffector9m_enabled(
    QQuickParticleAffector *self) {
  return self->m_enabled;
}

//  writes the data member bool QQuickParticleAffector::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector9m_enabled(
    QQuickParticleAffector *self,
    bool value) {
  self->m_enabled = value;
}

//  reads the data member QQuickParticleSystem *
//      QQuickParticleAffector::m_system
extern "C" Q_DECL_EXPORT
QQuickParticleSystem *ritual_get_22QQuickParticleAffector8m_system(
    QQuickParticleAffector *self) {
  return self->m_system;
}

//  writes the data member QQuickParticleSystem *
//      QQuickParticleAffector::m_system
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector8m_system(
    QQuickParticleAffector *self,
    QQuickParticleSystem *value) {
  self->m_system = value;
}

//  reads the data member QStringList QQuickParticleAffector::m_groups
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_22QQuickParticleAffector8m_groups(
    QQuickParticleAffector *self) {
  return &self->m_groups;
}

//  writes the data member QStringList QQuickParticleAffector::m_groups
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector8m_groups(
    QQuickParticleAffector *self,
    const QList<QString> *value) {
  self->m_groups = *value;
}

//  reads the data member QPointF QQuickParticleAffector::m_offset
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QQuickParticleAffector8m_offset(
    QQuickParticleAffector *self) {
  return &self->m_offset;
}

//  writes the data member QPointF QQuickParticleAffector::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector8m_offset(
    QQuickParticleAffector *self,
    const QPointF *value) {
  self->m_offset = *value;
}

//  reads the data member bool QQuickParticleAffector::m_updateIntSet
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickParticleAffector14m_updateIntSet(
    QQuickParticleAffector *self) {
  return self->m_updateIntSet;
}

//  writes the data member bool QQuickParticleAffector::m_updateIntSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector14m_updateIntSet(
    QQuickParticleAffector *self,
    bool value) {
  self->m_updateIntSet = value;
}

//  reads the data member QQuickParticleExtruder *
//      QQuickParticleAffector::m_shape
extern "C" Q_DECL_EXPORT
QQuickParticleExtruder *ritual_get_22QQuickParticleAffector7m_shape(
    QQuickParticleAffector *self) {
  return self->m_shape;
}

//  writes the data member QQuickParticleExtruder *
//      QQuickParticleAffector::m_shape
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector7m_shape(
    QQuickParticleAffector *self,
    QQuickParticleExtruder *value) {
  self->m_shape = value;
}

//  reads the data member QStringList
//      QQuickParticleAffector::m_whenCollidingWith
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_22QQuickParticleAffector19m_whenCollidingWith(
    QQuickParticleAffector *self) {
  return &self->m_whenCollidingWith;
}

//  writes the data member QStringList
//      QQuickParticleAffector::m_whenCollidingWith
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector19m_whenCollidingWith(
    QQuickParticleAffector *self,
    const QList<QString> *value) {
  self->m_whenCollidingWith = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<int> QQuickParticleAffector::m_groupIds
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_22QQuickParticleAffector10m_groupIds(
    QQuickParticleAffector *self) {
  return &self->m_groupIds;
}

//  writes the data member QSet<int> QQuickParticleAffector::m_groupIds
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleAffector10m_groupIds(
    QQuickParticleAffector *self,
    const QSet<int> *value) {
  self->m_groupIds = *value;
}
