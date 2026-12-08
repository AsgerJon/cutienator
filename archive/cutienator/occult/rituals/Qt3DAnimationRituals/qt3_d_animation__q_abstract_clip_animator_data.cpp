//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractclipanimator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qabstractclipanimator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QAbstractClipAnimatorData::~QAbstractClipAnimatorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation25QAbstractClipAnimatorDataD1Ev(
    Qt3DAnimation::QAbstractClipAnimatorData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::QAbstractClipAnimatorData::QAbstractClipAnimatorData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractClipAnimatorData *ritual_ZN13Qt3DAnimation25QAbstractClipAnimatorDataC1Ev() {
  return new Qt3DAnimation::QAbstractClipAnimatorData();
}

//  Qt3DAnimation::QAbstractClipAnimatorData::QAbstractClipAnimatorData(const
//      Qt3DAnimation::QAbstractClipAnimatorData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractClipAnimatorData *ritual_ZN13Qt3DAnimation25QAbstractClipAnimatorDataC1ERKS0_(
    const Qt3DAnimation::QAbstractClipAnimatorData *other) {
  return new Qt3DAnimation::QAbstractClipAnimatorData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAbstractClipAnimatorData::mapperId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData8mapperId(
    Qt3DAnimation::QAbstractClipAnimatorData *self) {
  return &self->mapperId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAbstractClipAnimatorData::mapperId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData8mapperId(
    Qt3DAnimation::QAbstractClipAnimatorData *self,
    const Qt3DCore::QNodeId *value) {
  self->mapperId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAbstractClipAnimatorData::clockId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData7clockId(
    Qt3DAnimation::QAbstractClipAnimatorData *self) {
  return &self->clockId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QAbstractClipAnimatorData::clockId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData7clockId(
    Qt3DAnimation::QAbstractClipAnimatorData *self,
    const Qt3DCore::QNodeId *value) {
  self->clockId = *value;
}

//  reads the data member bool
//      Qt3DAnimation::QAbstractClipAnimatorData::running
extern "C" Q_DECL_EXPORT
bool ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData7running(
    Qt3DAnimation::QAbstractClipAnimatorData *self) {
  return self->running;
}

//  writes the data member bool
//      Qt3DAnimation::QAbstractClipAnimatorData::running
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData7running(
    Qt3DAnimation::QAbstractClipAnimatorData *self,
    bool value) {
  self->running = value;
}

//  reads the data member float
//      Qt3DAnimation::QAbstractClipAnimatorData::normalizedTime
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData14normalizedTime(
    Qt3DAnimation::QAbstractClipAnimatorData *self) {
  return self->normalizedTime;
}

//  writes the data member float
//      Qt3DAnimation::QAbstractClipAnimatorData::normalizedTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData14normalizedTime(
    Qt3DAnimation::QAbstractClipAnimatorData *self,
    float value) {
  self->normalizedTime = value;
}

//  reads the data member int Qt3DAnimation::QAbstractClipAnimatorData::loops
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData5loops(
    Qt3DAnimation::QAbstractClipAnimatorData *self) {
  return self->loops;
}

//  writes the data member int
//      Qt3DAnimation::QAbstractClipAnimatorData::loops
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData5loops(
    Qt3DAnimation::QAbstractClipAnimatorData *self,
    int value) {
  self->loops = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAbstractClipAnimatorData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAbstractClipAnimatorData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAbstractClipAnimatorData>());
}
