//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/QVector3D>
#include <QtGui/QMatrix4x4>

//  QSSGParticlesRenderable::QSSGParticlesRenderable(QSSGRenderableObjectFlag
//      s inFlags, const QVector3D &inWorldCenterPt, QSSGRenderer *rendr,
//      const QMatrix4x4 &inGlobalTransform, const QSSGRenderParticles
//      &inParticles, QSSGRenderableImage *inFirstImage, QSSGRenderableImage
//      *inColorTable, const QSSGShaderLightListView &inLights, float
//      inOpacity, QSSGShaderParticleMaterialKey inShaderKey)
extern "C" Q_DECL_EXPORT
QSSGParticlesRenderable *ritual_ZN23QSSGParticlesRenderableC1E25QSSGRenderableObjectFlagsRK9QVector3DP12QSSGRendererRK10QMatrix4x4RK19QSSGRenderParticlesP19QSSGRenderableImageSD_RK12QSSGDataViewI15QSSGShaderLightEf25QSSGShaderBaseMaterialKeyI39QSSGShaderParticleMaterialKeyPropertiesLm1EE(
    const QSSGRenderableObjectFlags *inFlags,
    const QVector3D *inWorldCenterPt,
    QSSGRenderer *rendr,
    const QMatrix4x4 *inGlobalTransform,
    const QSSGRenderParticles *inParticles,
    QSSGRenderableImage *inFirstImage,
    QSSGRenderableImage *inColorTable,
    const QSSGShaderLightListView *inLights,
    float inOpacity,
    const QSSGShaderParticleMaterialKey *inShaderKey) {
  return new QSSGParticlesRenderable(
      *inFlags,
      *inWorldCenterPt,
      rendr,
      *inGlobalTransform,
      *inParticles,
      inFirstImage,
      inColorTable,
      *inLights,
      inOpacity,
      *inShaderKey);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGRenderer * QSSGParticlesRenderable::renderer
extern "C" Q_DECL_EXPORT
QSSGRenderer *ritual_get_23QSSGParticlesRenderable8renderer(
    QSSGParticlesRenderable *self) {
  return self->renderer;
}

//  writes the data member QSSGRenderer * QSSGParticlesRenderable::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGParticlesRenderable8renderer(
    QSSGParticlesRenderable *self,
    QSSGRenderer *value) {
  self->renderer = value;
}

//  reads the data member const QSSGRenderParticles &
//      QSSGParticlesRenderable::particles
extern "C" Q_DECL_EXPORT
const QSSGRenderParticles *ritual_get_23QSSGParticlesRenderable9particles(
    QSSGParticlesRenderable *self) {
  return &(self->particles);
}

//  reads the data member QSSGRenderableImage *
//      QSSGParticlesRenderable::firstImage
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_get_23QSSGParticlesRenderable10firstImage(
    QSSGParticlesRenderable *self) {
  return self->firstImage;
}

//  writes the data member QSSGRenderableImage *
//      QSSGParticlesRenderable::firstImage
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGParticlesRenderable10firstImage(
    QSSGParticlesRenderable *self,
    QSSGRenderableImage *value) {
  self->firstImage = value;
}

//  reads the data member QSSGRenderableImage *
//      QSSGParticlesRenderable::colorTable
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_get_23QSSGParticlesRenderable10colorTable(
    QSSGParticlesRenderable *self) {
  return self->colorTable;
}

//  writes the data member QSSGRenderableImage *
//      QSSGParticlesRenderable::colorTable
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGParticlesRenderable10colorTable(
    QSSGParticlesRenderable *self,
    QSSGRenderableImage *value) {
  self->colorTable = value;
}

//  reads the data member const QSSGShaderLightListView &
//      QSSGParticlesRenderable::lights
extern "C" Q_DECL_EXPORT
const QSSGShaderLightListView *ritual_get_23QSSGParticlesRenderable6lights(
    QSSGParticlesRenderable *self) {
  return &(self->lights);
}

//  reads the data member QMatrix4x4 QSSGParticlesRenderable::globalTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_23QSSGParticlesRenderable15globalTransform(
    QSSGParticlesRenderable *self) {
  return &self->globalTransform;
}

//  writes the data member QMatrix4x4
//      QSSGParticlesRenderable::globalTransform
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGParticlesRenderable15globalTransform(
    QSSGParticlesRenderable *self,
    const QMatrix4x4 *value) {
  self->globalTransform = *value;
}

//  reads the data member float QSSGParticlesRenderable::opacity
extern "C" Q_DECL_EXPORT
float ritual_get_23QSSGParticlesRenderable7opacity(
    QSSGParticlesRenderable *self) {
  return self->opacity;
}

//  writes the data member float QSSGParticlesRenderable::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGParticlesRenderable7opacity(
    QSSGParticlesRenderable *self,
    float value) {
  self->opacity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGParticlesRenderable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGParticlesRenderable() {
  return new QMetaType(QMetaType::fromType<QSSGParticlesRenderable>());
}
