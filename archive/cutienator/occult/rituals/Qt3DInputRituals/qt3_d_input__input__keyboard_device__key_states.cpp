//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/keyboarddevice_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/keyboarddevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::Input::KeyboardDevice::KeyStates::KeyStates()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::KeyboardDevice::KeyStates *ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStatesC1Ev() {
  return new Qt3DInput::Input::KeyboardDevice::KeyStates();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DInput::Input::KeyboardDevice::KeyStates::~KeyStates()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStatesD1Ev(
    Qt3DInput::Input::KeyboardDevice::KeyStates *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::KeyboardDevice::KeyStates, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_KeyboardDevice_KeyStates() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::KeyboardDevice::KeyStates>());
}
