//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/axisaccumulatorjob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class (Q_AUTOTEST_EXPORT is empty outside Qt's
//  own tests): only its inline and virtual functions are called, through the
//  object. Not written: the constructor (declared, not inline).
#include <Qt3DInput/6.12.0/Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/6.12.0/Qt3DInput/private/axisaccumulatorjob_p.h>

//  void Qt3DInput::Input::AxisAccumulatorJob::setDeltaTime(float dt)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input18AxisAccumulatorJob12setDeltaTimeEf(
    Qt3DInput::Input::AxisAccumulatorJob *self,
    float dt) {
  self->setDeltaTime(dt);
}

//  void Qt3DInput::Input::AxisAccumulatorJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input18AxisAccumulatorJob3runEv(
    Qt3DInput::Input::AxisAccumulatorJob *self) {
  self->run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member AxisAccumulatorManager *
//      Qt3DInput::Input::AxisAccumulatorJob::m_axisAccumulatorManager
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisAccumulatorManager *ritual_get_9Qt3DInput5Input18AxisAccumulatorJob24m_axisAccumulatorManager(
    Qt3DInput::Input::AxisAccumulatorJob *self) {
  return self->m_axisAccumulatorManager;
}

//  writes the data member AxisAccumulatorManager *
//      Qt3DInput::Input::AxisAccumulatorJob::m_axisAccumulatorManager
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input18AxisAccumulatorJob24m_axisAccumulatorManager(
    Qt3DInput::Input::AxisAccumulatorJob *self,
    Qt3DInput::Input::AxisAccumulatorManager *value) {
  self->m_axisAccumulatorManager = value;
}

//  reads the data member AxisManager *
//      Qt3DInput::Input::AxisAccumulatorJob::m_axisManager
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisManager *ritual_get_9Qt3DInput5Input18AxisAccumulatorJob13m_axisManager(
    Qt3DInput::Input::AxisAccumulatorJob *self) {
  return self->m_axisManager;
}

//  writes the data member AxisManager *
//      Qt3DInput::Input::AxisAccumulatorJob::m_axisManager
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input18AxisAccumulatorJob13m_axisManager(
    Qt3DInput::Input::AxisAccumulatorJob *self,
    Qt3DInput::Input::AxisManager *value) {
  self->m_axisManager = value;
}

//  reads the data member float Qt3DInput::Input::AxisAccumulatorJob::m_dt
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input18AxisAccumulatorJob4m_dt(
    Qt3DInput::Input::AxisAccumulatorJob *self) {
  return self->m_dt;
}

//  writes the data member float Qt3DInput::Input::AxisAccumulatorJob::m_dt
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input18AxisAccumulatorJob4m_dt(
    Qt3DInput::Input::AxisAccumulatorJob *self,
    float value) {
  self->m_dt = value;
}
