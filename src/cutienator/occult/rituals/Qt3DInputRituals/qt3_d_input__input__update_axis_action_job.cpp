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
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/private/updateaxisactionjob_p.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/axis_p.h>
#include <Qt3DInput/qaxis.h>
#include <Qt3DInput/qabstractaxisinput.h>
#include <Qt3DInput/private/qaxis_p.h>
#include <algorithm>
#include <Qt3DInput/private/action_p.h>
#include <Qt3DInput/qaction.h>
#include <Qt3DInput/qabstractactioninput.h>
#include <Qt3DInput/private/qaction_p.h>
#include <Qt3DInput/private/inputhandler_p.h>
#include <Qt3DCore/private/qscene_p.h>
#include <Qt3DInput/qmousehandler.h>
#include <Qt3DInput/qkeyboardhandler.h>
#include <Qt3DInput/private/assignkeyboardfocusjob_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/inputsettings_p.h>
#include <Qt3DInput/private/qinputdeviceintegration_p.h>
#include <Qt3DInput/private/qmousehandler_p.h>
#include <Qt3DInput/private/qkeyboardhandler_p.h>
#include <Qt3DCore/private/qeventfilterservice_p.h>
#include <Qt3DInput/private/updateaxisactionjob_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DInput/qaction.h>
#include <Qt3DInput/qaxis.h>
#include <Qt3DInput/private/qaction_p.h>
#include <Qt3DInput/private/qaxis_p.h>
#include <Qt3DInput/private/inputhandler_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/job_common_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 20, as local:updateaxisactionjob.cpp:UpdateAxisActionJobPrivate
namespace Qt3DInput::Input {
class UpdateAxisActionJobPrivate : public Qt3DCore::QAspectJobPrivate
{
public:
    UpdateAxisActionJobPrivate() { }
    ~UpdateAxisActionJobPrivate() override { }

    void postFrame(Qt3DCore::QAspectManager *manager) override;

