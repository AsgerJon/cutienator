//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickShapeGradient in
//  QtQuickShapes/private/qquickshape_p.h. The public QAreaSeries::gradient
//  of QtGraphs hands its objects to a program: an eldritch class. Each
//  ritual is on a public function of the class alone.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  SpreadMode QQuickShapeGradient::spread() const
extern "C" Q_DECL_EXPORT
int ritual_cute_quick_shape_gradient_spread(
    const QQuickShapeGradient *self) {
  return self->spread();
}

//  void QQuickShapeGradient::setSpread(SpreadMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_gradient_set_spread(
    QQuickShapeGradient *self,
    int mode) {
  self->setSpread(static_cast<QQuickShapeGradient::SpreadMode>(mode));
}

//  void QQuickShapeGradient::spreadChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_shape_gradient_spread_changed(
    QQuickShapeGradient *self) {
  self->spreadChanged();
}
