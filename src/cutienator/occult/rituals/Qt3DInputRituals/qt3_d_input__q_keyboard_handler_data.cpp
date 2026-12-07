//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qkeyboardhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qkeyboardhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QKeyboardHandlerData::~QKeyboardHandlerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput20QKeyboardHandlerDataD1Ev(
    Qt3DInput::QKeyboardHandlerData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DInput::QKeyboardHandlerData::QKeyboardHandlerData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QKeyboardHandlerData *ritual_ZN9Qt3DInput20QKeyboardHandlerDataC1Ev() {
  return new Qt3DInput::QKeyboardHandlerData();
}

//  Qt3DInput::QKeyboardHandlerData::QKeyboardHandlerData(const
//      Qt3DInput::QKeyboardHandlerData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QKeyboardHandlerData *ritual_ZN9Qt3DInput20QKeyboardHandlerDataC1ERKS0_(
    const Qt3DInput::QKeyboardHandlerData *other) {
  return new Qt3DInput::QKeyboardHandlerData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DInput::QKeyboardHandlerData::keyboardDeviceId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput20QKeyboardHandlerData16keyboardDeviceId(
    Qt3DInput::QKeyboardHandlerData *self) {
  return &self->keyboardDeviceId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DInput::QKeyboardHandlerData::keyboardDeviceId
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QKeyboardHandlerData16keyboardDeviceId(
    Qt3DInput::QKeyboardHandlerData *self,
    const Qt3DCore::QNodeId *value) {
  self->keyboardDeviceId = *value;
}

//  reads the data member bool Qt3DInput::QKeyboardHandlerData::focus
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput20QKeyboardHandlerData5focus(
    Qt3DInput::QKeyboardHandlerData *self) {
  return self->focus;
}

//  writes the data member bool Qt3DInput::QKeyboardHandlerData::focus
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QKeyboardHandlerData5focus(
    Qt3DInput::QKeyboardHandlerData *self,
    bool value) {
  self->focus = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QKeyboardHandlerData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QKeyboardHandlerData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QKeyboardHandlerData>());
}
