//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiShaderPipeline::InstanceLocations::~InstanceLocations()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiShaderPipeline17InstanceLocationsD1Ev(
    QSSGRhiShaderPipeline::InstanceLocations *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiShaderPipeline::InstanceLocations::InstanceLocations()
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline::InstanceLocations *ritual_ZN21QSSGRhiShaderPipeline17InstanceLocationsC1Ev() {
  return new QSSGRhiShaderPipeline::InstanceLocations();
}

//  QSSGRhiShaderPipeline::InstanceLocations::InstanceLocations(const
//      QSSGRhiShaderPipeline::InstanceLocations &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline::InstanceLocations *ritual_ZN21QSSGRhiShaderPipeline17InstanceLocationsC1ERKS0_(
    const QSSGRhiShaderPipeline::InstanceLocations *other) {
  return new QSSGRhiShaderPipeline::InstanceLocations(*other);
}

//  reads the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::transform0
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline17InstanceLocations10transform0(
    QSSGRhiShaderPipeline::InstanceLocations *self) {
  return self->transform0;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::transform0
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline17InstanceLocations10transform0(
    QSSGRhiShaderPipeline::InstanceLocations *self,
    int value) {
  self->transform0 = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::transform1
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline17InstanceLocations10transform1(
    QSSGRhiShaderPipeline::InstanceLocations *self) {
  return self->transform1;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::transform1
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline17InstanceLocations10transform1(
    QSSGRhiShaderPipeline::InstanceLocations *self,
    int value) {
  self->transform1 = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::transform2
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline17InstanceLocations10transform2(
    QSSGRhiShaderPipeline::InstanceLocations *self) {
  return self->transform2;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::transform2
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline17InstanceLocations10transform2(
    QSSGRhiShaderPipeline::InstanceLocations *self,
    int value) {
  self->transform2 = value;
}

//  reads the data member int QSSGRhiShaderPipeline::InstanceLocations::color
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline17InstanceLocations5color(
    QSSGRhiShaderPipeline::InstanceLocations *self) {
  return self->color;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::InstanceLocations::color
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline17InstanceLocations5color(
    QSSGRhiShaderPipeline::InstanceLocations *self,
    int value) {
  self->color = value;
}

//  reads the data member int QSSGRhiShaderPipeline::InstanceLocations::data
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline17InstanceLocations4data(
    QSSGRhiShaderPipeline::InstanceLocations *self) {
  return self->data;
}

//  writes the data member int QSSGRhiShaderPipeline::InstanceLocations::data
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline17InstanceLocations4data(
    QSSGRhiShaderPipeline::InstanceLocations *self,
    int value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiShaderPipeline::InstanceLocations, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiShaderPipeline_InstanceLocations() {
  return new QMetaType(QMetaType::fromType<QSSGRhiShaderPipeline::InstanceLocations>());
}
