//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/assignkeyboardfocusjob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class (Q_AUTOTEST_EXPORT is empty outside Qt's
//  own tests): only its inline and virtual functions are called, through the
//  object. Not written: the constructor and 'setInputHandler' (declared, not
//  inline).
#include <Qt3DInput/6.12.0/Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/6.12.0/Qt3DInput/private/assignkeyboardfocusjob_p.h>

//  void Qt3DInput::Input::AssignKeyboardFocusJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input22AssignKeyboardFocusJob3runEv(
    Qt3DInput::Input::AssignKeyboardFocusJob *self) {
  self->run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member InputHandler *
//      Qt3DInput::Input::AssignKeyboardFocusJob::m_inputHandler
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::InputHandler *ritual_get_9Qt3DInput5Input22AssignKeyboardFocusJob14m_inputHandler(
    Qt3DInput::Input::AssignKeyboardFocusJob *self) {
  return self->m_inputHandler;
}

//  writes the data member InputHandler *
//      Qt3DInput::Input::AssignKeyboardFocusJob::m_inputHandler
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input22AssignKeyboardFocusJob14m_inputHandler(
    Qt3DInput::Input::AssignKeyboardFocusJob *self,
    Qt3DInput::Input::InputHandler *value) {
  self->m_inputHandler = value;
}

//  reads the data member const Qt3DCore::QNodeId
//      Qt3DInput::Input::AssignKeyboardFocusJob::m_keyboardDevice
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput5Input22AssignKeyboardFocusJob16m_keyboardDevice(
    Qt3DInput::Input::AssignKeyboardFocusJob *self) {
  return new Qt3DCore::QNodeId(self->m_keyboardDevice);
}
