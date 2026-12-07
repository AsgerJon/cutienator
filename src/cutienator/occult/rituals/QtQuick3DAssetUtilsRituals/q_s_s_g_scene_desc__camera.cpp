//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Camera::Camera(RuntimeType rt)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Camera *ritual_ZN13QSSGSceneDesc6CameraC1EN21QSSGRenderGraphObject4TypeE(
    QSSGSceneDesc::Node::RuntimeType rt) {
  return new QSSGSceneDesc::Camera(rt);
}

//  QSSGSceneDesc::Camera::~Camera()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc6CameraD1Ev(QSSGSceneDesc::Camera *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::Camera::Camera(const QSSGSceneDesc::Camera &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Camera *ritual_ZN13QSSGSceneDesc6CameraC1ERKS0_(
    const QSSGSceneDesc::Camera *other) {
  return new QSSGSceneDesc::Camera(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Camera, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Camera() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Camera>());
}
