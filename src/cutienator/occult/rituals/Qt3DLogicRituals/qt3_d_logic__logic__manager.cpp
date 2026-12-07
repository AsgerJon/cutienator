//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DLogic/6.12.0/Qt3DLogic/private/manager_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DLogic/Qt3DLogic>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DLogic/private/manager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DLogic/private/executor_p.h>
#include <Qt3DLogic/qframeaction.h>
#include <Qt3DCore/qnode.h>
#include <QtCore/qsemaphore.h>
#include <Qt3DCore/private/qscene_p.h>
#include <Qt3DLogic/private/manager_p.h>
#include <Qt3DLogic/qlogicaspect.h>
#include <QtCore/QDebug>
#include <QtCore/QThread>
#include <QtCore/qcoreapplication.h>
#include <Qt3DCore/private/qabstractaspect_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DLogic/private/executor_p.h>
#include <Qt3DLogic/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/logic/executor.cpp, line 29, as _ZN9Qt3DLogic5Logic8Executor24processLogicFrameUpdatesERK5QListIN8Qt3DCore7QNodeIdEEf
namespace Qt3DLogic::Logic {
using namespace Qt3DCore;
inline void Executor::processLogicFrameUpdates(const QList<QNodeId> &nodeIds, float dt)
{
    if (!m_scene || nodeIds.isEmpty())
        return;

    const QList<QNode *> nodes = m_scene->lookupNodes(nodeIds);
    for (QNode *node : nodes) {
        QFrameAction *frameAction = qobject_cast<QFrameAction *>(node);
        if (frameAction && frameAction->isEnabled())
            frameAction->onTriggered(dt);
    }
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 21, as _ZN9Qt3DLogic5Logic7ManagerC1Ev
namespace Qt3DLogic::Logic {
inline Manager::Manager()
    : m_logicHandlerManager(new HandlerManager)
    , m_logicAspect(nullptr)
    , m_executor(nullptr)
    , m_dt(0.0f)
{
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 29, as _ZN9Qt3DLogic5Logic7ManagerD1Ev
namespace Qt3DLogic::Logic {
inline Manager::~Manager()
{
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 33, as _ZN9Qt3DLogic5Logic7Manager11setExecutorEPNS0_8ExecutorE
namespace Qt3DLogic::Logic {
inline void Manager::setExecutor(Executor *executor)
{
    m_executor = executor;
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 38, as _ZN9Qt3DLogic5Logic7Manager13appendHandlerEPNS0_7HandlerE
namespace Qt3DLogic::Logic {
inline void Manager::appendHandler(Handler *handler)
{
    HHandler handle = m_logicHandlerManager->lookupHandle(handler->peerId());
    if (!m_logicHandlers.contains(handle)) {
        m_logicHandlers.append(handle);
        m_logicComponentIds.append(handler->peerId());
    }
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 47, as _ZN9Qt3DLogic5Logic7Manager13removeHandlerEN8Qt3DCore7QNodeIdE
namespace Qt3DLogic::Logic {
inline void Manager::removeHandler(Qt3DCore::QNodeId id)
{
    HHandler handle = m_logicHandlerManager->lookupHandle(id);
    m_logicComponentIds.removeAll(id);
    m_logicHandlers.removeAll(handle);
    m_logicHandlerManager->releaseResource(id);
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 55, as _ZNK9Qt3DLogic5Logic7Manager15hasFrameActionsEv
namespace Qt3DLogic::Logic {
inline bool Manager::hasFrameActions() const
{
    return m_logicHandlers.size() > 0;
}
}  // namespace Qt3DLogic::Logic

//  from ../qt3d/src/logic/manager.cpp, line 61, as _ZN9Qt3DLogic5Logic7Manager24triggerLogicFrameUpdatesEv
namespace Qt3DLogic::Logic {
inline void Manager::triggerLogicFrameUpdates()
{
    Q_ASSERT(m_executor);

    // Don't use blocking queued connections to main thread if it is already
    // in the process of shutting down as that will deadlock.
    if (Qt3DCore::QAbstractAspectPrivate::get(m_logicAspect)->m_aspectManager->isShuttingDown())
        return;

    m_executor->processLogicFrameUpdates(m_logicComponentIds, m_dt);
}
}  // namespace Qt3DLogic::Logic
//  -----------------------------------------------------------------------

//  Qt3DLogic::Logic::Manager::Manager()
extern "C" Q_DECL_EXPORT
Qt3DLogic::Logic::Manager *ritual_ZN9Qt3DLogic5Logic7ManagerC1Ev() {
  return new Qt3DLogic::Logic::Manager();
}

//  Qt3DLogic::Logic::Manager::~Manager()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7ManagerD1Ev(Qt3DLogic::Logic::Manager *self) {
  delete self;
}

//  void Qt3DLogic::Logic::Manager::setLogicAspect(QLogicAspect *logicAspect)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7Manager14setLogicAspectEPNS_12QLogicAspectE(
    Qt3DLogic::Logic::Manager *self,
    Qt3DLogic::QLogicAspect *logicAspect) {
  self->setLogicAspect(logicAspect);
}

//  void Qt3DLogic::Logic::Manager::setExecutor(Executor *executor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7Manager11setExecutorEPNS0_8ExecutorE(
    Qt3DLogic::Logic::Manager *self,
    Qt3DLogic::Logic::Executor *executor) {
  self->setExecutor(executor);
}

//  HandlerManager *Qt3DLogic::Logic::Manager::logicHandlerManager() const
extern "C" Q_DECL_EXPORT
Qt3DLogic::Logic::HandlerManager *ritual_ZNK9Qt3DLogic5Logic7Manager19logicHandlerManagerEv(
    const Qt3DLogic::Logic::Manager *self) {
  return self->logicHandlerManager();
}

//  void Qt3DLogic::Logic::Manager::appendHandler(Handler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7Manager13appendHandlerEPNS0_7HandlerE(
    Qt3DLogic::Logic::Manager *self,
    Qt3DLogic::Logic::Handler *handler) {
  self->appendHandler(handler);
}

//  void Qt3DLogic::Logic::Manager::removeHandler(Qt3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7Manager13removeHandlerEN8Qt3DCore7QNodeIdE(
    Qt3DLogic::Logic::Manager *self,
    const Qt3DCore::QNodeId *id) {
  self->removeHandler(*id);
}

//  bool Qt3DLogic::Logic::Manager::hasFrameActions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9Qt3DLogic5Logic7Manager15hasFrameActionsEv(
    const Qt3DLogic::Logic::Manager *self) {
  return self->hasFrameActions();
}

//  void Qt3DLogic::Logic::Manager::triggerLogicFrameUpdates()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7Manager24triggerLogicFrameUpdatesEv(
    Qt3DLogic::Logic::Manager *self) {
  self->triggerLogicFrameUpdates();
}

//  void Qt3DLogic::Logic::Manager::setDeltaTime(float dt)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic5Logic7Manager12setDeltaTimeEf(
    Qt3DLogic::Logic::Manager *self,
    float dt) {
  self->setDeltaTime(dt);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DLogic::Logic::Manager::m_logicComponentIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DLogic5Logic7Manager19m_logicComponentIds(
    Qt3DLogic::Logic::Manager *self) {
  return &self->m_logicComponentIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DLogic::Logic::Manager::m_logicComponentIds
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DLogic5Logic7Manager19m_logicComponentIds(
    Qt3DLogic::Logic::Manager *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_logicComponentIds = *value;
}

//  reads the data member QLogicAspect *
//      Qt3DLogic::Logic::Manager::m_logicAspect
extern "C" Q_DECL_EXPORT
Qt3DLogic::QLogicAspect *ritual_get_9Qt3DLogic5Logic7Manager13m_logicAspect(
    Qt3DLogic::Logic::Manager *self) {
  return self->m_logicAspect;
}

//  writes the data member QLogicAspect *
//      Qt3DLogic::Logic::Manager::m_logicAspect
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DLogic5Logic7Manager13m_logicAspect(
    Qt3DLogic::Logic::Manager *self,
    Qt3DLogic::QLogicAspect *value) {
  self->m_logicAspect = value;
}

//  reads the data member Executor * Qt3DLogic::Logic::Manager::m_executor
extern "C" Q_DECL_EXPORT
Qt3DLogic::Logic::Executor *ritual_get_9Qt3DLogic5Logic7Manager10m_executor(
    Qt3DLogic::Logic::Manager *self) {
  return self->m_executor;
}

//  writes the data member Executor * Qt3DLogic::Logic::Manager::m_executor
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DLogic5Logic7Manager10m_executor(
    Qt3DLogic::Logic::Manager *self,
    Qt3DLogic::Logic::Executor *value) {
  self->m_executor = value;
}

//  reads the data member float Qt3DLogic::Logic::Manager::m_dt
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DLogic5Logic7Manager4m_dt(
    Qt3DLogic::Logic::Manager *self) {
  return self->m_dt;
}

//  writes the data member float Qt3DLogic::Logic::Manager::m_dt
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DLogic5Logic7Manager4m_dt(
    Qt3DLogic::Logic::Manager *self,
    float value) {
  self->m_dt = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DLogic::Logic::Manager, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DLogic_Logic_Manager() {
  return new QMetaType(QMetaType::fromType<Qt3DLogic::Logic::Manager>());
}
