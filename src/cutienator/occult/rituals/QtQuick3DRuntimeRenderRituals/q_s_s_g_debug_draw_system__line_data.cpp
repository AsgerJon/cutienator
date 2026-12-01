//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>

//  QSSGDebugDrawSystem::LineData::LineData()
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::LineData *ritual_ZN19QSSGDebugDrawSystem8LineDataC1Ev() {
  return new QSSGDebugDrawSystem::LineData();
}

//  reads the data member QVector3D QSSGDebugDrawSystem::LineData::startPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem8LineData10startPoint(
    QSSGDebugDrawSystem::LineData *self) {
  return &self->startPoint;
}

//  writes the data member QVector3D
//      QSSGDebugDrawSystem::LineData::startPoint
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8LineData10startPoint(
    QSSGDebugDrawSystem::LineData *self,
    const QVector3D *value) {
  self->startPoint = *value;
}

//  reads the data member QVector3D QSSGDebugDrawSystem::LineData::endPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem8LineData8endPoint(
    QSSGDebugDrawSystem::LineData *self) {
  return &self->endPoint;
}

//  writes the data member QVector3D QSSGDebugDrawSystem::LineData::endPoint
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8LineData8endPoint(
    QSSGDebugDrawSystem::LineData *self,
    const QVector3D *value) {
  self->endPoint = *value;
}

//  reads the data member QColor QSSGDebugDrawSystem::LineData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QSSGDebugDrawSystem8LineData5color(
    QSSGDebugDrawSystem::LineData *self) {
  return &self->color;
}

//  writes the data member QColor QSSGDebugDrawSystem::LineData::color
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8LineData5color(
    QSSGDebugDrawSystem::LineData *self,
    const QColor *value) {
  self->color = *value;
}
