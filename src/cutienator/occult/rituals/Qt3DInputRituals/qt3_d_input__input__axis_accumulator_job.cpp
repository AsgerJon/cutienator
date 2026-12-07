//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/axisaccumulatorjob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class (Q_AUTOTEST_EXPORT is empty outside Qt's
//  own tests): only its inline and virtual functions are called, through the
//  object. Not written: the constructor (declared, not inline).
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/private/axisaccumulatorjob_p.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/qaxisaccumulator.h>
#include <Qt3DInput/private/qaxisaccumulator_p.h>
#include <Qt3DInput/qaxis.h>
#include <Qt3DInput/private/axisaccumulatorjob_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DInput/qaxisaccumulator.h>
#include <Qt3DInput/private/qaxisaccumulator_p.h>
#include <Qt3DInput/private/axisaccumulator_p.h>
#include <Qt3DInput/private/job_common_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/axisaccumulator_p.h>
#include <Qt3DInput/qaxis.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/qaxisaccumulator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/axisaccumulatorjob.cpp, line 17, as local:axisaccumulatorjob.cpp:AxisAccumulatorJobPrivate
namespace Qt3DInput::Input {
class AxisAccumulatorJobPrivate : public Qt3DCore::QAspectJobPrivate
{
public:
    AxisAccumulatorJobPrivate() { }
    ~AxisAccumulatorJobPrivate() override { }

    void postFrame(Qt3DCore::QAspectManager *manager) override;

    QList<AxisAccumulator *> updates;
};
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axisaccumulatorjob.cpp, line 54, as local:axisaccumulatorjob.cpp:AxisAccumulatorJobPrivate::postFrame
namespace Qt3DInput::Input {
inline void AxisAccumulatorJobPrivate::postFrame(Qt3DCore::QAspectManager *manager)
{
    for (auto backend: std::as_const(updates)) {
        QAxisAccumulator *node = qobject_cast<QAxisAccumulator *>(manager->lookupNode(backend->peerId()));
        if (!node)
            continue;

        QAxisAccumulatorPrivate *dnode = static_cast<QAxisAccumulatorPrivate *>(QAxisAccumulatorPrivate::get(node));
        dnode->setValue(backend->value());
        dnode->setVelocity(backend->velocity());
    }
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/frontend/qaxisaccumulator.cpp, line 91, as _ZN9Qt3DInput23QAxisAccumulatorPrivate11setVelocityEf
namespace Qt3DInput {
inline void QAxisAccumulatorPrivate::setVelocity(float velocity)
{
    if (velocity != m_velocity) {
        Q_Q(QAxisAccumulator);
        m_velocity = velocity;
        const bool wasBlocked = q->blockNotifications(true);
        emit q->velocityChanged(m_velocity);
        q->blockNotifications(wasBlocked);
    }
}
}  // namespace Qt3DInput

//  from ../qt3d/src/input/frontend/qaxisaccumulator.cpp, line 79, as _ZN9Qt3DInput23QAxisAccumulatorPrivate8setValueEf
namespace Qt3DInput {
inline void QAxisAccumulatorPrivate::setValue(float value)
{
    if (value != m_value) {
        Q_Q(QAxisAccumulator);
        m_value = value;
        const bool wasBlocked = q->blockNotifications(true);
        emit q->valueChanged(m_value);
        q->blockNotifications(wasBlocked);
    }
}
}  // namespace Qt3DInput

//  from ../qt3d/src/input/backend/axisaccumulatorjob.cpp, line 38, as _ZN9Qt3DInput5Input18AxisAccumulatorJob3runEv
namespace Qt3DInput::Input {
inline void AxisAccumulatorJob::run()
{
    Q_D(AxisAccumulatorJob);
    // Iterate over the accumulators and ask each to step the integrations
    const auto activeHandles = m_axisAccumulatorManager->activeHandles();
    d->updates.reserve(activeHandles.size());

    for (const auto &accumulatorHandle : activeHandles) {
        AxisAccumulator *accumulator = m_axisAccumulatorManager->data(accumulatorHandle);
        if (accumulator->isEnabled()) {
            accumulator->stepIntegration(m_axisManager, m_dt);
            d->updates.push_back(accumulator);
        }
    }
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axisaccumulator.cpp, line 63, as _ZN9Qt3DInput5Input15AxisAccumulator15stepIntegrationEPNS0_11AxisManagerEf
namespace Qt3DInput::Input {
inline void AxisAccumulator::stepIntegration(AxisManager *axisManager, float dt)
{
    Axis *sourceAxis = axisManager->lookupResource(m_sourceAxisId);
    if (!sourceAxis)
        return;

    const float axisValue = sourceAxis->axisValue();
    float newVelocity = 0.0f;
    float newValue = 0.0f;
    switch (m_sourceAxisType) {
    case QAxisAccumulator::Velocity:
        newVelocity = axisValue * m_scale;
        newValue = m_value + newVelocity * dt;
        break;

    case QAxisAccumulator::Acceleration:
        newVelocity = m_velocity + axisValue * m_scale * dt;
        newValue = m_value + newVelocity * dt;
        break;
    }
    setVelocity(newVelocity);
    setValue(newValue);
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axisaccumulator.cpp, line 40, as _ZN9Qt3DInput5Input15AxisAccumulator11setVelocityEf
namespace Qt3DInput::Input {
inline void AxisAccumulator::setVelocity(float velocity)
{
    if (isEnabled() && velocity != m_velocity)
        m_velocity = velocity;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axisaccumulator.cpp, line 34, as _ZN9Qt3DInput5Input15AxisAccumulator8setValueEf
namespace Qt3DInput::Input {
inline void AxisAccumulator::setValue(float value)
{
    if (isEnabled() && value != m_value)
        m_value = value;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axisaccumulatorjob.cpp, line 28, as _ZN9Qt3DInput5Input18AxisAccumulatorJobC1EPNS0_22AxisAccumulatorManagerEPNS0_11AxisManagerE
namespace Qt3DInput::Input {
inline AxisAccumulatorJob::AxisAccumulatorJob(AxisAccumulatorManager *axisAccumulatormanager,
                                       AxisManager *axisManager)
    : Qt3DCore::QAspectJob(*new AxisAccumulatorJobPrivate)
    , m_axisAccumulatorManager(axisAccumulatormanager)
    , m_axisManager(axisManager)
    , m_dt(0.0f)
{
    SET_JOB_RUN_STAT_TYPE(this, JobTypes::AxisAccumulatorIntegration, 0)
}
}  // namespace Qt3DInput::Input

//  -----------------------------------------------------------------------

//  Qt3DInput::Input::AxisAccumulatorJob::AxisAccumulatorJob(AxisAccumulatorM
//      anager *axisAccumulatormanager, AxisManager *axisManager)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisAccumulatorJob *ritual_ZN9Qt3DInput5Input18AxisAccumulatorJobC1EPNS0_22AxisAccumulatorManagerEPNS0_11AxisManagerE(
    Qt3DInput::Input::AxisAccumulatorManager *axisAccumulatormanager,
    Qt3DInput::Input::AxisManager *axisManager) {
  return new Qt3DInput::Input::AxisAccumulatorJob(
      axisAccumulatormanager,
      axisManager);
}

//  void Qt3DInput::Input::AxisAccumulatorJob::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput5Input18AxisAccumulatorJob3runEv(
    Qt3DInput::Input::AxisAccumulatorJob *self) {
  self->Qt3DInput::Input::AxisAccumulatorJob::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::AxisAccumulatorJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_AxisAccumulatorJob() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::AxisAccumulatorJob>());
}
