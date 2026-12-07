//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiDrawCallDataKey::~QSSGRhiDrawCallDataKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGRhiDrawCallDataKeyD1Ev(QSSGRhiDrawCallDataKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiDrawCallDataKey::QSSGRhiDrawCallDataKey()
extern "C" Q_DECL_EXPORT
QSSGRhiDrawCallDataKey *ritual_ZN22QSSGRhiDrawCallDataKeyC1Ev() {
  return new QSSGRhiDrawCallDataKey();
}

//  QSSGRhiDrawCallDataKey::QSSGRhiDrawCallDataKey(const
//      QSSGRhiDrawCallDataKey &other)
extern "C" Q_DECL_EXPORT
QSSGRhiDrawCallDataKey *ritual_ZN22QSSGRhiDrawCallDataKeyC1ERKS_(
    const QSSGRhiDrawCallDataKey *other) {
  return new QSSGRhiDrawCallDataKey(*other);
}

//  reads the data member const void * QSSGRhiDrawCallDataKey::cid
extern "C" Q_DECL_EXPORT
const void *ritual_get_22QSSGRhiDrawCallDataKey3cid(
    QSSGRhiDrawCallDataKey *self) {
  return self->cid;
}

//  writes the data member const void * QSSGRhiDrawCallDataKey::cid
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDrawCallDataKey3cid(
    QSSGRhiDrawCallDataKey *self,
    const void *value) {
  self->cid = value;
}

//  reads the data member const void * QSSGRhiDrawCallDataKey::model
extern "C" Q_DECL_EXPORT
const void *ritual_get_22QSSGRhiDrawCallDataKey5model(
    QSSGRhiDrawCallDataKey *self) {
  return self->model;
}

//  writes the data member const void * QSSGRhiDrawCallDataKey::model
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDrawCallDataKey5model(
    QSSGRhiDrawCallDataKey *self,
    const void *value) {
  self->model = value;
}

//  reads the data member const void * QSSGRhiDrawCallDataKey::entry
extern "C" Q_DECL_EXPORT
const void *ritual_get_22QSSGRhiDrawCallDataKey5entry(
    QSSGRhiDrawCallDataKey *self) {
  return self->entry;
}

//  writes the data member const void * QSSGRhiDrawCallDataKey::entry
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDrawCallDataKey5entry(
    QSSGRhiDrawCallDataKey *self,
    const void *value) {
  self->entry = value;
}

//  reads the data member quintptr QSSGRhiDrawCallDataKey::entryIdx
extern "C" Q_DECL_EXPORT
quintptr ritual_get_22QSSGRhiDrawCallDataKey8entryIdx(
    QSSGRhiDrawCallDataKey *self) {
  return self->entryIdx;
}

//  writes the data member quintptr QSSGRhiDrawCallDataKey::entryIdx
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDrawCallDataKey8entryIdx(
    QSSGRhiDrawCallDataKey *self,
    quintptr value) {
  self->entryIdx = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiDrawCallDataKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiDrawCallDataKey() {
  return new QMetaType(QMetaType::fromType<QSSGRhiDrawCallDataKey>());
}
