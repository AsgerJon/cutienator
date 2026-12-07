//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/inputmanagers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/inputmanagers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/genericdevicebackendnode_p.h>
#include <Qt3DInput/qabstractphysicaldevice.h>
#include <Qt3DInput/private/inputhandler_p.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/qgenericinputdevice_p.h>
#include <Qt3DInput/private/qabstractphysicaldevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/genericdevicebackendnode.cpp, line 24, as _ZN9Qt3DInput5Input24GenericDeviceBackendNodeD1Ev
namespace Qt3DInput::Input {
inline GenericDeviceBackendNode::~GenericDeviceBackendNode()
{
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/genericdevicebackendnode.cpp, line 28, as _ZN9Qt3DInput5Input24GenericDeviceBackendNode16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DInput::Input {
inline void GenericDeviceBackendNode::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    QAbstractPhysicalDeviceBackendNode::syncFromFrontEnd(frontEnd, firstTime);
    const Qt3DInput::QGenericInputDevice *node = qobject_cast<const Qt3DInput::QGenericInputDevice *>(frontEnd);
    if (!node)
        return;

    auto *d = static_cast<Qt3DInput::QAbstractPhysicalDevicePrivate *>( Qt3DCore::QNodePrivate::get(const_cast<Qt3DCore::QNode *>(frontEnd)) );

    {
        const QMutexLocker lock(&m_mutex);
        for (const auto &val: std::as_const(d->m_pendingAxisEvents))
            m_axesValues[val.first] = val.second;
        for (const auto &val: std::as_const(d->m_pendingButtonsEvents))
            m_buttonsValues[val.first] = val.second;

        d->m_pendingAxisEvents.clear();
        d->m_pendingButtonsEvents.clear();
    }
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/genericdevicebackendnode.cpp, line 49, as _ZN9Qt3DInput5Input24GenericDeviceBackendNode7cleanupEv
namespace Qt3DInput::Input {
inline void GenericDeviceBackendNode::cleanup()
{
    const QMutexLocker lock(&m_mutex);
    m_axesValues.clear();
    m_buttonsValues.clear();
    QAbstractPhysicalDeviceBackendNode::cleanup();
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/genericdevicebackendnode.cpp, line 63, as _ZNK9Qt3DInput5Input24GenericDeviceBackendNode15isButtonPressedEi
namespace Qt3DInput::Input {
inline bool GenericDeviceBackendNode::isButtonPressed(int buttonIdentifier) const
{
    const QMutexLocker lock(&m_mutex);
    return m_buttonsValues[buttonIdentifier];
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/genericdevicebackendnode.cpp, line 57, as _ZNK9Qt3DInput5Input24GenericDeviceBackendNode9axisValueEi
namespace Qt3DInput::Input {
inline float GenericDeviceBackendNode::axisValue(int axisIdentifier) const
{
    const QMutexLocker lock(&m_mutex);
    return m_axesValues[axisIdentifier];
}
}  // namespace Qt3DInput::Input
//  -----------------------------------------------------------------------

//  Qt3DInput::Input::GenericDeviceBackendNodeManager::GenericDeviceBackendNo
//      deManager()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::GenericDeviceBackendNodeManager *ritual_ZN9Qt3DInput5Input31GenericDeviceBackendNodeManagerC1Ev() {
  return new Qt3DInput::Input::GenericDeviceBackendNodeManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::GenericDeviceBackendNodeManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_GenericDeviceBackendNodeManager() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::GenericDeviceBackendNodeManager>());
}
