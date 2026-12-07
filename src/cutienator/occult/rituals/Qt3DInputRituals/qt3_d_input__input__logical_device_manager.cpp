//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/inputmanagers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/inputmanagers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/logicaldevice_p.h>
#include <Qt3DInput/qaction.h>
#include <Qt3DInput/qaxis.h>
#include <Qt3DInput/qlogicaldevice.h>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/qlogicaldevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/logicaldevice.cpp, line 31, as _ZN9Qt3DInput5Input13LogicalDevice16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DInput::Input {
inline void LogicalDevice::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    BackendNode::syncFromFrontEnd(frontEnd, firstTime);
    const QLogicalDevice *node = qobject_cast<const QLogicalDevice *>(frontEnd);
    if (!node)
        return;

    m_actions = Qt3DCore::qIdsForNodes(node->actions());
    m_axes = Qt3DCore::qIdsForNodes(node->axes());
}
}  // namespace Qt3DInput::Input
//  -----------------------------------------------------------------------

//  Qt3DInput::Input::LogicalDeviceManager::LogicalDeviceManager()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::LogicalDeviceManager *ritual_ZN9Qt3DInput5Input20LogicalDeviceManagerC1Ev() {
  return new Qt3DInput::Input::LogicalDeviceManager();
}

//  QList<HLogicalDevice>
//      Qt3DInput::Input::LogicalDeviceManager::activeDevices() const
extern "C" Q_DECL_EXPORT
QList<Qt3DInput::Input::HLogicalDevice> *ritual_ZNK9Qt3DInput5Input20LogicalDeviceManager13activeDevicesEv(
    const Qt3DInput::Input::LogicalDeviceManager *self) {
  return new QList<Qt3DInput::Input::HLogicalDevice>(self->activeDevices());
}

//  void
//      Qt3DInput::Input::LogicalDeviceManager::addActiveDevice(HLogicalDevic
//      e device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input20LogicalDeviceManager15addActiveDeviceEN8Qt3DCore7QHandleINS0_13LogicalDeviceEEE(
    Qt3DInput::Input::LogicalDeviceManager *self,
    const Qt3DInput::Input::HLogicalDevice *device) {
  self->addActiveDevice(*device);
}

//  void
//      Qt3DInput::Input::LogicalDeviceManager::removeActiveDevice(HLogicalDe
//      vice device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input20LogicalDeviceManager18removeActiveDeviceEN8Qt3DCore7QHandleINS0_13LogicalDeviceEEE(
    Qt3DInput::Input::LogicalDeviceManager *self,
    const Qt3DInput::Input::HLogicalDevice *device) {
  self->removeActiveDevice(*device);
}

//  a QList<Qt3DInput::Input::HLogicalDevice> a ritual of
//      Qt3DInput::Input::LogicalDeviceManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DInput_Input_LogicalDeviceManager__QList_Qt3DInput_Input_HLogicalDevice(
    QList<Qt3DInput::Input::HLogicalDevice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::LogicalDeviceManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_LogicalDeviceManager() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::LogicalDeviceManager>());
}
