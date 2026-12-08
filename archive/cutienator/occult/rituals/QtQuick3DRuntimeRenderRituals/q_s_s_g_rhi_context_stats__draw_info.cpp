//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContextStats::DrawInfo::~DrawInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats8DrawInfoD1Ev(
    QSSGRhiContextStats::DrawInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiContextStats::DrawInfo::DrawInfo()
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::DrawInfo *ritual_ZN19QSSGRhiContextStats8DrawInfoC1Ev() {
  return new QSSGRhiContextStats::DrawInfo();
}

//  QSSGRhiContextStats::DrawInfo::DrawInfo(const
//      QSSGRhiContextStats::DrawInfo &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::DrawInfo *ritual_ZN19QSSGRhiContextStats8DrawInfoC1ERKS0_(
    const QSSGRhiContextStats::DrawInfo *other) {
  return new QSSGRhiContextStats::DrawInfo(*other);
}

//  reads the data member quint64 QSSGRhiContextStats::DrawInfo::callCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats8DrawInfo9callCount(
    QSSGRhiContextStats::DrawInfo *self) {
  return self->callCount;
}

//  writes the data member quint64 QSSGRhiContextStats::DrawInfo::callCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats8DrawInfo9callCount(
    QSSGRhiContextStats::DrawInfo *self,
    quint64 value) {
  self->callCount = value;
}

//  reads the data member quint64
//      QSSGRhiContextStats::DrawInfo::vertexOrIndexCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats8DrawInfo18vertexOrIndexCount(
    QSSGRhiContextStats::DrawInfo *self) {
  return self->vertexOrIndexCount;
}

//  writes the data member quint64
//      QSSGRhiContextStats::DrawInfo::vertexOrIndexCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats8DrawInfo18vertexOrIndexCount(
    QSSGRhiContextStats::DrawInfo *self,
    quint64 value) {
  self->vertexOrIndexCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextStats::DrawInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextStats_DrawInfo() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextStats::DrawInfo>());
}
