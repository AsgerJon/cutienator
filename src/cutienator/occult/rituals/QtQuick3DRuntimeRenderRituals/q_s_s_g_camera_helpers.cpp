//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h, Qt
//  6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-07: 'ritual_meta_type_QSSGCameraHelpers' taken
//  out, which the finishing class run of 2026-12-07 added (MetaTypeExpert):
//  the linker refuses the QMetaType Qt's template 'QMetaType::fromType'
//  makes of QSSGCameraHelpers, as it needs
//  'QSSGCameraHelpers::QSSGCameraHelpers()', which no library of Qt offers,
//  and refuses it at no ritual alone, so Summon left the whole file out. A
//  retake adds it again; take it out again by hand.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtGui/QMatrix4x4>

//  QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const QSSGCameraId
//      cameraId, const QMatrix4x4 *globalTransform)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZN17QSSGCameraHelpers23getViewProjectionMatrixE12QSSGCameraIdPK10QMatrix4x4(
    const QSSGCameraId *cameraId,
    const QMatrix4x4 *globalTransform) {
  return new QMatrix4x4(
      QSSGCameraHelpers::getViewProjectionMatrix(
          *cameraId,
          globalTransform));
}

//  QSSGCameraHelpers::~QSSGCameraHelpers()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGCameraHelpersD1Ev(QSSGCameraHelpers *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGCameraHelpers::QSSGCameraHelpers(const QSSGCameraHelpers &other)
extern "C" Q_DECL_EXPORT
QSSGCameraHelpers *ritual_ZN17QSSGCameraHelpersC1ERKS_(
    const QSSGCameraHelpers *other) {
  return new QSSGCameraHelpers(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>
