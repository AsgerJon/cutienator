//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderLayer::FogOptions::~FogOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer10FogOptionsD1Ev(
    QSSGRenderLayer::FogOptions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGRenderLayer::FogOptions::FogOptions()
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::FogOptions *ritual_ZN15QSSGRenderLayer10FogOptionsC1Ev() {
  return new QSSGRenderLayer::FogOptions();
}

//  QSSGRenderLayer::FogOptions::FogOptions(const QSSGRenderLayer::FogOptions
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::FogOptions *ritual_ZN15QSSGRenderLayer10FogOptionsC1ERKS0_(
    const QSSGRenderLayer::FogOptions *other) {
  return new QSSGRenderLayer::FogOptions(*other);
}

//  reads the data member bool QSSGRenderLayer::FogOptions::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer10FogOptions7enabled(
    QSSGRenderLayer::FogOptions *self) {
  return self->enabled;
}

//  writes the data member bool QSSGRenderLayer::FogOptions::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions7enabled(
    QSSGRenderLayer::FogOptions *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member QVector3D QSSGRenderLayer::FogOptions::color
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGRenderLayer10FogOptions5color(
    QSSGRenderLayer::FogOptions *self) {
  return &self->color;
}

//  writes the data member QVector3D QSSGRenderLayer::FogOptions::color
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions5color(
    QSSGRenderLayer::FogOptions *self,
    const QVector3D *value) {
  self->color = *value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::density
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions7density(
    QSSGRenderLayer::FogOptions *self) {
  return self->density;
}

//  writes the data member float QSSGRenderLayer::FogOptions::density
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions7density(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->density = value;
}

//  reads the data member bool QSSGRenderLayer::FogOptions::depthEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer10FogOptions12depthEnabled(
    QSSGRenderLayer::FogOptions *self) {
  return self->depthEnabled;
}

//  writes the data member bool QSSGRenderLayer::FogOptions::depthEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions12depthEnabled(
    QSSGRenderLayer::FogOptions *self,
    bool value) {
  self->depthEnabled = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::depthBegin
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions10depthBegin(
    QSSGRenderLayer::FogOptions *self) {
  return self->depthBegin;
}

//  writes the data member float QSSGRenderLayer::FogOptions::depthBegin
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions10depthBegin(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->depthBegin = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::depthEnd
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions8depthEnd(
    QSSGRenderLayer::FogOptions *self) {
  return self->depthEnd;
}

//  writes the data member float QSSGRenderLayer::FogOptions::depthEnd
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions8depthEnd(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->depthEnd = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::depthCurve
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions10depthCurve(
    QSSGRenderLayer::FogOptions *self) {
  return self->depthCurve;
}

//  writes the data member float QSSGRenderLayer::FogOptions::depthCurve
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions10depthCurve(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->depthCurve = value;
}

//  reads the data member bool QSSGRenderLayer::FogOptions::heightEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer10FogOptions13heightEnabled(
    QSSGRenderLayer::FogOptions *self) {
  return self->heightEnabled;
}

//  writes the data member bool QSSGRenderLayer::FogOptions::heightEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions13heightEnabled(
    QSSGRenderLayer::FogOptions *self,
    bool value) {
  self->heightEnabled = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::heightMin
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions9heightMin(
    QSSGRenderLayer::FogOptions *self) {
  return self->heightMin;
}

//  writes the data member float QSSGRenderLayer::FogOptions::heightMin
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions9heightMin(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->heightMin = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::heightMax
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions9heightMax(
    QSSGRenderLayer::FogOptions *self) {
  return self->heightMax;
}

//  writes the data member float QSSGRenderLayer::FogOptions::heightMax
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions9heightMax(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->heightMax = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::heightCurve
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions11heightCurve(
    QSSGRenderLayer::FogOptions *self) {
  return self->heightCurve;
}

//  writes the data member float QSSGRenderLayer::FogOptions::heightCurve
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions11heightCurve(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->heightCurve = value;
}

//  reads the data member bool QSSGRenderLayer::FogOptions::transmitEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer10FogOptions15transmitEnabled(
    QSSGRenderLayer::FogOptions *self) {
  return self->transmitEnabled;
}

//  writes the data member bool QSSGRenderLayer::FogOptions::transmitEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions15transmitEnabled(
    QSSGRenderLayer::FogOptions *self,
    bool value) {
  self->transmitEnabled = value;
}

//  reads the data member float QSSGRenderLayer::FogOptions::transmitCurve
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10FogOptions13transmitCurve(
    QSSGRenderLayer::FogOptions *self) {
  return self->transmitCurve;
}

//  writes the data member float QSSGRenderLayer::FogOptions::transmitCurve
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10FogOptions13transmitCurve(
    QSSGRenderLayer::FogOptions *self,
    float value) {
  self->transmitCurve = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderLayer::FogOptions, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderLayer_FogOptions() {
  return new QMetaType(QMetaType::fromType<QSSGRenderLayer::FogOptions>());
}
