//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskin_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderskin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderSkin::QSSGRenderSkin()
extern "C" Q_DECL_EXPORT
QSSGRenderSkin *ritual_ZN14QSSGRenderSkinC1Ev() {
  return new QSSGRenderSkin();
}

//  QSSGRenderSkin::~QSSGRenderSkin()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderSkinD1Ev(QSSGRenderSkin *self) {
  delete self;
}

//  QByteArray &QSSGRenderSkin::boneData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN14QSSGRenderSkin8boneDataEv(QSSGRenderSkin *self) {
  return &(self->boneData());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member quint32 QSSGRenderSkin::boneCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_14QSSGRenderSkin9boneCount(QSSGRenderSkin *self) {
  return self->boneCount;
}

//  writes the data member quint32 QSSGRenderSkin::boneCount
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderSkin9boneCount(
    QSSGRenderSkin *self,
    quint32 value) {
  self->boneCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSkin, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSkin() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSkin>());
}
