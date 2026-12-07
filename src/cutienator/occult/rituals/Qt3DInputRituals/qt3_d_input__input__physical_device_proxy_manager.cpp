//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/inputmanagers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/inputmanagers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/physicaldeviceproxy_p.h>
#include <Qt3DInput/qabstractphysicaldevice.h>
#include <QtCore/QCoreApplication>
#include <Qt3DInput/private/inputmanagers_p.h>
#include <Qt3DInput/private/qabstractphysicaldeviceproxy_p.h>
#include <Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 63, as _ZN9Qt3DInput5Input19PhysicalDeviceProxy16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DInput::Input {
inline void PhysicalDeviceProxy::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    BackendNode::syncFromFrontEnd(frontEnd, firstTime);

    if (firstTime) {
        const QAbstractPhysicalDeviceProxy *node = qobject_cast<const QAbstractPhysicalDeviceProxy *>(frontEnd);
        if (!node)
            return;

        m_deviceName = node->deviceName();

        // Request to load the actual device
        m_manager->addPendingProxyToLoad(peerId());
    }
}
}  // namespace Qt3DInput::Input
//  -----------------------------------------------------------------------

//  Qt3DInput::Input::PhysicalDeviceProxyManager::PhysicalDeviceProxyManager(
//      )
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::PhysicalDeviceProxyManager *ritual_ZN9Qt3DInput5Input26PhysicalDeviceProxyManagerC1Ev() {
  return new Qt3DInput::Input::PhysicalDeviceProxyManager();
}

//  void Qt3DInput::Input::PhysicalDeviceProxyManager::addPendingProxyToLoad(
//      Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input26PhysicalDeviceProxyManager21addPendingProxyToLoadEN8Qt3DCore7QNodeIdE(
    Qt3DInput::Input::PhysicalDeviceProxyManager *self,
    const Qt3DCore::QNodeId *id) {
  self->addPendingProxyToLoad(*id);
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DInput::Input::PhysicalDeviceProxyManager::takePendingProxiesToLoa
//      d()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZN9Qt3DInput5Input26PhysicalDeviceProxyManager24takePendingProxiesToLoadEv(
    Qt3DInput::Input::PhysicalDeviceProxyManager *self) {
  return new QList<Qt3DCore::QNodeId>(self->takePendingProxiesToLoad());
}

//  a QList<Qt3DCore::QNodeId> a ritual of
//      Qt3DInput::Input::PhysicalDeviceProxyManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DInput_Input_PhysicalDeviceProxyManager__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::Input::PhysicalDeviceProxyManager::m_pendingProxies
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput5Input26PhysicalDeviceProxyManager16m_pendingProxies(
    Qt3DInput::Input::PhysicalDeviceProxyManager *self) {
  return &self->m_pendingProxies;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::Input::PhysicalDeviceProxyManager::m_pendingProxies
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input26PhysicalDeviceProxyManager16m_pendingProxies(
    Qt3DInput::Input::PhysicalDeviceProxyManager *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_pendingProxies = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::PhysicalDeviceProxyManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_PhysicalDeviceProxyManager() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::PhysicalDeviceProxyManager>());
}
