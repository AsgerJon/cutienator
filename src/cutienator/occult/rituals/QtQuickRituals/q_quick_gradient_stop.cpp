//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickGradientStop in
//  QtQuick/private/qquickrectangle_p.h. QML makes them, as 'GradientStop',
//  and a gradient hands them out: an eldritch class. Each ritual is on a
//  public function of the class alone.
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrectangle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>

//  qreal QQuickGradientStop::position() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_quick_gradient_stop_position(
    const QQuickGradientStop *self) {
  return self->position();
}

//  void QQuickGradientStop::setPosition(qreal position)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_stop_set_position(
    QQuickGradientStop *self,
    qreal position) {
  self->setPosition(position);
}

//  QColor QQuickGradientStop::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_cute_quick_gradient_stop_color(
    const QQuickGradientStop *self) {
  return new QColor(self->color());
}

//  void QQuickGradientStop::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_stop_set_color(
    QQuickGradientStop *self,
    const QColor *color) {
  self->setColor(*color);
}
