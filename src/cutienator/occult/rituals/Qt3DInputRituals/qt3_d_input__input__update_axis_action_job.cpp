//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/updateaxisactionjob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class (Q_AUTOTEST_EXPORT is empty outside Qt's
//  own tests): only its inline and virtual functions are called, through the
//  object. Not written: the constructor (declared, not inline) and the
//  private functions.
//  'run' is 'final' in the class, which would make the compiler call Qt's
//  unexported function directly: its ritual takes 'self' as the
//  Qt3DCore::QAspectJob that declares it, so the call stays virtual.
#include <Qt3DInput/6.12.0/Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/6.12.0/Qt3DInput/private/updateaxisactionjob_p.h>

//  void Qt3DInput::Input::UpdateAxisActionJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input19UpdateAxisActionJob3runEv(
    Qt3DCore::QAspectJob *self) {
  self->run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const qint64
//      Qt3DInput::Input::UpdateAxisActionJob::m_currentTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_9Qt3DInput5Input19UpdateAxisActionJob13m_currentTime(
    Qt3DInput::Input::UpdateAxisActionJob *self) {
  return self->m_currentTime;
}

//  reads the data member InputHandler *
//      Qt3DInput::Input::UpdateAxisActionJob::m_handler
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::InputHandler *ritual_get_9Qt3DInput5Input19UpdateAxisActionJob9m_handler(
    Qt3DInput::Input::UpdateAxisActionJob *self) {
  return self->m_handler;
}

//  writes the data member InputHandler *
//      Qt3DInput::Input::UpdateAxisActionJob::m_handler
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input19UpdateAxisActionJob9m_handler(
    Qt3DInput::Input::UpdateAxisActionJob *self,
    Qt3DInput::Input::InputHandler *value) {
  self->m_handler = value;
}
