//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickShapeConicalGradient in
//  QtQuickShapes/private/qquickshape_p.h. QML makes them, as
//  'ConicalGradient', and the public function QAreaSeries::gradient of
//  QtGraphs hands them to a program: an eldritch class. Each ritual is on a
//  public function of the class alone.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qreal QQuickShapeConicalGradient::centerX() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_quick_shape_conical_gradient_center_x(
    const QQuickShapeConicalGradient *self) {
  return self->centerX();
}

//  void QQuickShapeConicalGradient::setCenterX(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_conical_gradient_set_center_x(
    QQuickShapeConicalGradient *self,
    qreal v) {
  self->setCenterX(v);
}

//  void QQuickShapeConicalGradient::centerXChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_conical_gradient_center_x_changed(
    QQuickShapeConicalGradient *self) {
  self->centerXChanged();
}

//  qreal QQuickShapeConicalGradient::centerY() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_quick_shape_conical_gradient_center_y(
    const QQuickShapeConicalGradient *self) {
  return self->centerY();
}

//  void QQuickShapeConicalGradient::setCenterY(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_conical_gradient_set_center_y(
    QQuickShapeConicalGradient *self,
    qreal v) {
  self->setCenterY(v);
}

//  void QQuickShapeConicalGradient::centerYChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_conical_gradient_center_y_changed(
    QQuickShapeConicalGradient *self) {
  self->centerYChanged();
}

//  qreal QQuickShapeConicalGradient::angle() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_quick_shape_conical_gradient_angle(
    const QQuickShapeConicalGradient *self) {
  return self->angle();
}

//  void QQuickShapeConicalGradient::setAngle(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_conical_gradient_set_angle(
    QQuickShapeConicalGradient *self,
    qreal v) {
  self->setAngle(v);
}

//  void QQuickShapeConicalGradient::angleChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_conical_gradient_angle_changed(
    QQuickShapeConicalGradient *self) {
  self->angleChanged();
}
