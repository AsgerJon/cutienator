//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Joint::Joint()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Joint *ritual_ZN13QSSGSceneDesc5JointC1Ev() {
  return new QSSGSceneDesc::Joint();
}

//  QSSGSceneDesc::Joint::~Joint()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc5JointD1Ev(QSSGSceneDesc::Joint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::Joint::Joint(const QSSGSceneDesc::Joint &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Joint *ritual_ZN13QSSGSceneDesc5JointC1ERKS0_(
    const QSSGSceneDesc::Joint *other) {
  return new QSSGSceneDesc::Joint(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Joint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Joint() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Joint>());
}
