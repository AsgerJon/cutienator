//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcomputecommand_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcomputecommand_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QComputeCommandData::~QComputeCommandData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QComputeCommandDataD1Ev(
    Qt3DRender::QComputeCommandData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QComputeCommandData::QComputeCommandData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QComputeCommandData *ritual_ZN10Qt3DRender19QComputeCommandDataC1Ev() {
  return new Qt3DRender::QComputeCommandData();
}

//  Qt3DRender::QComputeCommandData::QComputeCommandData(const
//      Qt3DRender::QComputeCommandData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QComputeCommandData *ritual_ZN10Qt3DRender19QComputeCommandDataC1ERKS0_(
    const Qt3DRender::QComputeCommandData *other) {
  return new Qt3DRender::QComputeCommandData(*other);
}

//  reads the data member int Qt3DRender::QComputeCommandData::workGroupX
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender19QComputeCommandData10workGroupX(
    Qt3DRender::QComputeCommandData *self) {
  return self->workGroupX;
}

//  writes the data member int Qt3DRender::QComputeCommandData::workGroupX
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QComputeCommandData10workGroupX(
    Qt3DRender::QComputeCommandData *self,
    int value) {
  self->workGroupX = value;
}

//  reads the data member int Qt3DRender::QComputeCommandData::workGroupY
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender19QComputeCommandData10workGroupY(
    Qt3DRender::QComputeCommandData *self) {
  return self->workGroupY;
}

//  writes the data member int Qt3DRender::QComputeCommandData::workGroupY
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QComputeCommandData10workGroupY(
    Qt3DRender::QComputeCommandData *self,
    int value) {
  self->workGroupY = value;
}

//  reads the data member int Qt3DRender::QComputeCommandData::workGroupZ
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender19QComputeCommandData10workGroupZ(
    Qt3DRender::QComputeCommandData *self) {
  return self->workGroupZ;
}

//  writes the data member int Qt3DRender::QComputeCommandData::workGroupZ
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QComputeCommandData10workGroupZ(
    Qt3DRender::QComputeCommandData *self,
    int value) {
  self->workGroupZ = value;
}

//  reads the data member QComputeCommand::RunType
//      Qt3DRender::QComputeCommandData::runType
extern "C" Q_DECL_EXPORT
Qt3DRender::QComputeCommand::RunType ritual_get_10Qt3DRender19QComputeCommandData7runType(
    Qt3DRender::QComputeCommandData *self) {
  return self->runType;
}

//  writes the data member QComputeCommand::RunType
//      Qt3DRender::QComputeCommandData::runType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QComputeCommandData7runType(
    Qt3DRender::QComputeCommandData *self,
    Qt3DRender::QComputeCommand::RunType value) {
  self->runType = value;
}

//  reads the data member int Qt3DRender::QComputeCommandData::frameCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender19QComputeCommandData10frameCount(
    Qt3DRender::QComputeCommandData *self) {
  return self->frameCount;
}

//  writes the data member int Qt3DRender::QComputeCommandData::frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QComputeCommandData10frameCount(
    Qt3DRender::QComputeCommandData *self,
    int value) {
  self->frameCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QComputeCommandData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QComputeCommandData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QComputeCommandData>());
}
