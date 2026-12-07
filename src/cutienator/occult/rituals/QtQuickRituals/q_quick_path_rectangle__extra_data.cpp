//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPathRectangle::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickPathRectangle::ExtraData *ritual_ZN19QQuickPathRectangle9ExtraDataC1Ev() {
  return new QQuickPathRectangle::ExtraData();
}

//  bool QQuickPathRectangle::ExtraData::isRadiusSet(Qt::Corner corner)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickPathRectangle9ExtraData11isRadiusSetEN2Qt6CornerE(
    QQuickPathRectangle::ExtraData *self,
    Qt::Corner corner) {
  return self->isRadiusSet(corner);
}

//  bool QQuickPathRectangle::ExtraData::isBevelSet(Qt::Corner corner)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickPathRectangle9ExtraData10isBevelSetEN2Qt6CornerE(
    QQuickPathRectangle::ExtraData *self,
    Qt::Corner corner) {
  return self->isBevelSet(corner);
}

//  reads the data member qreal QQuickPathRectangle::ExtraData::radius
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QQuickPathRectangle9ExtraData6radius(
    QQuickPathRectangle::ExtraData *self) {
  return self->radius;
}

//  writes the data member qreal QQuickPathRectangle::ExtraData::radius
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickPathRectangle9ExtraData6radius(
    QQuickPathRectangle::ExtraData *self,
    qreal value) {
  self->radius = value;
}

//  reads the data member unsigned int
//      QQuickPathRectangle::ExtraData::cornerProperties
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QQuickPathRectangle9ExtraData16cornerProperties(
    QQuickPathRectangle::ExtraData *self) {
  return self->cornerProperties;
}

//  writes the data member unsigned int
//      QQuickPathRectangle::ExtraData::cornerProperties
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickPathRectangle9ExtraData16cornerProperties(
    QQuickPathRectangle::ExtraData *self,
    unsigned int value) {
  self->cornerProperties = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  QQuickPathRectangle::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickPathRectangle9ExtraDataD1Ev(
    QQuickPathRectangle::ExtraData *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  the QMetaType of QQuickPathRectangle::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPathRectangle_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickPathRectangle::ExtraData>());
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
