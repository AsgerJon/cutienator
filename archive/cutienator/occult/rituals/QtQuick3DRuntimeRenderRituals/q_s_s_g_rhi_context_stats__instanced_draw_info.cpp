//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContextStats::InstancedDrawInfo::~InstancedDrawInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats17InstancedDrawInfoD1Ev(
    QSSGRhiContextStats::InstancedDrawInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiContextStats::InstancedDrawInfo::InstancedDrawInfo()
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::InstancedDrawInfo *ritual_ZN19QSSGRhiContextStats17InstancedDrawInfoC1Ev() {
  return new QSSGRhiContextStats::InstancedDrawInfo();
}

//  QSSGRhiContextStats::InstancedDrawInfo::InstancedDrawInfo(const
//      QSSGRhiContextStats::InstancedDrawInfo &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::InstancedDrawInfo *ritual_ZN19QSSGRhiContextStats17InstancedDrawInfoC1ERKS0_(
    const QSSGRhiContextStats::InstancedDrawInfo *other) {
  return new QSSGRhiContextStats::InstancedDrawInfo(*other);
}

//  reads the data member quint64
//      QSSGRhiContextStats::InstancedDrawInfo::callCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats17InstancedDrawInfo9callCount(
    QSSGRhiContextStats::InstancedDrawInfo *self) {
  return self->callCount;
}

//  writes the data member quint64
//      QSSGRhiContextStats::InstancedDrawInfo::callCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats17InstancedDrawInfo9callCount(
    QSSGRhiContextStats::InstancedDrawInfo *self,
    quint64 value) {
  self->callCount = value;
}

//  reads the data member quint64
//      QSSGRhiContextStats::InstancedDrawInfo::vertexOrIndexCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats17InstancedDrawInfo18vertexOrIndexCount(
    QSSGRhiContextStats::InstancedDrawInfo *self) {
  return self->vertexOrIndexCount;
}

//  writes the data member quint64
//      QSSGRhiContextStats::InstancedDrawInfo::vertexOrIndexCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats17InstancedDrawInfo18vertexOrIndexCount(
    QSSGRhiContextStats::InstancedDrawInfo *self,
    quint64 value) {
  self->vertexOrIndexCount = value;
}

//  reads the data member quint64
//      QSSGRhiContextStats::InstancedDrawInfo::instanceCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats17InstancedDrawInfo13instanceCount(
    QSSGRhiContextStats::InstancedDrawInfo *self) {
  return self->instanceCount;
}

//  writes the data member quint64
//      QSSGRhiContextStats::InstancedDrawInfo::instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats17InstancedDrawInfo13instanceCount(
    QSSGRhiContextStats::InstancedDrawInfo *self,
    quint64 value) {
  self->instanceCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextStats::InstancedDrawInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextStats_InstancedDrawInfo() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextStats::InstancedDrawInfo>());
}
