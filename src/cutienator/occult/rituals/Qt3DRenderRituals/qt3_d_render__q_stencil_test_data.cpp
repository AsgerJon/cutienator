//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltest_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qstenciltest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QStencilTestData::~QStencilTestData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QStencilTestDataD1Ev(
    Qt3DRender::QStencilTestData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qstenciltestarguments_p.h>

//  Qt3DRender::QStencilTestData::QStencilTestData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestData *ritual_ZN10Qt3DRender16QStencilTestDataC1Ev() {
  return new Qt3DRender::QStencilTestData();
}

//  Qt3DRender::QStencilTestData::QStencilTestData(const
//      Qt3DRender::QStencilTestData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestData *ritual_ZN10Qt3DRender16QStencilTestDataC1ERKS0_(
    const Qt3DRender::QStencilTestData *other) {
  return new Qt3DRender::QStencilTestData(*other);
}

//  reads the data member QStencilTestArgumentsData
//      Qt3DRender::QStencilTestData::front
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArgumentsData *ritual_get_10Qt3DRender16QStencilTestData5front(
    Qt3DRender::QStencilTestData *self) {
  return &self->front;
}

//  writes the data member QStencilTestArgumentsData
//      Qt3DRender::QStencilTestData::front
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender16QStencilTestData5front(
    Qt3DRender::QStencilTestData *self,
    const Qt3DRender::QStencilTestArgumentsData *value) {
  self->front = *value;
}

//  reads the data member QStencilTestArgumentsData
//      Qt3DRender::QStencilTestData::back
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArgumentsData *ritual_get_10Qt3DRender16QStencilTestData4back(
    Qt3DRender::QStencilTestData *self) {
  return &self->back;
}

//  writes the data member QStencilTestArgumentsData
//      Qt3DRender::QStencilTestData::back
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender16QStencilTestData4back(
    Qt3DRender::QStencilTestData *self,
    const Qt3DRender::QStencilTestArgumentsData *value) {
  self->back = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QStencilTestData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QStencilTestData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QStencilTestData>());
}
