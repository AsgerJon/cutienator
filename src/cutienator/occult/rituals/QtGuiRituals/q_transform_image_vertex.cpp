//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qblendfunctions_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qblendfunctions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTransformImageVertex::~QTransformImageVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTransformImageVertexD1Ev(QTransformImageVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTransformImageVertex::QTransformImageVertex()
extern "C" Q_DECL_EXPORT
QTransformImageVertex *ritual_ZN21QTransformImageVertexC1Ev() {
  return new QTransformImageVertex();
}

//  QTransformImageVertex::QTransformImageVertex(const QTransformImageVertex
//      &other)
extern "C" Q_DECL_EXPORT
QTransformImageVertex *ritual_ZN21QTransformImageVertexC1ERKS_(
    const QTransformImageVertex *other) {
  return new QTransformImageVertex(*other);
}

//  reads the data member qreal QTransformImageVertex::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTransformImageVertex1x(QTransformImageVertex *self) {
  return self->x;
}

//  writes the data member qreal QTransformImageVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_21QTransformImageVertex1x(
    QTransformImageVertex *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QTransformImageVertex::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTransformImageVertex1y(QTransformImageVertex *self) {
  return self->y;
}

//  writes the data member qreal QTransformImageVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_21QTransformImageVertex1y(
    QTransformImageVertex *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QTransformImageVertex::u
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTransformImageVertex1u(QTransformImageVertex *self) {
  return self->u;
}

//  writes the data member qreal QTransformImageVertex::u
extern "C" Q_DECL_EXPORT
void ritual_set_21QTransformImageVertex1u(
    QTransformImageVertex *self,
    qreal value) {
  self->u = value;
}

//  reads the data member qreal QTransformImageVertex::v
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTransformImageVertex1v(QTransformImageVertex *self) {
  return self->v;
}

//  writes the data member qreal QTransformImageVertex::v
extern "C" Q_DECL_EXPORT
void ritual_set_21QTransformImageVertex1v(
    QTransformImageVertex *self,
    qreal value) {
  self->v = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTransformImageVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTransformImageVertex() {
  return new QMetaType(QMetaType::fromType<QTransformImageVertex>());
}
