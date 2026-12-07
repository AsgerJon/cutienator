//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Flag::~Flag()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc4FlagD1Ev(QSSGSceneDesc::Flag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetaobject.h>

//  QSSGSceneDesc::Flag::Flag()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Flag *ritual_ZN13QSSGSceneDesc4FlagC1Ev() {
  return new QSSGSceneDesc::Flag();
}

//  QSSGSceneDesc::Flag::Flag(const QSSGSceneDesc::Flag &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Flag *ritual_ZN13QSSGSceneDesc4FlagC1ERKS0_(
    const QSSGSceneDesc::Flag *other) {
  return new QSSGSceneDesc::Flag(*other);
}

//  reads the data member QMetaEnum QSSGSceneDesc::Flag::me
extern "C" Q_DECL_EXPORT
QMetaEnum *ritual_get_13QSSGSceneDesc4Flag2me(QSSGSceneDesc::Flag *self) {
  return &self->me;
}

//  writes the data member QMetaEnum QSSGSceneDesc::Flag::me
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Flag2me(
    QSSGSceneDesc::Flag *self,
    const QMetaEnum *value) {
  self->me = *value;
}

//  reads the data member int QSSGSceneDesc::Flag::value
extern "C" Q_DECL_EXPORT
int ritual_get_13QSSGSceneDesc4Flag5value(QSSGSceneDesc::Flag *self) {
  return self->value;
}

//  writes the data member int QSSGSceneDesc::Flag::value
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Flag5value(
    QSSGSceneDesc::Flag *self,
    int value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Flag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Flag() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Flag>());
}
