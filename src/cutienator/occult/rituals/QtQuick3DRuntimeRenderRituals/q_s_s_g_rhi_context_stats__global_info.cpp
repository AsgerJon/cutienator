//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContextStats::GlobalInfo::~GlobalInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats10GlobalInfoD1Ev(
    QSSGRhiContextStats::GlobalInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiContextStats::GlobalInfo::GlobalInfo()
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::GlobalInfo *ritual_ZN19QSSGRhiContextStats10GlobalInfoC1Ev() {
  return new QSSGRhiContextStats::GlobalInfo();
}

//  QSSGRhiContextStats::GlobalInfo::GlobalInfo(const
//      QSSGRhiContextStats::GlobalInfo &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::GlobalInfo *ritual_ZN19QSSGRhiContextStats10GlobalInfoC1ERKS0_(
    const QSSGRhiContextStats::GlobalInfo *other) {
  return new QSSGRhiContextStats::GlobalInfo(*other);
}

//  reads the data member quint64
//      QSSGRhiContextStats::GlobalInfo::meshDataSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats10GlobalInfo12meshDataSize(
    QSSGRhiContextStats::GlobalInfo *self) {
  return self->meshDataSize;
}

//  writes the data member quint64
//      QSSGRhiContextStats::GlobalInfo::meshDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats10GlobalInfo12meshDataSize(
    QSSGRhiContextStats::GlobalInfo *self,
    quint64 value) {
  self->meshDataSize = value;
}

//  reads the data member quint64
//      QSSGRhiContextStats::GlobalInfo::imageDataSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QSSGRhiContextStats10GlobalInfo13imageDataSize(
    QSSGRhiContextStats::GlobalInfo *self) {
  return self->imageDataSize;
}

//  writes the data member quint64
//      QSSGRhiContextStats::GlobalInfo::imageDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats10GlobalInfo13imageDataSize(
    QSSGRhiContextStats::GlobalInfo *self,
    quint64 value) {
  self->imageDataSize = value;
}

//  reads the data member qint64
//      QSSGRhiContextStats::GlobalInfo::materialGenerationTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QSSGRhiContextStats10GlobalInfo22materialGenerationTime(
    QSSGRhiContextStats::GlobalInfo *self) {
  return self->materialGenerationTime;
}

//  writes the data member qint64
//      QSSGRhiContextStats::GlobalInfo::materialGenerationTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats10GlobalInfo22materialGenerationTime(
    QSSGRhiContextStats::GlobalInfo *self,
    qint64 value) {
  self->materialGenerationTime = value;
}

//  reads the data member qint64
//      QSSGRhiContextStats::GlobalInfo::effectGenerationTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QSSGRhiContextStats10GlobalInfo20effectGenerationTime(
    QSSGRhiContextStats::GlobalInfo *self) {
  return self->effectGenerationTime;
}

//  writes the data member qint64
//      QSSGRhiContextStats::GlobalInfo::effectGenerationTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats10GlobalInfo20effectGenerationTime(
    QSSGRhiContextStats::GlobalInfo *self,
    qint64 value) {
  self->effectGenerationTime = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextStats::GlobalInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextStats_GlobalInfo() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextStats::GlobalInfo>());
}
