//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QSSGDebugDrawSystem::VertexData::VertexData()
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::VertexData *ritual_ZN19QSSGDebugDrawSystem10VertexDataC1Ev() {
  return new QSSGDebugDrawSystem::VertexData();
}

//  reads the data member QVector3D QSSGDebugDrawSystem::VertexData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem10VertexData8position(
    QSSGDebugDrawSystem::VertexData *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QSSGDebugDrawSystem::VertexData::position
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem10VertexData8position(
    QSSGDebugDrawSystem::VertexData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector3D QSSGDebugDrawSystem::VertexData::color
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem10VertexData5color(
    QSSGDebugDrawSystem::VertexData *self) {
  return &self->color;
}

//  writes the data member QVector3D QSSGDebugDrawSystem::VertexData::color
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem10VertexData5color(
    QSSGDebugDrawSystem::VertexData *self,
    const QVector3D *value) {
  self->color = *value;
}
