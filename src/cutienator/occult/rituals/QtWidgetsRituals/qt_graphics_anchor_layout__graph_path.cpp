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

//  QtGraphicsAnchorLayout::GraphPath::GraphPath()
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::GraphPath *ritual_ZN22QtGraphicsAnchorLayout9GraphPathC1Ev() {
  return new QtGraphicsAnchorLayout::GraphPath();
}

//  QtGraphicsAnchorLayout::GraphPath::~GraphPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtGraphicsAnchorLayout9GraphPathD1Ev(
    QtGraphicsAnchorLayout::GraphPath *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QtGraphicsAnchorLayout::GraphPath::GraphPath(const
//      QtGraphicsAnchorLayout::GraphPath &other)
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::GraphPath *ritual_ZN22QtGraphicsAnchorLayout9GraphPathC1ERKS0_(
    const QtGraphicsAnchorLayout::GraphPath *other) {
  return new QtGraphicsAnchorLayout::GraphPath(*other);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QSet<AnchorData *>
//      QtGraphicsAnchorLayout::GraphPath::positives
extern "C" Q_DECL_EXPORT
QSet<QtGraphicsAnchorLayout::AnchorData *> *ritual_get_22QtGraphicsAnchorLayout9GraphPath9positives(
    QtGraphicsAnchorLayout::GraphPath *self) {
  return &self->positives;
}

//  writes the data member QSet<AnchorData *>
//      QtGraphicsAnchorLayout::GraphPath::positives
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout9GraphPath9positives(
    QtGraphicsAnchorLayout::GraphPath *self,
    const QSet<QtGraphicsAnchorLayout::AnchorData *> *value) {
  self->positives = *value;
}

//  reads the data member QSet<AnchorData *>
//      QtGraphicsAnchorLayout::GraphPath::negatives
extern "C" Q_DECL_EXPORT
QSet<QtGraphicsAnchorLayout::AnchorData *> *ritual_get_22QtGraphicsAnchorLayout9GraphPath9negatives(
    QtGraphicsAnchorLayout::GraphPath *self) {
  return &self->negatives;
}

//  writes the data member QSet<AnchorData *>
//      QtGraphicsAnchorLayout::GraphPath::negatives
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout9GraphPath9negatives(
    QtGraphicsAnchorLayout::GraphPath *self,
    const QSet<QtGraphicsAnchorLayout::AnchorData *> *value) {
  self->negatives = *value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QtGraphicsAnchorLayout::GraphPath, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtGraphicsAnchorLayout_GraphPath() {
  return new QMetaType(QMetaType::fromType<QtGraphicsAnchorLayout::GraphPath>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
