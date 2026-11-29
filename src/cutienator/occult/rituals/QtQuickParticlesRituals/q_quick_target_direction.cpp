//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquicktargetdirection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquicktargetdirection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  const QMetaObject *QQuickTargetDirection::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuickTargetDirection10metaObjectEv(
    const QQuickTargetDirection *self) {
  return self->metaObject();
}

//  void *QQuickTargetDirection::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuickTargetDirection11qt_metacastEPKc(
    QQuickTargetDirection *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickTargetDirection::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuickTargetDirection11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTargetDirection *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickTargetDirection::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuickTargetDirection2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTargetDirection::tr(s, c, n));
}

//  QQuickTargetDirection::QQuickTargetDirection(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickTargetDirection *ritual_ZN21QQuickTargetDirectionC1EP7QObject(
    QObject *parent) {
  return new QQuickTargetDirection(parent);
}

//  QPointF QQuickTargetDirection::sample(const QPointF &from)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN21QQuickTargetDirection6sampleERK7QPointF(
    QQuickTargetDirection *self,
    const QPointF *from) {
  return new QPointF(self->sample(*from));
}

//  qreal QQuickTargetDirection::targetX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTargetDirection7targetXEv(
    const QQuickTargetDirection *self) {
  return self->targetX();
}

//  qreal QQuickTargetDirection::targetY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTargetDirection7targetYEv(
    const QQuickTargetDirection *self) {
  return self->targetY();
}

//  qreal QQuickTargetDirection::targetVariation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTargetDirection15targetVariationEv(
    const QQuickTargetDirection *self) {
  return self->targetVariation();
}

//  qreal QQuickTargetDirection::magnitude() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTargetDirection9magnitudeEv(
    const QQuickTargetDirection *self) {
  return self->magnitude();
}

//  bool QQuickTargetDirection::proportionalMagnitude() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickTargetDirection21proportionalMagnitudeEv(
    const QQuickTargetDirection *self) {
  return self->proportionalMagnitude();
}

//  qreal QQuickTargetDirection::magnitudeVariation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTargetDirection18magnitudeVariationEv(
    const QQuickTargetDirection *self) {
  return self->magnitudeVariation();
}

//  QQuickItem *QQuickTargetDirection::targetItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QQuickTargetDirection10targetItemEv(
    const QQuickTargetDirection *self) {
  return self->targetItem();
}

//  void QQuickTargetDirection::targetXChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection14targetXChangedEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->targetXChanged(arg);
}

//  void QQuickTargetDirection::targetYChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection14targetYChangedEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->targetYChanged(arg);
}

//  void QQuickTargetDirection::targetVariationChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection22targetVariationChangedEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->targetVariationChanged(arg);
}

//  void QQuickTargetDirection::magnitudeChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection16magnitudeChangedEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->magnitudeChanged(arg);
}

//  void QQuickTargetDirection::proprotionalMagnitudeChanged(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection28proprotionalMagnitudeChangedEb(
    QQuickTargetDirection *self,
    bool arg) {
  self->proprotionalMagnitudeChanged(arg);
}

//  void QQuickTargetDirection::magnitudeVariationChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection25magnitudeVariationChangedEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->magnitudeVariationChanged(arg);
}

//  void QQuickTargetDirection::targetItemChanged(QQuickItem *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection17targetItemChangedEP10QQuickItem(
    QQuickTargetDirection *self,
    QQuickItem *arg) {
  self->targetItemChanged(arg);
}

//  void QQuickTargetDirection::setTargetX(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection10setTargetXEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->setTargetX(arg);
}

//  void QQuickTargetDirection::setTargetY(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection10setTargetYEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->setTargetY(arg);
}

//  void QQuickTargetDirection::setTargetVariation(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection18setTargetVariationEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->setTargetVariation(arg);
}

//  void QQuickTargetDirection::setMagnitude(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection12setMagnitudeEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->setMagnitude(arg);
}

//  void QQuickTargetDirection::setProportionalMagnitude(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection24setProportionalMagnitudeEb(
    QQuickTargetDirection *self,
    bool arg) {
  self->setProportionalMagnitude(arg);
}

//  void QQuickTargetDirection::setMagnitudeVariation(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection21setMagnitudeVariationEd(
    QQuickTargetDirection *self,
    qreal arg) {
  self->setMagnitudeVariation(arg);
}

//  void QQuickTargetDirection::setTargetItem(QQuickItem *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTargetDirection13setTargetItemEP10QQuickItem(
    QQuickTargetDirection *self,
    QQuickItem *arg) {
  self->setTargetItem(arg);
}

//  QPointF QQuickTargetDirection::sample(const QPointF &from)
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZN21QQuickTargetDirection6sampleERK7QPointF(
    QQuickTargetDirection *self,
    const QPointF *from) {
  return new QPointF(self->QQuickTargetDirection::sample(*from));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickTargetDirection::m_targetX
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTargetDirection9m_targetX(
    QQuickTargetDirection *self) {
  return self->m_targetX;
}

//  writes the data member qreal QQuickTargetDirection::m_targetX
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection9m_targetX(
    QQuickTargetDirection *self,
    qreal value) {
  self->m_targetX = value;
}

//  reads the data member qreal QQuickTargetDirection::m_targetY
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTargetDirection9m_targetY(
    QQuickTargetDirection *self) {
  return self->m_targetY;
}

//  writes the data member qreal QQuickTargetDirection::m_targetY
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection9m_targetY(
    QQuickTargetDirection *self,
    qreal value) {
  self->m_targetY = value;
}

//  reads the data member qreal QQuickTargetDirection::m_targetVariation
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTargetDirection17m_targetVariation(
    QQuickTargetDirection *self) {
  return self->m_targetVariation;
}

//  writes the data member qreal QQuickTargetDirection::m_targetVariation
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection17m_targetVariation(
    QQuickTargetDirection *self,
    qreal value) {
  self->m_targetVariation = value;
}

//  reads the data member bool QQuickTargetDirection::m_proportionalMagnitude
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTargetDirection23m_proportionalMagnitude(
    QQuickTargetDirection *self) {
  return self->m_proportionalMagnitude;
}

//  writes the data member bool
//      QQuickTargetDirection::m_proportionalMagnitude
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection23m_proportionalMagnitude(
    QQuickTargetDirection *self,
    bool value) {
  self->m_proportionalMagnitude = value;
}

//  reads the data member qreal QQuickTargetDirection::m_magnitude
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTargetDirection11m_magnitude(
    QQuickTargetDirection *self) {
  return self->m_magnitude;
}

//  writes the data member qreal QQuickTargetDirection::m_magnitude
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection11m_magnitude(
    QQuickTargetDirection *self,
    qreal value) {
  self->m_magnitude = value;
}

//  reads the data member qreal QQuickTargetDirection::m_magnitudeVariation
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTargetDirection20m_magnitudeVariation(
    QQuickTargetDirection *self) {
  return self->m_magnitudeVariation;
}

//  writes the data member qreal QQuickTargetDirection::m_magnitudeVariation
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection20m_magnitudeVariation(
    QQuickTargetDirection *self,
    qreal value) {
  self->m_magnitudeVariation = value;
}

//  reads the data member QQuickItem * QQuickTargetDirection::m_targetItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_21QQuickTargetDirection12m_targetItem(
    QQuickTargetDirection *self) {
  return self->m_targetItem;
}

//  writes the data member QQuickItem * QQuickTargetDirection::m_targetItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTargetDirection12m_targetItem(
    QQuickTargetDirection *self,
    QQuickItem *value) {
  self->m_targetItem = value;
}
