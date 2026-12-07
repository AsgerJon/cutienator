//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderInstanceTableEntry::~QSSGRenderInstanceTableEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderInstanceTableEntryD1Ev(
    QSSGRenderInstanceTableEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGRenderInstanceTableEntry::QSSGRenderInstanceTableEntry()
extern "C" Q_DECL_EXPORT
QSSGRenderInstanceTableEntry *ritual_ZN28QSSGRenderInstanceTableEntryC1Ev() {
  return new QSSGRenderInstanceTableEntry();
}

//  QSSGRenderInstanceTableEntry::QSSGRenderInstanceTableEntry(const
//      QSSGRenderInstanceTableEntry &other)
extern "C" Q_DECL_EXPORT
QSSGRenderInstanceTableEntry *ritual_ZN28QSSGRenderInstanceTableEntryC1ERKS_(
    const QSSGRenderInstanceTableEntry *other) {
  return new QSSGRenderInstanceTableEntry(*other);
}

//  reads the data member QVector4D QSSGRenderInstanceTableEntry::row0
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QSSGRenderInstanceTableEntry4row0(
    QSSGRenderInstanceTableEntry *self) {
  return &self->row0;
}

//  writes the data member QVector4D QSSGRenderInstanceTableEntry::row0
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderInstanceTableEntry4row0(
    QSSGRenderInstanceTableEntry *self,
    const QVector4D *value) {
  self->row0 = *value;
}

//  reads the data member QVector4D QSSGRenderInstanceTableEntry::row1
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QSSGRenderInstanceTableEntry4row1(
    QSSGRenderInstanceTableEntry *self) {
  return &self->row1;
}

//  writes the data member QVector4D QSSGRenderInstanceTableEntry::row1
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderInstanceTableEntry4row1(
    QSSGRenderInstanceTableEntry *self,
    const QVector4D *value) {
  self->row1 = *value;
}

//  reads the data member QVector4D QSSGRenderInstanceTableEntry::row2
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QSSGRenderInstanceTableEntry4row2(
    QSSGRenderInstanceTableEntry *self) {
  return &self->row2;
}

//  writes the data member QVector4D QSSGRenderInstanceTableEntry::row2
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderInstanceTableEntry4row2(
    QSSGRenderInstanceTableEntry *self,
    const QVector4D *value) {
  self->row2 = *value;
}

//  reads the data member QVector4D QSSGRenderInstanceTableEntry::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QSSGRenderInstanceTableEntry5color(
    QSSGRenderInstanceTableEntry *self) {
  return &self->color;
}

//  writes the data member QVector4D QSSGRenderInstanceTableEntry::color
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderInstanceTableEntry5color(
    QSSGRenderInstanceTableEntry *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member QVector4D
//      QSSGRenderInstanceTableEntry::instanceData
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QSSGRenderInstanceTableEntry12instanceData(
    QSSGRenderInstanceTableEntry *self) {
  return &self->instanceData;
}

//  writes the data member QVector4D
//      QSSGRenderInstanceTableEntry::instanceData
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderInstanceTableEntry12instanceData(
    QSSGRenderInstanceTableEntry *self,
    const QVector4D *value) {
  self->instanceData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderInstanceTableEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderInstanceTableEntry() {
  return new QMetaType(QMetaType::fromType<QSSGRenderInstanceTableEntry>());
}
