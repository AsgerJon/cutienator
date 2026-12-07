//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qquaternion.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_QUATERNION)
#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>

#if !defined(QT_NO_VECTOR3D)
//  Axis QQuaternion::Axis::fromVector3D(QVector3D v)
extern "C" Q_DECL_EXPORT
QQuaternion::Axis *ritual_ZN11QQuaternion4Axis12fromVector3DE9QVector3D(
    const QVector3D *v) {
  return new QQuaternion::Axis(QQuaternion::Axis::fromVector3D(*v));
}
#endif  // !defined(QT_NO_VECTOR3D)

#if !defined(QT_NO_VECTOR3D)
//  QVector3D QQuaternion::Axis::toVector3D() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK11QQuaternion4Axis10toVector3DEv(
    const QQuaternion::Axis *self) {
  return new QVector3D(self->toVector3D());
}
#endif  // !defined(QT_NO_VECTOR3D)

//  QQuaternion::Axis::~Axis()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuaternion4AxisD1Ev(QQuaternion::Axis *self) {
  delete self;
}

#endif  // !defined(QT_NO_QUATERNION)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_QUATERNION)

//  QQuaternion::Axis::Axis()
extern "C" Q_DECL_EXPORT
QQuaternion::Axis *ritual_ZN11QQuaternion4AxisC1Ev() {
  return new QQuaternion::Axis();
}

//  QQuaternion::Axis::Axis(const QQuaternion::Axis &other)
extern "C" Q_DECL_EXPORT
QQuaternion::Axis *ritual_ZN11QQuaternion4AxisC1ERKS0_(
    const QQuaternion::Axis *other) {
  return new QQuaternion::Axis(*other);
}

//  reads the data member float QQuaternion::Axis::x
extern "C" Q_DECL_EXPORT
float ritual_get_11QQuaternion4Axis1x(QQuaternion::Axis *self) {
  return self->x;
}

//  writes the data member float QQuaternion::Axis::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuaternion4Axis1x(QQuaternion::Axis *self, float value) {
  self->x = value;
}

//  reads the data member float QQuaternion::Axis::y
extern "C" Q_DECL_EXPORT
float ritual_get_11QQuaternion4Axis1y(QQuaternion::Axis *self) {
  return self->y;
}

//  writes the data member float QQuaternion::Axis::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuaternion4Axis1y(QQuaternion::Axis *self, float value) {
  self->y = value;
}

//  reads the data member float QQuaternion::Axis::z
extern "C" Q_DECL_EXPORT
float ritual_get_11QQuaternion4Axis1z(QQuaternion::Axis *self) {
  return self->z;
}

//  writes the data member float QQuaternion::Axis::z
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuaternion4Axis1z(QQuaternion::Axis *self, float value) {
  self->z = value;
}

#endif  // !defined(QT_NO_QUATERNION)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_QUATERNION)

//  the QMetaType of QQuaternion::Axis, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuaternion_Axis() {
  return new QMetaType(QMetaType::fromType<QQuaternion::Axis>());
}

#endif  // !defined(QT_NO_QUATERNION)
