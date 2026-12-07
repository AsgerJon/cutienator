//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/qabstractcameracontroller.h, Qt 6.12.0. Changes made here are
//  lost.
#include <Qt3DExtras/qabstractcameracontroller.h>

//  Qt3DExtras::QAbstractCameraController::InputState::~InputState()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras25QAbstractCameraController10InputStateD1Ev(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DExtras::QAbstractCameraController::InputState::InputState()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QAbstractCameraController::InputState *ritual_ZN10Qt3DExtras25QAbstractCameraController10InputStateC1Ev() {
  return new Qt3DExtras::QAbstractCameraController::InputState();
}

//  Qt3DExtras::QAbstractCameraController::InputState::InputState(const
//      Qt3DExtras::QAbstractCameraController::InputState &other)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QAbstractCameraController::InputState *ritual_ZN10Qt3DExtras25QAbstractCameraController10InputStateC1ERKS1_(
    const Qt3DExtras::QAbstractCameraController::InputState *other) {
  return new Qt3DExtras::QAbstractCameraController::InputState(*other);
}

//  reads the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::rxAxisValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11rxAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->rxAxisValue;
}

//  writes the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::rxAxisValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11rxAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    float value) {
  self->rxAxisValue = value;
}

//  reads the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::ryAxisValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11ryAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->ryAxisValue;
}

//  writes the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::ryAxisValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11ryAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    float value) {
  self->ryAxisValue = value;
}

//  reads the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::txAxisValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11txAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->txAxisValue;
}

//  writes the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::txAxisValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11txAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    float value) {
  self->txAxisValue = value;
}

//  reads the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::tyAxisValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11tyAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->tyAxisValue;
}

//  writes the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::tyAxisValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11tyAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    float value) {
  self->tyAxisValue = value;
}

//  reads the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::tzAxisValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11tzAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->tzAxisValue;
}

//  writes the data member float
//      Qt3DExtras::QAbstractCameraController::InputState::tzAxisValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11tzAxisValue(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    float value) {
  self->tzAxisValue = value;
}

//  reads the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::leftMouseButtonAct
//      ive
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras25QAbstractCameraController10InputState21leftMouseButtonActive(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->leftMouseButtonActive;
}

//  writes the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::leftMouseButtonAct
//      ive
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState21leftMouseButtonActive(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    bool value) {
  self->leftMouseButtonActive = value;
}

//  reads the data member bool Qt3DExtras::QAbstractCameraController::InputSt
//      ate::middleMouseButtonActive
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras25QAbstractCameraController10InputState23middleMouseButtonActive(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->middleMouseButtonActive;
}

//  writes the data member bool Qt3DExtras::QAbstractCameraController::InputS
//      tate::middleMouseButtonActive
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState23middleMouseButtonActive(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    bool value) {
  self->middleMouseButtonActive = value;
}

//  reads the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::rightMouseButtonAc
//      tive
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras25QAbstractCameraController10InputState22rightMouseButtonActive(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->rightMouseButtonActive;
}

//  writes the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::rightMouseButtonAc
//      tive
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState22rightMouseButtonActive(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    bool value) {
  self->rightMouseButtonActive = value;
}

//  reads the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::altKeyActive
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras25QAbstractCameraController10InputState12altKeyActive(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->altKeyActive;
}

//  writes the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::altKeyActive
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState12altKeyActive(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    bool value) {
  self->altKeyActive = value;
}

//  reads the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::shiftKeyActive
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras25QAbstractCameraController10InputState14shiftKeyActive(
    Qt3DExtras::QAbstractCameraController::InputState *self) {
  return self->shiftKeyActive;
}

//  writes the data member bool
//      Qt3DExtras::QAbstractCameraController::InputState::shiftKeyActive
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras25QAbstractCameraController10InputState14shiftKeyActive(
    Qt3DExtras::QAbstractCameraController::InputState *self,
    bool value) {
  self->shiftKeyActive = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QAbstractCameraController::InputState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QAbstractCameraController_InputState() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QAbstractCameraController::InputState>());
}
