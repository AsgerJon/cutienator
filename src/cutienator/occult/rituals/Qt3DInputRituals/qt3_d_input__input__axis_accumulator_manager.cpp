//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/inputmanagers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/inputmanagers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::Input::AxisAccumulatorManager::AxisAccumulatorManager()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisAccumulatorManager *ritual_ZN9Qt3DInput5Input22AxisAccumulatorManagerC1Ev() {
  return new Qt3DInput::Input::AxisAccumulatorManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::AxisAccumulatorManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_AxisAccumulatorManager() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::AxisAccumulatorManager>());
}
