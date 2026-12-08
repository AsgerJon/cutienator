//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderReflectionProbe::~QSSGShaderReflectionProbe()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGShaderReflectionProbeD1Ev(
    QSSGShaderReflectionProbe *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGShaderReflectionProbe::QSSGShaderReflectionProbe()
extern "C" Q_DECL_EXPORT
QSSGShaderReflectionProbe *ritual_ZN25QSSGShaderReflectionProbeC1Ev() {
  return new QSSGShaderReflectionProbe();
}

//  QSSGShaderReflectionProbe::QSSGShaderReflectionProbe(const
//      QSSGShaderReflectionProbe &other)
extern "C" Q_DECL_EXPORT
QSSGShaderReflectionProbe *ritual_ZN25QSSGShaderReflectionProbeC1ERKS_(
    const QSSGShaderReflectionProbe *other) {
  return new QSSGShaderReflectionProbe(*other);
}

//  reads the data member QVector3D
//      QSSGShaderReflectionProbe::probeCubeMapCenter
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGShaderReflectionProbe18probeCubeMapCenter(
    QSSGShaderReflectionProbe *self) {
  return &self->probeCubeMapCenter;
}

//  writes the data member QVector3D
//      QSSGShaderReflectionProbe::probeCubeMapCenter
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGShaderReflectionProbe18probeCubeMapCenter(
    QSSGShaderReflectionProbe *self,
    const QVector3D *value) {
  self->probeCubeMapCenter = *value;
}

//  reads the data member QVector3D QSSGShaderReflectionProbe::probeBoxMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGShaderReflectionProbe11probeBoxMax(
    QSSGShaderReflectionProbe *self) {
  return &self->probeBoxMax;
}

//  writes the data member QVector3D QSSGShaderReflectionProbe::probeBoxMax
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGShaderReflectionProbe11probeBoxMax(
    QSSGShaderReflectionProbe *self,
    const QVector3D *value) {
  self->probeBoxMax = *value;
}

//  reads the data member QVector3D QSSGShaderReflectionProbe::probeBoxMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGShaderReflectionProbe11probeBoxMin(
    QSSGShaderReflectionProbe *self) {
  return &self->probeBoxMin;
}

//  writes the data member QVector3D QSSGShaderReflectionProbe::probeBoxMin
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGShaderReflectionProbe11probeBoxMin(
    QSSGShaderReflectionProbe *self,
    const QVector3D *value) {
  self->probeBoxMin = *value;
}

//  reads the data member bool QSSGShaderReflectionProbe::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGShaderReflectionProbe7enabled(
    QSSGShaderReflectionProbe *self) {
  return self->enabled;
}

//  writes the data member bool QSSGShaderReflectionProbe::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGShaderReflectionProbe7enabled(
    QSSGShaderReflectionProbe *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member int QSSGShaderReflectionProbe::parallaxCorrection
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGShaderReflectionProbe18parallaxCorrection(
    QSSGShaderReflectionProbe *self) {
  return self->parallaxCorrection;
}

//  writes the data member int QSSGShaderReflectionProbe::parallaxCorrection
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGShaderReflectionProbe18parallaxCorrection(
    QSSGShaderReflectionProbe *self,
    int value) {
  self->parallaxCorrection = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderReflectionProbe, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderReflectionProbe() {
  return new QMetaType(QMetaType::fromType<QSSGShaderReflectionProbe>());
}
