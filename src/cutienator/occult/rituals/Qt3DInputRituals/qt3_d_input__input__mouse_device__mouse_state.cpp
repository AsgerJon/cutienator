//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/mousedevice_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/mousedevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::Input::MouseDevice::MouseState::MouseState()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::MouseDevice::MouseState *ritual_ZN9Qt3DInput5Input11MouseDevice10MouseStateC1Ev() {
  return new Qt3DInput::Input::MouseDevice::MouseState();
}

//  Qt3DInput::Input::MouseDevice::MouseState::~MouseState()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input11MouseDevice10MouseStateD1Ev(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::Input::MouseDevice::MouseState::MouseState(const
//      Qt3DInput::Input::MouseDevice::MouseState &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::MouseDevice::MouseState *ritual_ZN9Qt3DInput5Input11MouseDevice10MouseStateC1ERKS2_(
    const Qt3DInput::Input::MouseDevice::MouseState *other) {
  return new Qt3DInput::Input::MouseDevice::MouseState(*other);
}

//  reads the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::xAxis
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input11MouseDevice10MouseState5xAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->xAxis;
}

//  writes the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::xAxis
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState5xAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    float value) {
  self->xAxis = value;
}

//  reads the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::yAxis
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input11MouseDevice10MouseState5yAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->yAxis;
}

//  writes the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::yAxis
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState5yAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    float value) {
  self->yAxis = value;
}

//  reads the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::wXAxis
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input11MouseDevice10MouseState6wXAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->wXAxis;
}

//  writes the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::wXAxis
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState6wXAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    float value) {
  self->wXAxis = value;
}

//  reads the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::wYAxis
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input11MouseDevice10MouseState6wYAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->wYAxis;
}

//  writes the data member float
//      Qt3DInput::Input::MouseDevice::MouseState::wYAxis
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState6wYAxis(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    float value) {
  self->wYAxis = value;
}

//  reads the data member bool
//      Qt3DInput::Input::MouseDevice::MouseState::leftPressed
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput5Input11MouseDevice10MouseState11leftPressed(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->leftPressed;
}

//  writes the data member bool
//      Qt3DInput::Input::MouseDevice::MouseState::leftPressed
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState11leftPressed(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    bool value) {
  self->leftPressed = value;
}

//  reads the data member bool
//      Qt3DInput::Input::MouseDevice::MouseState::rightPressed
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput5Input11MouseDevice10MouseState12rightPressed(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->rightPressed;
}

//  writes the data member bool
//      Qt3DInput::Input::MouseDevice::MouseState::rightPressed
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState12rightPressed(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    bool value) {
  self->rightPressed = value;
}

//  reads the data member bool
//      Qt3DInput::Input::MouseDevice::MouseState::centerPressed
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput5Input11MouseDevice10MouseState13centerPressed(
    Qt3DInput::Input::MouseDevice::MouseState *self) {
  return self->centerPressed;
}

//  writes the data member bool
//      Qt3DInput::Input::MouseDevice::MouseState::centerPressed
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11MouseDevice10MouseState13centerPressed(
    Qt3DInput::Input::MouseDevice::MouseState *self,
    bool value) {
  self->centerPressed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::MouseDevice::MouseState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_MouseDevice_MouseState() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::MouseDevice::MouseState>());
}
