//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qquaternion.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_QUATERNION)
#include <QtGui/qquaternion.h>

//  QQuaternion::Axes::~Axes()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuaternion4AxesD1Ev(QQuaternion::Axes *self) {
  delete self;
}

#endif  // !defined(QT_NO_QUATERNION)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_QUATERNION)

//  QQuaternion::Axes::Axes()
extern "C" Q_DECL_EXPORT
QQuaternion::Axes *ritual_ZN11QQuaternion4AxesC1Ev() {
  return new QQuaternion::Axes();
}

//  QQuaternion::Axes::Axes(const QQuaternion::Axes &other)
extern "C" Q_DECL_EXPORT
QQuaternion::Axes *ritual_ZN11QQuaternion4AxesC1ERKS0_(
    const QQuaternion::Axes *other) {
  return new QQuaternion::Axes(*other);
}

//  reads the data member Axis QQuaternion::Axes::x
extern "C" Q_DECL_EXPORT
QQuaternion::Axis *ritual_get_11QQuaternion4Axes1x(QQuaternion::Axes *self) {
  return &self->x;
}

//  writes the data member Axis QQuaternion::Axes::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuaternion4Axes1x(
    QQuaternion::Axes *self,
    const QQuaternion::Axis *value) {
  self->x = *value;
}

//  reads the data member Axis QQuaternion::Axes::y
extern "C" Q_DECL_EXPORT
QQuaternion::Axis *ritual_get_11QQuaternion4Axes1y(QQuaternion::Axes *self) {
  return &self->y;
}

//  writes the data member Axis QQuaternion::Axes::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuaternion4Axes1y(
    QQuaternion::Axes *self,
    const QQuaternion::Axis *value) {
  self->y = *value;
}

//  reads the data member Axis QQuaternion::Axes::z
extern "C" Q_DECL_EXPORT
QQuaternion::Axis *ritual_get_11QQuaternion4Axes1z(QQuaternion::Axes *self) {
  return &self->z;
}

//  writes the data member Axis QQuaternion::Axes::z
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuaternion4Axes1z(
    QQuaternion::Axes *self,
    const QQuaternion::Axis *value) {
  self->z = *value;
}

#endif  // !defined(QT_NO_QUATERNION)
