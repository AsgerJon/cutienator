//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P213): QSSGBounds3, a box along the axes of a 3D scene, which
//  'QSSGDebugDrawSystem::drawBounds' takes. Qt declares it in a private
//  header of QtQuick3DUtils, and nearly all of it is written there. A
//  QVector3D or a box a function gives comes back as a copy made for Python.
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#include <QtGui/qgenericmatrix.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/qvectornd.h>

//  QSSGBounds3::QSSGBounds3()
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_make() {
  return new QSSGBounds3();
}

//  QSSGBounds3::QSSGBounds3(const QVector3D &minimum, const QVector3D
//      &maximum)
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_make_of(
    const QVector3D *minimum, const QVector3D *maximum) {
  return new QSSGBounds3(*minimum, *maximum);
}

//  QSSGBounds3::QSSGBounds3(const QSSGBounds3 &other)
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_copy(const QSSGBounds3 *other) {
  return new QSSGBounds3(*other);
}

//  QSSGBounds3::~QSSGBounds3()
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_drop(QSSGBounds3 *self) {
  delete self;
}

//  static QSSGBounds3 QSSGBounds3::boundsOfPoints(const QVector3D &v0, const
//      QVector3D &v1)
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_of_points(
    const QVector3D *v0, const QVector3D *v1) {
  //  Qt writes it in a file of its library and exports it not.
  QSSGBounds3 *made = new QSSGBounds3(*v0, *v0);
  made->include(*v1);
  return made;
}

//  static QSSGBounds3 QSSGBounds3::centerExtents(const QVector3D &center,
//      const QVector3D &extent)
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_center_extents(
    const QVector3D *center, const QVector3D *extent) {
  return new QSSGBounds3(QSSGBounds3::centerExtents(*center, *extent));
}

//  static QSSGBounds3 QSSGBounds3::basisExtent(const QVector3D &center,
//      const QMatrix3x3 &basis, const QVector3D &extent)
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_basis_extent(
    const QVector3D *center, const QMatrix3x3 *basis, const QVector3D
    *extent) {
  //  As Qt writes it in a file of its library, which exports it not.
  QVector3D width;
  for (int row = 0; row < 3; ++row) {
    for (int column = 0; column < 3; ++column) {
      width[row] += qAbs((*basis)(row, column) * (*extent)[column]);
    }
  }
  return new QSSGBounds3(*center - width, *center + width);
}

//  static QSSGBounds3 QSSGBounds3::transform(const QMatrix3x3 &matrix, const
//      QSSGBounds3 &bounds)
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_cute_bounds_transformed(
    const QMatrix3x3 *matrix, const QSSGBounds3 *bounds) {
  return new QSSGBounds3(QSSGBounds3::transform(*matrix, *bounds));
}

//  void QSSGBounds3::transform(const QMatrix4x4 &inMatrix)
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_transform(
    QSSGBounds3 *self, const QMatrix4x4 *matrix) {
  self->transform(*matrix);
}

//  void QSSGBounds3::setEmpty()
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_set_empty(QSSGBounds3 *self) {
  self->setEmpty();
}

//  void QSSGBounds3::setInfinite()
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_set_infinite(QSSGBounds3 *self) {
  self->setInfinite();
}

//  void QSSGBounds3::include(const QVector3D &v)
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_include_point(
    QSSGBounds3 *self, const QVector3D *v) {
  self->include(*v);
}

//  void QSSGBounds3::include(const QSSGBounds3 &b)
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_include(QSSGBounds3 *self, const QSSGBounds3 *b) {
  self->include(*b);
}

//  bool QSSGBounds3::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_bounds_is_empty(const QSSGBounds3 *self) {
  return self->isEmpty();
}

//  bool QSSGBounds3::isFinite() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_bounds_is_finite(const QSSGBounds3 *self) {
  return self->isFinite();
}

//  bool QSSGBounds3::intersects(const QSSGBounds3 &b) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_bounds_intersects(
    const QSSGBounds3 *self, const QSSGBounds3 *b) {
  return self->intersects(*b);
}

//  bool QSSGBounds3::intersects1D(const QSSGBounds3 &a, quint32 axis) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_bounds_intersects_axis(
    const QSSGBounds3 *self, const QSSGBounds3 *a, unsigned int axis) {
  return self->intersects1D(*a, axis);
}

//  bool QSSGBounds3::contains(const QVector3D &v) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_bounds_contains(
    const QSSGBounds3 *self, const QVector3D *v) {
  return self->contains(*v);
}

//  bool QSSGBounds3::isInside(const QSSGBounds3 &box) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_bounds_is_inside(
    const QSSGBounds3 *self, const QSSGBounds3 *box) {
  return self->isInside(*box);
}

//  QVector3D QSSGBounds3::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_bounds_center(const QSSGBounds3 *self) {
  return new QVector3D(self->center());
}

//  float QSSGBounds3::center(quint32 axis) const
extern "C" Q_DECL_EXPORT
float ritual_cute_bounds_center_axis(
    const QSSGBounds3 *self, unsigned int axis) {
  return self->center(axis);
}

//  QVector3D QSSGBounds3::extents() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_bounds_extents(const QSSGBounds3 *self) {
  return new QVector3D(self->extents());
}

//  float QSSGBounds3::extents(quint32 axis) const
extern "C" Q_DECL_EXPORT
float ritual_cute_bounds_extents_axis(
    const QSSGBounds3 *self, unsigned int axis) {
  return self->extents(axis);
}

//  QVector3D QSSGBounds3::dimensions() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_bounds_dimensions(const QSSGBounds3 *self) {
  return new QVector3D(self->dimensions());
}

//  void QSSGBounds3::scale(float scale)
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_scale(QSSGBounds3 *self, float factor) {
  self->scale(factor);
}

//  void QSSGBounds3::fatten(double distance)
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_fatten(QSSGBounds3 *self, double distance) {
  self->fatten(distance);
}

//  QSSGBoxPoints QSSGBounds3::toQSSGBoxPoints() const: the corner at a place
//      of the 8
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_bounds_corner(
    const QSSGBounds3 *self, unsigned int place) {
  return new QVector3D(self->toQSSGBoxPoints().at(place));
}

//  QVector3D QSSGBounds3::getSupport(const QVector3D &direction) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_bounds_support(
    const QSSGBounds3 *self, const QVector3D *direction) {
  return new QVector3D(self->getSupport(*direction));
}

//  reads the data member QVector3D QSSGBounds3::minimum, or maximum
extern "C" Q_DECL_EXPORT
QVector3D *ritual_cute_bounds_get(const QSSGBounds3 *self, bool larger) {
  return new QVector3D(larger ? self->maximum : self->minimum);
}

//  writes the data member QVector3D QSSGBounds3::minimum, or maximum
extern "C" Q_DECL_EXPORT
void ritual_cute_bounds_set(
    QSSGBounds3 *self, bool larger, const QVector3D *value) {
  (larger ? self->maximum : self->minimum) = *value;
}
