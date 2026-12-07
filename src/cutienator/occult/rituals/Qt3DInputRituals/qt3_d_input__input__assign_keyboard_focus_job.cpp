//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/assignkeyboardfocusjob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class (Q_AUTOTEST_EXPORT is empty outside Qt's
//  own tests): only its inline and virtual functions are called, through the
//  object. Not written: the constructor and 'setInputHandler' (declared, not
//  inline).
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/private/assignkeyboardfocusjob_p.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/assignkeyboardfocusjob_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DInput/qkeyboardhandler.h>
#include <Qt3DInput/private/inputhandler_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/job_common_p.h>
#include <Qt3DInput/private/keyboarddevice_p.h>
#include <Qt3DInput/private/keyboardhandler_p.h>
#include <Qt3DInput/private/keyboarddevice_p.h>
#include <Qt3DInput/QKeyEvent>
#include <Qt3DCore/qnode.h>
#include <Qt3DInput/private/inputhandler_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/keyboardhandler_p.h>
#include <Qt3DInput/qkeyboarddevice.h>
#include <Qt3DInput/qkeyboardhandler.h>
#include <QtCore/QVariant>
#include <Qt3DInput/private/inputhandler_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/qkeyboardhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/assignkeyboardfocusjob.cpp, line 18, as local:assignkeyboardfocusjob.cpp:AssignKeyboardFocusJobPrivate
namespace Qt3DInput::Input {
class AssignKeyboardFocusJobPrivate : public Qt3DCore::QAspectJobPrivate
{
public:
    AssignKeyboardFocusJobPrivate() { }
    ~AssignKeyboardFocusJobPrivate() override { }

    void postFrame(Qt3DCore::QAspectManager *manager) override;

    QList<QPair<Qt3DCore::QNodeId, bool>> updates;
};
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/assignkeyboardfocusjob.cpp, line 63, as local:assignkeyboardfocusjob.cpp:AssignKeyboardFocusJobPrivate::postFrame
namespace Qt3DInput::Input {
inline void AssignKeyboardFocusJobPrivate::postFrame(Qt3DCore::QAspectManager *manager)
{
    for (const auto &data: std::as_const(updates)) {
        QKeyboardHandler *node = qobject_cast<QKeyboardHandler *>(manager->lookupNode(data.first));
        if (!node)
            continue;

        const bool b = node->blockNotifications(true);
        node->setFocus(data.second);
        node->blockNotifications(b);
    }

    updates.clear();
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/assignkeyboardfocusjob.cpp, line 42, as _ZN9Qt3DInput5Input22AssignKeyboardFocusJob3runEv
namespace Qt3DInput::Input {
inline void AssignKeyboardFocusJob::run()
{
    Q_D(AssignKeyboardFocusJob);

    KeyboardDevice *keyboardDevice = m_inputHandler->keyboardDeviceManager()->lookupResource(m_keyboardDevice);
    const auto handles = m_inputHandler->keyboardInputManager()->activeHandles();
    d->updates.reserve(handles.size());

    for (const HKeyboardHandler &handle : handles) {
        KeyboardHandler *input = m_inputHandler->keyboardInputManager()->data(handle);
        Q_ASSERT(input);
        if (input->keyboardDevice() == m_keyboardDevice) {
            bool hasFocus = input->peerId() == keyboardDevice->lastKeyboardInputRequester();
            input->setFocus(hasFocus);
            d->updates.push_back({input->peerId(), hasFocus});
            if (hasFocus)
                keyboardDevice->setCurrentFocusItem(input->peerId());
        }
    }
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/keyboarddevice.cpp, line 358, as _ZN9Qt3DInput5Input14KeyboardDevice19setCurrentFocusItemEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline void KeyboardDevice::setCurrentFocusItem(Qt3DCore::QNodeId input)
{
    m_currentFocusItem = input;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/keyboardhandler.cpp, line 41, as _ZN9Qt3DInput5Input15KeyboardHandler8setFocusEb
namespace Qt3DInput::Input {
using namespace Qt3DCore;
inline void KeyboardHandler::setFocus(bool focus)
{
    if (focus != m_focus)
        m_focus = focus;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/keyboardhandler.cpp, line 29, as _ZNK9Qt3DInput5Input15KeyboardHandler14keyboardDeviceEv
namespace Qt3DInput::Input {
using namespace Qt3DCore;
inline Qt3DCore::QNodeId KeyboardHandler::keyboardDevice() const
{
    return m_keyboardDevice;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/assignkeyboardfocusjob.cpp, line 29, as _ZN9Qt3DInput5Input22AssignKeyboardFocusJobC1EN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline AssignKeyboardFocusJob::AssignKeyboardFocusJob(Qt3DCore::QNodeId keyboardDevice)
    : QAspectJob(*new AssignKeyboardFocusJobPrivate())
    , m_inputHandler(nullptr)
    , m_keyboardDevice(keyboardDevice)
{
    SET_JOB_RUN_STAT_TYPE(this, JobTypes::AssignKeyboardFocus, 0)
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/assignkeyboardfocusjob.cpp, line 37, as _ZN9Qt3DInput5Input22AssignKeyboardFocusJob15setInputHandlerEPNS0_12InputHandlerE
namespace Qt3DInput::Input {
inline void AssignKeyboardFocusJob::setInputHandler(InputHandler *handler)
{
    m_inputHandler = handler;
}
}  // namespace Qt3DInput::Input

//  -----------------------------------------------------------------------

//  Qt3DInput::Input::AssignKeyboardFocusJob::AssignKeyboardFocusJob(Qt3DCore
//      ::QNodeId keyboardDevice)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AssignKeyboardFocusJob *ritual_ZN9Qt3DInput5Input22AssignKeyboardFocusJobC1EN8Qt3DCore7QNodeIdE(
    const Qt3DCore::QNodeId *keyboardDevice) {
  return new Qt3DInput::Input::AssignKeyboardFocusJob(*keyboardDevice);
}

//  void
//      Qt3DInput::Input::AssignKeyboardFocusJob::setInputHandler(InputHandle
//      r *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input22AssignKeyboardFocusJob15setInputHandlerEPNS0_12InputHandlerE(
    Qt3DInput::Input::AssignKeyboardFocusJob *self,
    Qt3DInput::Input::InputHandler *handler) {
  self->setInputHandler(handler);
}

//  void Qt3DInput::Input::AssignKeyboardFocusJob::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput5Input22AssignKeyboardFocusJob3runEv(
    Qt3DInput::Input::AssignKeyboardFocusJob *self) {
  self->Qt3DInput::Input::AssignKeyboardFocusJob::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::AssignKeyboardFocusJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_AssignKeyboardFocusJob() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::AssignKeyboardFocusJob>());
}
