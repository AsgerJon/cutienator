//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickrectangle_p_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25:
//  the header of QQuickRectangle is included before
//  that of QQuickRectanglePrivate, which uses QQuickPen without
//  declaring it; QQuickPen is defined in the former.
//  Kept as it is when the generator runs again.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrectangle_p.h>
#include <QtQuick/private/qquickrectangle_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickRectanglePrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickRectanglePrivate::ExtraData *ritual_ZN22QQuickRectanglePrivate9ExtraDataC1Ev() {
  return new QQuickRectanglePrivate::ExtraData();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal
//      QQuickRectanglePrivate::ExtraData::topLeftRadius
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickRectanglePrivate9ExtraData13topLeftRadius(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->topLeftRadius;
}

//  writes the data member qreal
//      QQuickRectanglePrivate::ExtraData::topLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData13topLeftRadius(
    QQuickRectanglePrivate::ExtraData *self,
    qreal value) {
  self->topLeftRadius = value;
}

//  reads the data member qreal
//      QQuickRectanglePrivate::ExtraData::topRightRadius
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickRectanglePrivate9ExtraData14topRightRadius(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->topRightRadius;
}

//  writes the data member qreal
//      QQuickRectanglePrivate::ExtraData::topRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData14topRightRadius(
    QQuickRectanglePrivate::ExtraData *self,
    qreal value) {
  self->topRightRadius = value;
}

//  reads the data member qreal
//      QQuickRectanglePrivate::ExtraData::bottomLeftRadius
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickRectanglePrivate9ExtraData16bottomLeftRadius(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->bottomLeftRadius;
}

//  writes the data member qreal
//      QQuickRectanglePrivate::ExtraData::bottomLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData16bottomLeftRadius(
    QQuickRectanglePrivate::ExtraData *self,
    qreal value) {
  self->bottomLeftRadius = value;
}

//  reads the data member qreal
//      QQuickRectanglePrivate::ExtraData::bottomRightRadius
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickRectanglePrivate9ExtraData17bottomRightRadius(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->bottomRightRadius;
}

//  writes the data member qreal
//      QQuickRectanglePrivate::ExtraData::bottomRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData17bottomRightRadius(
    QQuickRectanglePrivate::ExtraData *self,
    qreal value) {
  self->bottomRightRadius = value;
}

//  reads the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isTopLeftRadiusSet
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_22QQuickRectanglePrivate9ExtraData18isTopLeftRadiusSet(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->isTopLeftRadiusSet;
}

//  writes the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isTopLeftRadiusSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData18isTopLeftRadiusSet(
    QQuickRectanglePrivate::ExtraData *self,
    unsigned int value) {
  self->isTopLeftRadiusSet = value;
}

//  reads the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isTopRightRadiusSet
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_22QQuickRectanglePrivate9ExtraData19isTopRightRadiusSet(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->isTopRightRadiusSet;
}

//  writes the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isTopRightRadiusSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData19isTopRightRadiusSet(
    QQuickRectanglePrivate::ExtraData *self,
    unsigned int value) {
  self->isTopRightRadiusSet = value;
}

//  reads the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isBottomLeftRadiusSet
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_22QQuickRectanglePrivate9ExtraData21isBottomLeftRadiusSet(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->isBottomLeftRadiusSet;
}

//  writes the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isBottomLeftRadiusSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData21isBottomLeftRadiusSet(
    QQuickRectanglePrivate::ExtraData *self,
    unsigned int value) {
  self->isBottomLeftRadiusSet = value;
}

//  reads the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isBottomRightRadiusSet
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_22QQuickRectanglePrivate9ExtraData22isBottomRightRadiusSet(
    QQuickRectanglePrivate::ExtraData *self) {
  return self->isBottomRightRadiusSet;
}

//  writes the data member unsigned int
//      QQuickRectanglePrivate::ExtraData::isBottomRightRadiusSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickRectanglePrivate9ExtraData22isBottomRightRadiusSet(
    QQuickRectanglePrivate::ExtraData *self,
    unsigned int value) {
  self->isBottomRightRadiusSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRectanglePrivate::ExtraData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRectanglePrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickRectanglePrivate::ExtraData>());
}
