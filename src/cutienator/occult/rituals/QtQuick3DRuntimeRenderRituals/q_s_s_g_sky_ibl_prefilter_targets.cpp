//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanag
//  er_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSkyIblPrefilterTargets::~QSSGSkyIblPrefilterTargets()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGSkyIblPrefilterTargetsD1Ev(
    QSSGSkyIblPrefilterTargets *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSkyIblPrefilterTargets::QSSGSkyIblPrefilterTargets()
extern "C" Q_DECL_EXPORT
QSSGSkyIblPrefilterTargets *ritual_ZN26QSSGSkyIblPrefilterTargetsC1Ev() {
  return new QSSGSkyIblPrefilterTargets();
}

//  QSSGSkyIblPrefilterTargets::QSSGSkyIblPrefilterTargets(const
//      QSSGSkyIblPrefilterTargets &other)
extern "C" Q_DECL_EXPORT
QSSGSkyIblPrefilterTargets *ritual_ZN26QSSGSkyIblPrefilterTargetsC1ERKS_(
    const QSSGSkyIblPrefilterTargets *other) {
  return new QSSGSkyIblPrefilterTargets(*other);
}

//  reads the data member int QSSGSkyIblPrefilterTargets::mipmapCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QSSGSkyIblPrefilterTargets11mipmapCount(
    QSSGSkyIblPrefilterTargets *self) {
  return self->mipmapCount;
}

//  writes the data member int QSSGSkyIblPrefilterTargets::mipmapCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGSkyIblPrefilterTargets11mipmapCount(
    QSSGSkyIblPrefilterTargets *self,
    int value) {
  self->mipmapCount = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGSkyIblPrefilterTargets::renderPassDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_26QSSGSkyIblPrefilterTargets14renderPassDesc(
    QSSGSkyIblPrefilterTargets *self) {
  return self->renderPassDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGSkyIblPrefilterTargets::renderPassDesc
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGSkyIblPrefilterTargets14renderPassDesc(
    QSSGSkyIblPrefilterTargets *self,
    QRhiRenderPassDescriptor *value) {
  self->renderPassDesc = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSkyIblPrefilterTargets, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSkyIblPrefilterTargets() {
  return new QMetaType(QMetaType::fromType<QSSGSkyIblPrefilterTargets>());
}
