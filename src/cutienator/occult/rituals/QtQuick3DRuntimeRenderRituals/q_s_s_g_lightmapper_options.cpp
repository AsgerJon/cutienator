//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssglightmapper.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssglightmapper.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLightmapperOptions::~QSSGLightmapperOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGLightmapperOptionsD1Ev(QSSGLightmapperOptions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QSSGLightmapperOptions::QSSGLightmapperOptions()
extern "C" Q_DECL_EXPORT
QSSGLightmapperOptions *ritual_ZN22QSSGLightmapperOptionsC1Ev() {
  return new QSSGLightmapperOptions();
}

//  QSSGLightmapperOptions::QSSGLightmapperOptions(const
//      QSSGLightmapperOptions &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapperOptions *ritual_ZN22QSSGLightmapperOptionsC1ERKS_(
    const QSSGLightmapperOptions *other) {
  return new QSSGLightmapperOptions(*other);
}

//  reads the data member float QSSGLightmapperOptions::opacityThreshold
extern "C" Q_DECL_EXPORT
float ritual_get_22QSSGLightmapperOptions16opacityThreshold(
    QSSGLightmapperOptions *self) {
  return self->opacityThreshold;
}

//  writes the data member float QSSGLightmapperOptions::opacityThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions16opacityThreshold(
    QSSGLightmapperOptions *self,
    float value) {
  self->opacityThreshold = value;
}

//  reads the data member float QSSGLightmapperOptions::bias
extern "C" Q_DECL_EXPORT
float ritual_get_22QSSGLightmapperOptions4bias(
    QSSGLightmapperOptions *self) {
  return self->bias;
}

//  writes the data member float QSSGLightmapperOptions::bias
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions4bias(
    QSSGLightmapperOptions *self,
    float value) {
  self->bias = value;
}

//  reads the data member bool QSSGLightmapperOptions::useAdaptiveBias
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSSGLightmapperOptions15useAdaptiveBias(
    QSSGLightmapperOptions *self) {
  return self->useAdaptiveBias;
}

//  writes the data member bool QSSGLightmapperOptions::useAdaptiveBias
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions15useAdaptiveBias(
    QSSGLightmapperOptions *self,
    bool value) {
  self->useAdaptiveBias = value;
}

//  reads the data member bool QSSGLightmapperOptions::indirectLightEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSSGLightmapperOptions20indirectLightEnabled(
    QSSGLightmapperOptions *self) {
  return self->indirectLightEnabled;
}

//  writes the data member bool QSSGLightmapperOptions::indirectLightEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions20indirectLightEnabled(
    QSSGLightmapperOptions *self,
    bool value) {
  self->indirectLightEnabled = value;
}

//  reads the data member int QSSGLightmapperOptions::indirectLightSamples
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGLightmapperOptions20indirectLightSamples(
    QSSGLightmapperOptions *self) {
  return self->indirectLightSamples;
}

//  writes the data member int QSSGLightmapperOptions::indirectLightSamples
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions20indirectLightSamples(
    QSSGLightmapperOptions *self,
    int value) {
  self->indirectLightSamples = value;
}

//  reads the data member int
//      QSSGLightmapperOptions::indirectLightWorkgroupSize
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGLightmapperOptions26indirectLightWorkgroupSize(
    QSSGLightmapperOptions *self) {
  return self->indirectLightWorkgroupSize;
}

//  writes the data member int
//      QSSGLightmapperOptions::indirectLightWorkgroupSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions26indirectLightWorkgroupSize(
    QSSGLightmapperOptions *self,
    int value) {
  self->indirectLightWorkgroupSize = value;
}

//  reads the data member int QSSGLightmapperOptions::indirectLightBounces
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGLightmapperOptions20indirectLightBounces(
    QSSGLightmapperOptions *self) {
  return self->indirectLightBounces;
}

//  writes the data member int QSSGLightmapperOptions::indirectLightBounces
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions20indirectLightBounces(
    QSSGLightmapperOptions *self,
    int value) {
  self->indirectLightBounces = value;
}

//  reads the data member float QSSGLightmapperOptions::indirectLightFactor
extern "C" Q_DECL_EXPORT
float ritual_get_22QSSGLightmapperOptions19indirectLightFactor(
    QSSGLightmapperOptions *self) {
  return self->indirectLightFactor;
}

//  writes the data member float QSSGLightmapperOptions::indirectLightFactor
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions19indirectLightFactor(
    QSSGLightmapperOptions *self,
    float value) {
  self->indirectLightFactor = value;
}

//  reads the data member QString QSSGLightmapperOptions::source
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSSGLightmapperOptions6source(
    QSSGLightmapperOptions *self) {
  return new QString(self->source);
}

//  writes the data member QString QSSGLightmapperOptions::source
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions6source(
    QSSGLightmapperOptions *self,
    const QString *value) {
  self->source = *value;
}

//  reads the data member float QSSGLightmapperOptions::sigma
extern "C" Q_DECL_EXPORT
float ritual_get_22QSSGLightmapperOptions5sigma(
    QSSGLightmapperOptions *self) {
  return self->sigma;
}

//  writes the data member float QSSGLightmapperOptions::sigma
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions5sigma(
    QSSGLightmapperOptions *self,
    float value) {
  self->sigma = value;
}

//  reads the data member float QSSGLightmapperOptions::texelsPerUnit
extern "C" Q_DECL_EXPORT
float ritual_get_22QSSGLightmapperOptions13texelsPerUnit(
    QSSGLightmapperOptions *self) {
  return self->texelsPerUnit;
}

//  writes the data member float QSSGLightmapperOptions::texelsPerUnit
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGLightmapperOptions13texelsPerUnit(
    QSSGLightmapperOptions *self,
    float value) {
  self->texelsPerUnit = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapperOptions, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapperOptions() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapperOptions>());
}