    QList<QPair<Qt3DCore::QNodeId, bool>> m_triggeredActions;
    QList<QPair<Qt3DCore::QNodeId, float>> m_triggeredAxis;
};
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 119, as local:updateaxisactionjob.cpp:UpdateAxisActionJobPrivate::postFrame
namespace Qt3DInput::Input {
inline void UpdateAxisActionJobPrivate::postFrame(Qt3DCore::QAspectManager *manager)
{
    for (const auto &data: std::as_const(m_triggeredActions)) {
        Qt3DInput::QAction *action = qobject_cast<Qt3DInput::QAction *>(manager->lookupNode(data.first));
        if (!action)
            continue;

        Qt3DInput::QActionPrivate *daction = static_cast<Qt3DInput::QActionPrivate *>(Qt3DCore::QNodePrivate::get(action));
        daction->setActive(data.second);
    }

    for (const auto &data: std::as_const(m_triggeredAxis)) {
        Qt3DInput::QAxis *axis = qobject_cast<Qt3DInput::QAxis *>(manager->lookupNode(data.first));
        if (!axis)
            continue;

        Qt3DInput::QAxisPrivate *daxis = static_cast<Qt3DInput::QAxisPrivate *>(Qt3DCore::QNodePrivate::get(axis));
        daxis->setValue(data.second);
    }

    m_triggeredActions.clear();
    m_triggeredAxis.clear();
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axis.cpp, line 31, as _ZN9Qt3DInput5Input4Axis12setAxisValueEf
namespace Qt3DInput::Input {
inline void Axis::setAxisValue(float axisValue)
{
    if (isEnabled() && (!qFuzzyCompare(axisValue, m_axisValue)))
        m_axisValue = axisValue;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/action.cpp, line 30, as _ZN9Qt3DInput5Input6Action18setActionTriggeredEb
namespace Qt3DInput::Input {
inline void Action::setActionTriggered(bool actionTriggered)
{
    if (isEnabled() && (actionTriggered != m_actionTriggered))
        m_actionTriggered = actionTriggered;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/inputhandler.cpp, line 231, as _ZNK9Qt3DInput5Input12InputHandler17lookupActionInputEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
using namespace Qt3DCore;
inline AbstractActionInput *InputHandler::lookupActionInput(Qt3DCore::QNodeId id) const
{
    AbstractActionInput *input = nullptr;
    if ((input = actionInputManager()->lookupResource(id)) != nullptr)
        return input;
    if ((input = inputSequenceManager()->lookupResource(id)) != nullptr)
        return input;
    return inputChordManager()->lookupResource(id); // nullptr if not found
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 32, as _ZN9Qt3DInput5Input19UpdateAxisActionJobC1ExPNS0_12InputHandlerEN8Qt3DCore7QHandleINS0_13LogicalDeviceEEE
namespace Qt3DInput::Input {
inline UpdateAxisActionJob::UpdateAxisActionJob(qint64 currentTime, InputHandler *handler, HLogicalDevice handle)
    : Qt3DCore::QAspectJob(*new UpdateAxisActionJobPrivate())
    , m_currentTime(currentTime)
    , m_handler(handler)
    , m_handle(handle)
{
    SET_JOB_RUN_STAT_TYPE(this, JobTypes::UpdateAxisAction, 0)
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 41, as _ZN9Qt3DInput5Input19UpdateAxisActionJob3runEv
namespace Qt3DInput::Input {
inline void UpdateAxisActionJob::run()
{
    // Note: we assume axis/action are not really shared:
    // there's no benefit in sharing those when it comes to computing
    LogicalDevice *device = m_handler->logicalDeviceManager()->data(m_handle);

    if (!device->isEnabled())
        return;

    updateAction(device);
    updateAxis(device);
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 54, as _ZN9Qt3DInput5Input19UpdateAxisActionJob12updateActionEPNS0_13LogicalDeviceE
namespace Qt3DInput::Input {
inline void UpdateAxisActionJob::updateAction(LogicalDevice *device)
{
    Q_D(UpdateAxisActionJob);
    const auto actionIds = device->actions();
    d->m_triggeredActions.reserve(actionIds.size());

    for (const Qt3DCore::QNodeId &actionId : actionIds) {
        bool actionTriggered = false;
        Action *action = m_handler->actionManager()->lookupResource(actionId);

        const auto actionInputIds = action->inputs();
        for (const Qt3DCore::QNodeId &actionInputId : actionInputIds)
            actionTriggered |= processActionInput(actionInputId);

        if (action->isEnabled() && (action->actionTriggered() != actionTriggered)) {
            action->setActionTriggered(actionTriggered);
            d->m_triggeredActions.push_back({actionId, actionTriggered});
        }
    }
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 75, as _ZN9Qt3DInput5Input19UpdateAxisActionJob18processActionInputEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline bool UpdateAxisActionJob::processActionInput(const Qt3DCore::QNodeId actionInputId)
{
    AbstractActionInput *actionInput = m_handler->lookupActionInput(actionInputId);
    Q_ASSERT(actionInput);
    return actionInput->process(m_handler, m_currentTime);
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 82, as _ZN9Qt3DInput5Input19UpdateAxisActionJob10updateAxisEPNS0_13LogicalDeviceE
namespace Qt3DInput::Input {
inline void UpdateAxisActionJob::updateAxis(LogicalDevice *device)
{
    Q_D(UpdateAxisActionJob);
    const auto axisIds = device->axes();
    d->m_triggeredAxis.reserve(axisIds.size());

    for (const Qt3DCore::QNodeId &axisId : axisIds) {
        Axis *axis = m_handler->axisManager()->lookupResource(axisId);
        float axisValue = 0.0f;

        const auto axisInputIds = axis->inputs();
        for (const Qt3DCore::QNodeId &axisInputId : axisInputIds)
            axisValue += processAxisInput(axisInputId);

        // Clamp the axisValue -1/1
        axisValue = qMin(1.0f, qMax(axisValue, -1.0f));

        if (axis->isEnabled() && !qFuzzyCompare(axisValue, axis->axisValue())) {
            axis->setAxisValue(axisValue);
            d->m_triggeredAxis.push_back({axisId, axisValue});
        }
    }
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/updateaxisactionjob.cpp, line 106, as _ZN9Qt3DInput5Input19UpdateAxisActionJob16processAxisInputEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline float UpdateAxisActionJob::processAxisInput(const Qt3DCore::QNodeId axisInputId)
{
    AnalogAxisInput *analogInput = m_handler->analogAxisInputManager()->lookupResource(axisInputId);
    if (analogInput)
        return analogInput->process(m_handler, m_currentTime);

    ButtonAxisInput *buttonInput = m_handler->buttonAxisInputManager()->lookupResource(axisInputId);
    if (buttonInput)
        return buttonInput->process(m_handler, m_currentTime);

    Q_UNREACHABLE_RETURN(0.0f);
}
}  // namespace Qt3DInput::Input

//  -----------------------------------------------------------------------

//  bool Qt3DInput::Input::UpdateAxisActionJob::processActionInput(const
//      Qt3DCore::QNodeId actionInputId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9Qt3DInput5Input19UpdateAxisActionJob18processActionInputEN8Qt3DCore7QNodeIdE(
    Qt3DInput::Input::UpdateAxisActionJob *self,
    const Qt3DCore::QNodeId *actionInputId) {
  return self->processActionInput(*actionInputId);
}

//  float Qt3DInput::Input::UpdateAxisActionJob::processAxisInput(const
//      Qt3DCore::QNodeId axisInputId)
extern "C" Q_DECL_EXPORT
float ritual_ZN9Qt3DInput5Input19UpdateAxisActionJob16processAxisInputEN8Qt3DCore7QNodeIdE(
    Qt3DInput::Input::UpdateAxisActionJob *self,
    const Qt3DCore::QNodeId *axisInputId) {
  return self->processAxisInput(*axisInputId);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DInput::Input::UpdateAxisActionJob::updateAction(LogicalDevice
//      *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input19UpdateAxisActionJob12updateActionEPNS0_13LogicalDeviceE(
    Qt3DInput::Input::UpdateAxisActionJob *self,
    Qt3DInput::Input::LogicalDevice *device) {
  self->updateAction(device);
}

//  void Qt3DInput::Input::UpdateAxisActionJob::updateAxis(LogicalDevice
//      *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input19UpdateAxisActionJob10updateAxisEPNS0_13LogicalDeviceE(
    Qt3DInput::Input::UpdateAxisActionJob *self,
    Qt3DInput::Input::LogicalDevice *device) {
  self->updateAxis(device);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::UpdateAxisActionJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_UpdateAxisActionJob() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::UpdateAxisActionJob>());
}
