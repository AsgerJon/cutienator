//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanag
//  er_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSkyIblFaceTargets::~QSSGSkyIblFaceTargets()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGSkyIblFaceTargetsD1Ev(QSSGSkyIblFaceTargets *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets()
extern "C" Q_DECL_EXPORT
QSSGSkyIblFaceTargets *ritual_ZN21QSSGSkyIblFaceTargetsC1Ev() {
  return new QSSGSkyIblFaceTargets();
}

//  QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets(const QSSGSkyIblFaceTargets
//      &other)
extern "C" Q_DECL_EXPORT
QSSGSkyIblFaceTargets *ritual_ZN21QSSGSkyIblFaceTargetsC1ERKS_(
    const QSSGSkyIblFaceTargets *other) {
  return new QSSGSkyIblFaceTargets(*other);
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGSkyIblFaceTargets::renderPassDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_21QSSGSkyIblFaceTargets14renderPassDesc(
    QSSGSkyIblFaceTargets *self) {
  return self->renderPassDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGSkyIblFaceTargets::renderPassDesc
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGSkyIblFaceTargets14renderPassDesc(
    QSSGSkyIblFaceTargets *self,
    QRhiRenderPassDescriptor *value) {
  self->renderPassDesc = value;
}
