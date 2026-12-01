//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DModel::Material::Material()
extern "C" Q_DECL_EXPORT
QQuick3DModel::Material *ritual_ZN13QQuick3DModel8MaterialC1Ev() {
  return new QQuick3DModel::Material();
}

//  reads the data member QQuick3DMaterial *
//      QQuick3DModel::Material::material
extern "C" Q_DECL_EXPORT
QQuick3DMaterial *ritual_get_13QQuick3DModel8Material8material(
    QQuick3DModel::Material *self) {
  return self->material;
}

//  writes the data member QQuick3DMaterial *
//      QQuick3DModel::Material::material
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuick3DModel8Material8material(
    QQuick3DModel::Material *self,
    QQuick3DMaterial *value) {
  self->material = value;
}

//  reads the data member bool QQuick3DModel::Material::refed
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQuick3DModel8Material5refed(
    QQuick3DModel::Material *self) {
  return self->refed;
}

//  writes the data member bool QQuick3DModel::Material::refed
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuick3DModel8Material5refed(
    QQuick3DModel::Material *self,
    bool value) {
  self->refed = value;
}
