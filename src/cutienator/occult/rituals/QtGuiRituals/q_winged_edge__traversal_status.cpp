//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QWingedEdge::TraversalStatus::flipDirection()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QWingedEdge15TraversalStatus13flipDirectionEv(
    QWingedEdge::TraversalStatus *self) {
  self->flipDirection();
}

//  void QWingedEdge::TraversalStatus::flipTraversal()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QWingedEdge15TraversalStatus13flipTraversalEv(
    QWingedEdge::TraversalStatus *self) {
  self->flipTraversal();
}

//  void QWingedEdge::TraversalStatus::flip()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QWingedEdge15TraversalStatus4flipEv(
    QWingedEdge::TraversalStatus *self) {
  self->flip();
}

//  QWingedEdge::TraversalStatus::~TraversalStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QWingedEdge15TraversalStatusD1Ev(
    QWingedEdge::TraversalStatus *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWingedEdge::TraversalStatus::TraversalStatus()
extern "C" Q_DECL_EXPORT
QWingedEdge::TraversalStatus *ritual_ZN11QWingedEdge15TraversalStatusC1Ev() {
  return new QWingedEdge::TraversalStatus();
}

//  QWingedEdge::TraversalStatus::TraversalStatus(const
//      QWingedEdge::TraversalStatus &other)
extern "C" Q_DECL_EXPORT
QWingedEdge::TraversalStatus *ritual_ZN11QWingedEdge15TraversalStatusC1ERKS0_(
    const QWingedEdge::TraversalStatus *other) {
  return new QWingedEdge::TraversalStatus(*other);
}

//  reads the data member int QWingedEdge::TraversalStatus::edge
extern "C" Q_DECL_EXPORT
int ritual_get_11QWingedEdge15TraversalStatus4edge(
    QWingedEdge::TraversalStatus *self) {
  return self->edge;
}

//  writes the data member int QWingedEdge::TraversalStatus::edge
extern "C" Q_DECL_EXPORT
void ritual_set_11QWingedEdge15TraversalStatus4edge(
    QWingedEdge::TraversalStatus *self,
    int value) {
  self->edge = value;
}

//  reads the data member QPathEdge::Traversal
//      QWingedEdge::TraversalStatus::traversal
extern "C" Q_DECL_EXPORT
QPathEdge::Traversal ritual_get_11QWingedEdge15TraversalStatus9traversal(
    QWingedEdge::TraversalStatus *self) {
  return self->traversal;
}

//  writes the data member QPathEdge::Traversal
//      QWingedEdge::TraversalStatus::traversal
extern "C" Q_DECL_EXPORT
void ritual_set_11QWingedEdge15TraversalStatus9traversal(
    QWingedEdge::TraversalStatus *self,
    QPathEdge::Traversal value) {
  self->traversal = value;
}

//  reads the data member QPathEdge::Direction
//      QWingedEdge::TraversalStatus::direction
extern "C" Q_DECL_EXPORT
QPathEdge::Direction ritual_get_11QWingedEdge15TraversalStatus9direction(
    QWingedEdge::TraversalStatus *self) {
  return self->direction;
}

//  writes the data member QPathEdge::Direction
//      QWingedEdge::TraversalStatus::direction
extern "C" Q_DECL_EXPORT
void ritual_set_11QWingedEdge15TraversalStatus9direction(
    QWingedEdge::TraversalStatus *self,
    QPathEdge::Direction value) {
  self->direction = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWingedEdge::TraversalStatus, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWingedEdge_TraversalStatus() {
  return new QMetaType(QMetaType::fromType<QWingedEdge::TraversalStatus>());
}
