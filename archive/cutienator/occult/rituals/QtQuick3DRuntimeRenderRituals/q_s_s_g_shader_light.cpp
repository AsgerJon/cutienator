//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGShaderLight::operator<(const QSSGShaderLight &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGShaderLightltERKS_(
    const QSSGShaderLight *self,
    const QSSGShaderLight *o) {
  return self->operator<(*o);
}

//  QSSGShaderLight::~QSSGShaderLight()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGShaderLightD1Ev(QSSGShaderLight *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGShaderLight::QSSGShaderLight()
extern "C" Q_DECL_EXPORT
QSSGShaderLight *ritual_ZN15QSSGShaderLightC1Ev() {
  return new QSSGShaderLight();
}

//  QSSGShaderLight::QSSGShaderLight(const QSSGShaderLight &other)
extern "C" Q_DECL_EXPORT
QSSGShaderLight *ritual_ZN15QSSGShaderLightC1ERKS_(
    const QSSGShaderLight *other) {
  return new QSSGShaderLight(*other);
}

//  reads the data member QSSGRenderLight * QSSGShaderLight::light
extern "C" Q_DECL_EXPORT
QSSGRenderLight *ritual_get_15QSSGShaderLight5light(QSSGShaderLight *self) {
  return self->light;
}

//  writes the data member QSSGRenderLight * QSSGShaderLight::light
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderLight5light(
    QSSGShaderLight *self,
    QSSGRenderLight *value) {
  self->light = value;
}

//  reads the data member bool QSSGShaderLight::shadows
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGShaderLight7shadows(QSSGShaderLight *self) {
  return self->shadows;
}

//  writes the data member bool QSSGShaderLight::shadows
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderLight7shadows(
    QSSGShaderLight *self,
    bool value) {
  self->shadows = value;
}

//  reads the data member QVector3D QSSGShaderLight::direction
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGShaderLight9direction(QSSGShaderLight *self) {
  return &self->direction;
}

//  writes the data member QVector3D QSSGShaderLight::direction
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGShaderLight9direction(
    QSSGShaderLight *self,
    const QVector3D *value) {
  self->direction = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderLight, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderLight() {
  return new QMetaType(QMetaType::fromType<QSSGShaderLight>());
}
