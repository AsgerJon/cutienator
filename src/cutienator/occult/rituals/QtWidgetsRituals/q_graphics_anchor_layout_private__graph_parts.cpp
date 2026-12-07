//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsanchorlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGraphicsAnchorLayoutPrivate::GraphParts::~GraphParts()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QGraphicsAnchorLayoutPrivate10GraphPartsD1Ev(
    QGraphicsAnchorLayoutPrivate::GraphParts *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qsimplex_p.h>
#include <QtCore/qlist.h>

//  QGraphicsAnchorLayoutPrivate::GraphParts::GraphParts()
extern "C" Q_DECL_EXPORT
QGraphicsAnchorLayoutPrivate::GraphParts *ritual_ZN28QGraphicsAnchorLayoutPrivate10GraphPartsC1Ev() {
  return new QGraphicsAnchorLayoutPrivate::GraphParts();
}

//  QGraphicsAnchorLayoutPrivate::GraphParts::GraphParts(const
//      QGraphicsAnchorLayoutPrivate::GraphParts &other)
extern "C" Q_DECL_EXPORT
QGraphicsAnchorLayoutPrivate::GraphParts *ritual_ZN28QGraphicsAnchorLayoutPrivate10GraphPartsC1ERKS0_(
    const QGraphicsAnchorLayoutPrivate::GraphParts *other) {
  return new QGraphicsAnchorLayoutPrivate::GraphParts(*other);
}

//  reads the data member QList<QSimplexConstraint *>
//      QGraphicsAnchorLayoutPrivate::GraphParts::trunkConstraints
extern "C" Q_DECL_EXPORT
QList<QSimplexConstraint *> *ritual_get_28QGraphicsAnchorLayoutPrivate10GraphParts16trunkConstraints(
    QGraphicsAnchorLayoutPrivate::GraphParts *self) {
  return &self->trunkConstraints;
}

//  writes the data member QList<QSimplexConstraint *>
//      QGraphicsAnchorLayoutPrivate::GraphParts::trunkConstraints
extern "C" Q_DECL_EXPORT
void ritual_set_28QGraphicsAnchorLayoutPrivate10GraphParts16trunkConstraints(
    QGraphicsAnchorLayoutPrivate::GraphParts *self,
    const QList<QSimplexConstraint *> *value) {
  self->trunkConstraints = *value;
}

//  reads the data member QList<QSimplexConstraint *>
//      QGraphicsAnchorLayoutPrivate::GraphParts::nonTrunkConstraints
extern "C" Q_DECL_EXPORT
QList<QSimplexConstraint *> *ritual_get_28QGraphicsAnchorLayoutPrivate10GraphParts19nonTrunkConstraints(
    QGraphicsAnchorLayoutPrivate::GraphParts *self) {
  return &self->nonTrunkConstraints;
}

//  writes the data member QList<QSimplexConstraint *>
//      QGraphicsAnchorLayoutPrivate::GraphParts::nonTrunkConstraints
extern "C" Q_DECL_EXPORT
void ritual_set_28QGraphicsAnchorLayoutPrivate10GraphParts19nonTrunkConstraints(
    QGraphicsAnchorLayoutPrivate::GraphParts *self,
    const QList<QSimplexConstraint *> *value) {
  self->nonTrunkConstraints = *value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsAnchorLayoutPrivate::GraphParts, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsAnchorLayoutPrivate_GraphParts() {
  return new QMetaType(QMetaType::fromType<QGraphicsAnchorLayoutPrivate::GraphParts>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
