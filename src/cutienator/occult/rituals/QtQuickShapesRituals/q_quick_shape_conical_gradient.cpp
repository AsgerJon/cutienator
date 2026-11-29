//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickShapeConicalGradient::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QQuickShapeConicalGradient10metaObjectEv(
    const QQuickShapeConicalGradient *self) {
  return self->metaObject();
}

//  void *QQuickShapeConicalGradient::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QQuickShapeConicalGradient11qt_metacastEPKc(
    QQuickShapeConicalGradient *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickShapeConicalGradient::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QQuickShapeConicalGradient11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickShapeConicalGradient *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickShapeConicalGradient::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QQuickShapeConicalGradient2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickShapeConicalGradient::tr(s, c, n));
}

//  QQuickShapeConicalGradient::QQuickShapeConicalGradient(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickShapeConicalGradient *ritual_ZN26QQuickShapeConicalGradientC1EP7QObject(
    QObject *parent) {
  return new QQuickShapeConicalGradient(parent);
}

//  qreal QQuickShapeConicalGradient::centerX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickShapeConicalGradient7centerXEv(
    const QQuickShapeConicalGradient *self) {
  return self->centerX();
}

//  void QQuickShapeConicalGradient::setCenterX(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeConicalGradient10setCenterXEd(
    QQuickShapeConicalGradient *self,
    qreal v) {
  self->setCenterX(v);
}

//  qreal QQuickShapeConicalGradient::centerY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickShapeConicalGradient7centerYEv(
    const QQuickShapeConicalGradient *self) {
  return self->centerY();
}

//  void QQuickShapeConicalGradient::setCenterY(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeConicalGradient10setCenterYEd(
    QQuickShapeConicalGradient *self,
    qreal v) {
  self->setCenterY(v);
}

//  qreal QQuickShapeConicalGradient::angle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickShapeConicalGradient5angleEv(
    const QQuickShapeConicalGradient *self) {
  return self->angle();
}

//  void QQuickShapeConicalGradient::setAngle(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeConicalGradient8setAngleEd(
    QQuickShapeConicalGradient *self,
    qreal v) {
  self->setAngle(v);
}

//  void QQuickShapeConicalGradient::centerXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeConicalGradient14centerXChangedEv(
    QQuickShapeConicalGradient *self) {
  self->centerXChanged();
}

//  void QQuickShapeConicalGradient::centerYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeConicalGradient14centerYChangedEv(
    QQuickShapeConicalGradient *self) {
  self->centerYChanged();
}

//  void QQuickShapeConicalGradient::angleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeConicalGradient12angleChangedEv(
    QQuickShapeConicalGradient *self) {
  self->angleChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  reads the data member QPointF QQuickShapeConicalGradient::m_centerPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_26QQuickShapeConicalGradient13m_centerPoint(
    QQuickShapeConicalGradient *self) {
  return &self->m_centerPoint;
}

//  writes the data member QPointF QQuickShapeConicalGradient::m_centerPoint
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeConicalGradient13m_centerPoint(
    QQuickShapeConicalGradient *self,
    const QPointF *value) {
  self->m_centerPoint = *value;
}

//  reads the data member qreal QQuickShapeConicalGradient::m_angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickShapeConicalGradient7m_angle(
    QQuickShapeConicalGradient *self) {
  return self->m_angle;
}

//  writes the data member qreal QQuickShapeConicalGradient::m_angle
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeConicalGradient7m_angle(
    QQuickShapeConicalGradient *self,
    qreal value) {
  self->m_angle = value;
}
