//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::ListView::~ListView()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc8ListViewD1Ev(QSSGSceneDesc::ListView *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>

//  QSSGSceneDesc::ListView::ListView()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::ListView *ritual_ZN13QSSGSceneDesc8ListViewC1Ev() {
  return new QSSGSceneDesc::ListView();
}

//  QSSGSceneDesc::ListView::ListView(const QSSGSceneDesc::ListView &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::ListView *ritual_ZN13QSSGSceneDesc8ListViewC1ERKS0_(
    const QSSGSceneDesc::ListView *other) {
  return new QSSGSceneDesc::ListView(*other);
}

//  reads the data member QMetaType QSSGSceneDesc::ListView::mt
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_13QSSGSceneDesc8ListView2mt(
    QSSGSceneDesc::ListView *self) {
  return &self->mt;
}

//  writes the data member QMetaType QSSGSceneDesc::ListView::mt
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8ListView2mt(
    QSSGSceneDesc::ListView *self,
    const QMetaType *value) {
  self->mt = *value;
}

//  reads the data member void * QSSGSceneDesc::ListView::data
extern "C" Q_DECL_EXPORT
void *ritual_get_13QSSGSceneDesc8ListView4data(
    QSSGSceneDesc::ListView *self) {
  return self->data;
}

//  writes the data member void * QSSGSceneDesc::ListView::data
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8ListView4data(
    QSSGSceneDesc::ListView *self,
    void *value) {
  self->data = value;
}

//  reads the data member qsizetype QSSGSceneDesc::ListView::count
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QSSGSceneDesc8ListView5count(
    QSSGSceneDesc::ListView *self) {
  return self->count;
}

//  writes the data member qsizetype QSSGSceneDesc::ListView::count
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8ListView5count(
    QSSGSceneDesc::ListView *self,
    qsizetype value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QSSGSceneDesc::ListView, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_ListView() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::ListView>());
}
