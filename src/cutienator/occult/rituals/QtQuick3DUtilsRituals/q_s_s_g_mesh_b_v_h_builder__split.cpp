//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvhbuilder_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmeshbvhbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMeshBVHBuilder::Split::Split()
extern "C" Q_DECL_EXPORT
QSSGMeshBVHBuilder::Split *ritual_ZN18QSSGMeshBVHBuilder5SplitC1Ev() {
  return new QSSGMeshBVHBuilder::Split();
}

//  reads the data member Axis QSSGMeshBVHBuilder::Split::axis
extern "C" Q_DECL_EXPORT
QSSGMeshBVHBuilder::Axis ritual_get_18QSSGMeshBVHBuilder5Split4axis(
    QSSGMeshBVHBuilder::Split *self) {
  return self->axis;
}

//  writes the data member Axis QSSGMeshBVHBuilder::Split::axis
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGMeshBVHBuilder5Split4axis(
    QSSGMeshBVHBuilder::Split *self,
    QSSGMeshBVHBuilder::Axis value) {
  self->axis = value;
}

//  reads the data member float QSSGMeshBVHBuilder::Split::pos
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGMeshBVHBuilder5Split3pos(
    QSSGMeshBVHBuilder::Split *self) {
  return self->pos;
}

//  writes the data member float QSSGMeshBVHBuilder::Split::pos
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGMeshBVHBuilder5Split3pos(
    QSSGMeshBVHBuilder::Split *self,
    float value) {
  self->pos = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGMeshBVHBuilder::Split::~Split()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGMeshBVHBuilder5SplitD1Ev(
    QSSGMeshBVHBuilder::Split *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMeshBVHBuilder::Split, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMeshBVHBuilder_Split() {
  return new QMetaType(QMetaType::fromType<QSSGMeshBVHBuilder::Split>());
}
