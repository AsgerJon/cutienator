//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickShapeLinearGradient::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuickShapeLinearGradient10metaObjectEv(
    const QQuickShapeLinearGradient *self) {
  return self->metaObject();
}

//  void *QQuickShapeLinearGradient::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuickShapeLinearGradient11qt_metacastEPKc(
    QQuickShapeLinearGradient *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickShapeLinearGradient::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuickShapeLinearGradient11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickShapeLinearGradient *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickShapeLinearGradient::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QQuickShapeLinearGradient2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickShapeLinearGradient::tr(s, c, n));
}

//  QQuickShapeLinearGradient::QQuickShapeLinearGradient(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickShapeLinearGradient *ritual_ZN25QQuickShapeLinearGradientC1EP7QObject(
    QObject *parent) {
  return new QQuickShapeLinearGradient(parent);
}

//  qreal QQuickShapeLinearGradient::x1() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK25QQuickShapeLinearGradient2x1Ev(
    const QQuickShapeLinearGradient *self) {
  return self->x1();
}

//  void QQuickShapeLinearGradient::setX1(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient5setX1Ed(
    QQuickShapeLinearGradient *self,
    qreal v) {
  self->setX1(v);
}

//  qreal QQuickShapeLinearGradient::y1() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK25QQuickShapeLinearGradient2y1Ev(
    const QQuickShapeLinearGradient *self) {
  return self->y1();
}

//  void QQuickShapeLinearGradient::setY1(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient5setY1Ed(
    QQuickShapeLinearGradient *self,
    qreal v) {
  self->setY1(v);
}

//  qreal QQuickShapeLinearGradient::x2() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK25QQuickShapeLinearGradient2x2Ev(
    const QQuickShapeLinearGradient *self) {
  return self->x2();
}

//  void QQuickShapeLinearGradient::setX2(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient5setX2Ed(
    QQuickShapeLinearGradient *self,
    qreal v) {
  self->setX2(v);
}

//  qreal QQuickShapeLinearGradient::y2() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK25QQuickShapeLinearGradient2y2Ev(
    const QQuickShapeLinearGradient *self) {
  return self->y2();
}

//  void QQuickShapeLinearGradient::setY2(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient5setY2Ed(
    QQuickShapeLinearGradient *self,
    qreal v) {
  self->setY2(v);
}

//  void QQuickShapeLinearGradient::x1Changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient9x1ChangedEv(
    QQuickShapeLinearGradient *self) {
  self->x1Changed();
}

//  void QQuickShapeLinearGradient::y1Changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient9y1ChangedEv(
    QQuickShapeLinearGradient *self) {
  self->y1Changed();
}

//  void QQuickShapeLinearGradient::x2Changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient9x2ChangedEv(
    QQuickShapeLinearGradient *self) {
  self->x2Changed();
}

//  void QQuickShapeLinearGradient::y2Changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeLinearGradient9y2ChangedEv(
    QQuickShapeLinearGradient *self) {
  self->y2Changed();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  reads the data member QPointF QQuickShapeLinearGradient::m_start
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_25QQuickShapeLinearGradient7m_start(
    QQuickShapeLinearGradient *self) {
  return &self->m_start;
}

//  writes the data member QPointF QQuickShapeLinearGradient::m_start
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeLinearGradient7m_start(
    QQuickShapeLinearGradient *self,
    const QPointF *value) {
  self->m_start = *value;
}

//  reads the data member QPointF QQuickShapeLinearGradient::m_end
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_25QQuickShapeLinearGradient5m_end(
    QQuickShapeLinearGradient *self) {
  return &self->m_end;
}

//  writes the data member QPointF QQuickShapeLinearGradient::m_end
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeLinearGradient5m_end(
    QQuickShapeLinearGradient *self,
    const QPointF *value) {
  self->m_end = *value;
}
