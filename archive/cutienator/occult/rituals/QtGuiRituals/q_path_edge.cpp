//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPathEdge::QPathEdge(int a, int b)
extern "C" Q_DECL_EXPORT
QPathEdge *ritual_ZN9QPathEdgeC1Eii(int a, int b) {
  return new QPathEdge(a, b);
}

//  int QPathEdge::next(Traversal traversal, Direction direction) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QPathEdge4nextENS_9TraversalENS_9DirectionE(
    const QPathEdge *self,
    QPathEdge::Traversal traversal,
    QPathEdge::Direction direction) {
  return self->next(traversal, direction);
}

//  void QPathEdge::setNext(Traversal traversal, Direction direction, int
//      next)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPathEdge7setNextENS_9TraversalENS_9DirectionEi(
    QPathEdge *self,
    QPathEdge::Traversal traversal,
    QPathEdge::Direction direction,
    int next) {
  self->setNext(traversal, direction, next);
}

//  void QPathEdge::setNext(Direction direction, int next)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPathEdge7setNextENS_9DirectionEi(
    QPathEdge *self,
    QPathEdge::Direction direction,
    int next) {
  self->setNext(direction, next);
}

//  Direction QPathEdge::directionTo(int vertex) const
extern "C" Q_DECL_EXPORT
QPathEdge::Direction ritual_ZNK9QPathEdge11directionToEi(
    const QPathEdge *self,
    int vertex) {
  return self->directionTo(vertex);
}

//  int QPathEdge::vertex(Direction direction) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QPathEdge6vertexENS_9DirectionE(
    const QPathEdge *self,
    QPathEdge::Direction direction) {
  return self->vertex(direction);
}

//  QPathEdge::~QPathEdge()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPathEdgeD1Ev(QPathEdge *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPathEdge::QPathEdge(const QPathEdge &other)
extern "C" Q_DECL_EXPORT
QPathEdge *ritual_ZN9QPathEdgeC1ERKS_(const QPathEdge *other) {
  return new QPathEdge(*other);
}

//  reads the data member int QPathEdge::flag
extern "C" Q_DECL_EXPORT
int ritual_get_9QPathEdge4flag(QPathEdge *self) {
  return self->flag;
}

//  writes the data member int QPathEdge::flag
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge4flag(QPathEdge *self, int value) {
  self->flag = value;
}

//  reads the data member int QPathEdge::windingA
extern "C" Q_DECL_EXPORT
int ritual_get_9QPathEdge8windingA(QPathEdge *self) {
  return self->windingA;
}

//  writes the data member int QPathEdge::windingA
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge8windingA(QPathEdge *self, int value) {
  self->windingA = value;
}

//  reads the data member int QPathEdge::windingB
extern "C" Q_DECL_EXPORT
int ritual_get_9QPathEdge8windingB(QPathEdge *self) {
  return self->windingB;
}

//  writes the data member int QPathEdge::windingB
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge8windingB(QPathEdge *self, int value) {
  self->windingB = value;
}

//  reads the data member int QPathEdge::first
extern "C" Q_DECL_EXPORT
int ritual_get_9QPathEdge5first(QPathEdge *self) {
  return self->first;
}

//  writes the data member int QPathEdge::first
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge5first(QPathEdge *self, int value) {
  self->first = value;
}

//  reads the data member int QPathEdge::second
extern "C" Q_DECL_EXPORT
int ritual_get_9QPathEdge6second(QPathEdge *self) {
  return self->second;
}

//  writes the data member int QPathEdge::second
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge6second(QPathEdge *self, int value) {
  self->second = value;
}

//  reads the data member double QPathEdge::angle
extern "C" Q_DECL_EXPORT
double ritual_get_9QPathEdge5angle(QPathEdge *self) {
  return self->angle;
}

//  writes the data member double QPathEdge::angle
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge5angle(QPathEdge *self, double value) {
  self->angle = value;
}

//  reads the data member double QPathEdge::invAngle
extern "C" Q_DECL_EXPORT
double ritual_get_9QPathEdge8invAngle(QPathEdge *self) {
  return self->invAngle;
}

//  writes the data member double QPathEdge::invAngle
extern "C" Q_DECL_EXPORT
void ritual_set_9QPathEdge8invAngle(QPathEdge *self, double value) {
  self->invAngle = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPathEdge, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPathEdge() {
  return new QMetaType(QMetaType::fromType<QPathEdge>());
}
