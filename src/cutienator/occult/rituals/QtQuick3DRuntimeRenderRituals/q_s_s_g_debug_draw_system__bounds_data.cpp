//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgbounds3_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>

//  QSSGDebugDrawSystem::BoundsData::BoundsData()
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::BoundsData *ritual_ZN19QSSGDebugDrawSystem10BoundsDataC1Ev() {
  return new QSSGDebugDrawSystem::BoundsData();
}

//  reads the data member QSSGBounds3 QSSGDebugDrawSystem::BoundsData::bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_19QSSGDebugDrawSystem10BoundsData6bounds(
    QSSGDebugDrawSystem::BoundsData *self) {
  return &self->bounds;
}

//  writes the data member QSSGBounds3
//      QSSGDebugDrawSystem::BoundsData::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem10BoundsData6bounds(
    QSSGDebugDrawSystem::BoundsData *self,
    const QSSGBounds3 *value) {
  self->bounds = *value;
}

//  reads the data member QColor QSSGDebugDrawSystem::BoundsData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QSSGDebugDrawSystem10BoundsData5color(
    QSSGDebugDrawSystem::BoundsData *self) {
  return &self->color;
}

//  writes the data member QColor QSSGDebugDrawSystem::BoundsData::color
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem10BoundsData5color(
    QSSGDebugDrawSystem::BoundsData *self,
    const QColor *value) {
  self->color = *value;
}
