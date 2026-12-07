//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::NodeList::NodeList(void *const *data, qsizetype n)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::NodeList *ritual_ZN13QSSGSceneDesc8NodeListC1EPKPvx(
    void *const *data,
    qsizetype n) {
  return new QSSGSceneDesc::NodeList(data, n);
}

//  QSSGSceneDesc::NodeList::~NodeList()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc8NodeListD1Ev(QSSGSceneDesc::NodeList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::NodeList::NodeList(const QSSGSceneDesc::NodeList &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::NodeList *ritual_ZN13QSSGSceneDesc8NodeListC1ERKS0_(
    const QSSGSceneDesc::NodeList *other) {
  return new QSSGSceneDesc::NodeList(*other);
}

//  reads the data member Node ** QSSGSceneDesc::NodeList::head
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node **ritual_get_13QSSGSceneDesc8NodeList4head(
    QSSGSceneDesc::NodeList *self) {
  return self->head;
}

//  writes the data member Node ** QSSGSceneDesc::NodeList::head
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8NodeList4head(
    QSSGSceneDesc::NodeList *self,
    QSSGSceneDesc::Node **value) {
  self->head = value;
}

//  reads the data member qsizetype QSSGSceneDesc::NodeList::count
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QSSGSceneDesc8NodeList5count(
    QSSGSceneDesc::NodeList *self) {
  return self->count;
}

//  writes the data member qsizetype QSSGSceneDesc::NodeList::count
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8NodeList5count(
    QSSGSceneDesc::NodeList *self,
    qsizetype value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::NodeList, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_NodeList() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::NodeList>());
}
