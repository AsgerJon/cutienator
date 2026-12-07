//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapesD
//  esignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickellipseshape
//  _p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickShapesDesignHelpers/private/qquickshapesdesignhelpersglobal_p.h>
#include <QtQuickShapesDesignHelpers/QtQuickShapesDesignHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapesDesignHelpers/private/qquickellipseshape_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  void QQuickEllipseShapePrivate::RoundedCorner::update(qreal diff,
//      QVector2D a, QVector2D b, QVector2D c, qreal alpha, qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickEllipseShapePrivate13RoundedCorner6updateEd9QVector2DS1_S1_dd(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    qreal diff,
    const QVector2D *a,
    const QVector2D *b,
    const QVector2D *c,
    qreal alpha,
    qreal radius) {
  self->update(diff, *a, *b, *c, alpha, radius);
}

//  void QQuickEllipseShapePrivate::RoundedCorner::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickEllipseShapePrivate13RoundedCorner5resetEv(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  self->reset();
}

//  QQuickEllipseShapePrivate::RoundedCorner::~RoundedCorner()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickEllipseShapePrivate13RoundedCornerD1Ev(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickEllipseShapePrivate::RoundedCorner::RoundedCorner()
extern "C" Q_DECL_EXPORT
QQuickEllipseShapePrivate::RoundedCorner *ritual_ZN25QQuickEllipseShapePrivate13RoundedCornerC1Ev() {
  return new QQuickEllipseShapePrivate::RoundedCorner();
}

//  QQuickEllipseShapePrivate::RoundedCorner::RoundedCorner(const
//      QQuickEllipseShapePrivate::RoundedCorner &other)
extern "C" Q_DECL_EXPORT
QQuickEllipseShapePrivate::RoundedCorner *ritual_ZN25QQuickEllipseShapePrivate13RoundedCornerC1ERKS0_(
    const QQuickEllipseShapePrivate::RoundedCorner *other) {
  return new QQuickEllipseShapePrivate::RoundedCorner(*other);
}

//  reads the data member QVector2D
//      QQuickEllipseShapePrivate::RoundedCorner::A
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_25QQuickEllipseShapePrivate13RoundedCorner1A(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  return &self->A;
}

//  writes the data member QVector2D
//      QQuickEllipseShapePrivate::RoundedCorner::A
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickEllipseShapePrivate13RoundedCorner1A(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    const QVector2D *value) {
  self->A = *value;
}

//  reads the data member QVector2D
//      QQuickEllipseShapePrivate::RoundedCorner::B
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_25QQuickEllipseShapePrivate13RoundedCorner1B(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  return &self->B;
}

//  writes the data member QVector2D
//      QQuickEllipseShapePrivate::RoundedCorner::B
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickEllipseShapePrivate13RoundedCorner1B(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    const QVector2D *value) {
  self->B = *value;
}

//  reads the data member QVector2D
//      QQuickEllipseShapePrivate::RoundedCorner::C
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_25QQuickEllipseShapePrivate13RoundedCorner1C(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  return &self->C;
}

//  writes the data member QVector2D
//      QQuickEllipseShapePrivate::RoundedCorner::C
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickEllipseShapePrivate13RoundedCorner1C(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    const QVector2D *value) {
  self->C = *value;
}

//  reads the data member qreal
//      QQuickEllipseShapePrivate::RoundedCorner::alpha
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickEllipseShapePrivate13RoundedCorner5alpha(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  return self->alpha;
}

//  writes the data member qreal
//      QQuickEllipseShapePrivate::RoundedCorner::alpha
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickEllipseShapePrivate13RoundedCorner5alpha(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    qreal value) {
  self->alpha = value;
}

//  reads the data member qreal
//      QQuickEllipseShapePrivate::RoundedCorner::radius
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickEllipseShapePrivate13RoundedCorner6radius(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  return self->radius;
}

//  writes the data member qreal
//      QQuickEllipseShapePrivate::RoundedCorner::radius
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickEllipseShapePrivate13RoundedCorner6radius(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    qreal value) {
  self->radius = value;
}

//  reads the data member qreal
//      QQuickEllipseShapePrivate::RoundedCorner::diff
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickEllipseShapePrivate13RoundedCorner4diff(
    QQuickEllipseShapePrivate::RoundedCorner *self) {
  return self->diff;
}

//  writes the data member qreal
//      QQuickEllipseShapePrivate::RoundedCorner::diff
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickEllipseShapePrivate13RoundedCorner4diff(
    QQuickEllipseShapePrivate::RoundedCorner *self,
    qreal value) {
  self->diff = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickEllipseShapePrivate::RoundedCorner, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickEllipseShapePrivate_RoundedCorner() {
  return new QMetaType(QMetaType::fromType<QQuickEllipseShapePrivate::RoundedCorner>());
}
