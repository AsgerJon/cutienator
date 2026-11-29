//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickpointdirection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickpointdirection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  const QMetaObject *QQuickPointDirection::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickPointDirection10metaObjectEv(
    const QQuickPointDirection *self) {
  return self->metaObject();
}

//  void *QQuickPointDirection::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickPointDirection11qt_metacastEPKc(
    QQuickPointDirection *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPointDirection::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickPointDirection11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPointDirection *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPointDirection::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickPointDirection2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPointDirection::tr(s, c, n));
}

//  QQuickPointDirection::QQuickPointDirection(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPointDirection *ritual_ZN20QQuickPointDirectionC1EP7QObject(
    QObject *parent) {
  return new QQuickPointDirection(parent);
}

//  QPointF QQuickPointDirection::sample(const QPointF &from)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN20QQuickPointDirection6sampleERK7QPointF(
    QQuickPointDirection *self,
    const QPointF *from) {
  return new QPointF(self->sample(*from));
}

//  qreal QQuickPointDirection::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickPointDirection1xEv(
    const QQuickPointDirection *self) {
  return self->x();
}

//  qreal QQuickPointDirection::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickPointDirection1yEv(
    const QQuickPointDirection *self) {
  return self->y();
}

//  qreal QQuickPointDirection::xVariation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickPointDirection10xVariationEv(
    const QQuickPointDirection *self) {
  return self->xVariation();
}

//  qreal QQuickPointDirection::yVariation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickPointDirection10yVariationEv(
    const QQuickPointDirection *self) {
  return self->yVariation();
}

//  void QQuickPointDirection::xChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection8xChangedEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->xChanged(arg);
}

//  void QQuickPointDirection::yChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection8yChangedEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->yChanged(arg);
}

//  void QQuickPointDirection::xVariationChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection17xVariationChangedEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->xVariationChanged(arg);
}

//  void QQuickPointDirection::yVariationChanged(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection17yVariationChangedEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->yVariationChanged(arg);
}

//  void QQuickPointDirection::setX(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection4setXEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->setX(arg);
}

//  void QQuickPointDirection::setY(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection4setYEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->setY(arg);
}

//  void QQuickPointDirection::setXVariation(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection13setXVariationEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->setXVariation(arg);
}

//  void QQuickPointDirection::setYVariation(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickPointDirection13setYVariationEd(
    QQuickPointDirection *self,
    qreal arg) {
  self->setYVariation(arg);
}

//  QPointF QQuickPointDirection::sample(const QPointF &from)
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZN20QQuickPointDirection6sampleERK7QPointF(
    QQuickPointDirection *self,
    const QPointF *from) {
  return new QPointF(self->QQuickPointDirection::sample(*from));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickPointDirection::m_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickPointDirection3m_x(QQuickPointDirection *self) {
  return self->m_x;
}

//  writes the data member qreal QQuickPointDirection::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickPointDirection3m_x(
    QQuickPointDirection *self,
    qreal value) {
  self->m_x = value;
}

//  reads the data member qreal QQuickPointDirection::m_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickPointDirection3m_y(QQuickPointDirection *self) {
  return self->m_y;
}

//  writes the data member qreal QQuickPointDirection::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickPointDirection3m_y(
    QQuickPointDirection *self,
    qreal value) {
  self->m_y = value;
}

//  reads the data member qreal QQuickPointDirection::m_xVariation
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickPointDirection12m_xVariation(
    QQuickPointDirection *self) {
  return self->m_xVariation;
}

//  writes the data member qreal QQuickPointDirection::m_xVariation
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickPointDirection12m_xVariation(
    QQuickPointDirection *self,
    qreal value) {
  self->m_xVariation = value;
}

//  reads the data member qreal QQuickPointDirection::m_yVariation
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickPointDirection12m_yVariation(
    QQuickPointDirection *self) {
  return self->m_yVariation;
}

//  writes the data member qreal QQuickPointDirection::m_yVariation
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickPointDirection12m_yVariation(
    QQuickPointDirection *self,
    qreal value) {
  self->m_yVariation = value;
}
