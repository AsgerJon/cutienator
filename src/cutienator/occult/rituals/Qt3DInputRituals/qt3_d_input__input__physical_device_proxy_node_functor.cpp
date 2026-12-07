//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/physicaldeviceproxy_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/physicaldeviceproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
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

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 38, as _ZN9Qt3DInput5Input19PhysicalDeviceProxy10setManagerEPNS0_26PhysicalDeviceProxyManagerE
namespace Qt3DInput::Input {
inline void PhysicalDeviceProxy::setManager(PhysicalDeviceProxyManager *manager)
{
    m_manager = manager;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 19, as _ZN9Qt3DInput5Input19PhysicalDeviceProxyC1Ev
namespace Qt3DInput::Input {
inline PhysicalDeviceProxy::PhysicalDeviceProxy()
    : BackendNode(QBackendNode::ReadWrite)
    , m_manager(nullptr)
{
}
}  // namespace Qt3DInput::Input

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

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 79, as _ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorC1EPNS0_26PhysicalDeviceProxyManagerE
namespace Qt3DInput::Input {
inline PhysicalDeviceProxyNodeFunctor::PhysicalDeviceProxyNodeFunctor(PhysicalDeviceProxyManager *manager)
    : m_manager(manager)
{
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 84, as _ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor6createEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline Qt3DCore::QBackendNode *PhysicalDeviceProxyNodeFunctor::create(Qt3DCore::QNodeId id) const
{
    HPhysicalDeviceProxy handle = m_manager->getOrAcquireHandle(id);
    PhysicalDeviceProxy *backend = m_manager->data(handle);
    backend->setManager(m_manager);
    return backend;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 92, as _ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor3getEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline Qt3DCore::QBackendNode *PhysicalDeviceProxyNodeFunctor::get(Qt3DCore::QNodeId id) const
{
    return m_manager->lookupResource(id);
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/physicaldeviceproxy.cpp, line 97, as _ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor7destroyEN8Qt3DCore7QNodeIdE
namespace Qt3DInput::Input {
inline void PhysicalDeviceProxyNodeFunctor::destroy(Qt3DCore::QNodeId id) const
{
    m_manager->releaseResource(id);
}
}  // namespace Qt3DInput::Input
//  -----------------------------------------------------------------------

//  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::PhysicalDeviceProxyNode
//      Functor(PhysicalDeviceProxyManager *manager)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *ritual_ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorC1EPNS0_26PhysicalDeviceProxyManagerE(
    Qt3DInput::Input::PhysicalDeviceProxyManager *manager) {
  return new Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor(manager);
}

//  Qt3DCore::QBackendNode *Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor:
//      :create(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor6createEN8Qt3DCore7QNodeIdE(
    const Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::get(Qt3DCore::QNod
//      eId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor3getEN8Qt3DCore7QNodeIdE(
    const Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->get(*id);
}

//  void Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::destroy(Qt3DCore::
//      QNodeId id) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor7destroyEN8Qt3DCore7QNodeIdE(
    const Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->destroy(*id);
}

//  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::~PhysicalDeviceProxyNod
//      eFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorD1Ev(
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::PhysicalDeviceProxyNode
//      Functor(const Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *ritual_ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorC1ERKS1_(
    const Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *other) {
  return new Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor(*other);
}

//  reads the data member PhysicalDeviceProxyManager *
//      Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::m_manager
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::PhysicalDeviceProxyManager *ritual_get_9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor9m_manager(
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *self) {
  return self->m_manager;
}

//  writes the data member PhysicalDeviceProxyManager *
//      Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor9m_manager(
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor *self,
    Qt3DInput::Input::PhysicalDeviceProxyManager *value) {
  self->m_manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_PhysicalDeviceProxyNodeFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor>());
}
