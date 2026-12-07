//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Model::Model()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Model *ritual_ZN13QSSGSceneDesc5ModelC1Ev() {
  return new QSSGSceneDesc::Model();
}

//  QSSGSceneDesc::Model::~Model()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc5ModelD1Ev(QSSGSceneDesc::Model *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::Model::Model(const QSSGSceneDesc::Model &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Model *ritual_ZN13QSSGSceneDesc5ModelC1ERKS0_(
    const QSSGSceneDesc::Model *other) {
  return new QSSGSceneDesc::Model(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Model, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Model() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Model>());
}
