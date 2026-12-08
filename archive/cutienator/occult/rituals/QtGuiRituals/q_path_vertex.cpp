//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QPathVertex::QPathVertex(const QPointF &p, int e)
extern "C" Q_DECL_EXPORT
QPathVertex *ritual_ZN11QPathVertexC1ERK7QPointFi(const QPointF *p, int e) {
  return new QPathVertex(*p, e);
}

//  QPointF QPathVertex::operator QPointF() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK11QPathVertexcv7QPointFEv(const QPathVertex *self) {
  return new QPointF(self->operator QPointF());
}

//  QPathVertex::~QPathVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPathVertexD1Ev(QPathVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPathVertex::QPathVertex(const QPathVertex &other)
extern "C" Q_DECL_EXPORT
QPathVertex *ritual_ZN11QPathVertexC1ERKS_(const QPathVertex *other) {
  return new QPathVertex(*other);
}

//  reads the data member int QPathVertex::edge
extern "C" Q_DECL_EXPORT
int ritual_get_11QPathVertex4edge(QPathVertex *self) {
  return self->edge;
}

//  writes the data member int QPathVertex::edge
extern "C" Q_DECL_EXPORT
void ritual_set_11QPathVertex4edge(QPathVertex *self, int value) {
  self->edge = value;
}

//  reads the data member qreal QPathVertex::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QPathVertex1x(QPathVertex *self) {
  return self->x;
}

//  writes the data member qreal QPathVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QPathVertex1x(QPathVertex *self, qreal value) {
  self->x = value;
}

//  reads the data member qreal QPathVertex::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QPathVertex1y(QPathVertex *self) {
  return self->y;
}

//  writes the data member qreal QPathVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QPathVertex1y(QPathVertex *self, qreal value) {
  self->y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPathVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPathVertex() {
  return new QMetaType(QMetaType::fromType<QPathVertex>());
}
