//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/loadproxydevicejob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class (Q_AUTOTEST_EXPORT is empty outside Qt's
//  own tests): only its inline and virtual functions are called, through the
//  object. Not written: the constructor, 'setProxiesToLoad',
//  'setInputHandler', 'inputHandler' (declared, not inline) and 'proxies'
//  (it gives a QList).
//  'run' is 'final' in the class, which would make the compiler call Qt's
//  unexported function directly: its ritual takes 'self' as the
//  Qt3DCore::QAspectJob that declares it, so the call stays virtual.
#include <Qt3DInput/6.12.0/Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/6.12.0/Qt3DInput/private/loadproxydevicejob_p.h>

//  Qt3DInput::Input::LoadProxyDeviceJob::~LoadProxyDeviceJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input18LoadProxyDeviceJobD1Ev(
    Qt3DInput::Input::LoadProxyDeviceJob *self) {
  delete self;
}

//  void Qt3DInput::Input::LoadProxyDeviceJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input18LoadProxyDeviceJob3runEv(
    Qt3DCore::QAspectJob *self) {
  self->run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  reads the data member InputHandler *
//      Qt3DInput::Input::LoadProxyDeviceJob::m_inputHandler
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::InputHandler *ritual_get_9Qt3DInput5Input18LoadProxyDeviceJob14m_inputHandler(
    Qt3DInput::Input::LoadProxyDeviceJob *self) {
  return self->m_inputHandler;
}

//  writes the data member InputHandler *
//      Qt3DInput::Input::LoadProxyDeviceJob::m_inputHandler
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input18LoadProxyDeviceJob14m_inputHandler(
    Qt3DInput::Input::LoadProxyDeviceJob *self,
    Qt3DInput::Input::InputHandler *value) {
  self->m_inputHandler = value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::Input::LoadProxyDeviceJob::m_proxies
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput5Input18LoadProxyDeviceJob9m_proxies(
    Qt3DInput::Input::LoadProxyDeviceJob *self) {
  return &self->m_proxies;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::Input::LoadProxyDeviceJob::m_proxies
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input18LoadProxyDeviceJob9m_proxies(
    Qt3DInput::Input::LoadProxyDeviceJob *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_proxies = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/loadproxydevicejob_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DInput/private/qabstractphysicaldeviceproxy_p.h>
#include <Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h>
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

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 17, as local:loadproxydevicejob.cpp:LoadProxyDeviceJobPrivate
namespace Qt3DInput::Input {
class LoadProxyDeviceJobPrivate : public Qt3DCore::QAspectJobPrivate
{
public:
    LoadProxyDeviceJobPrivate() { }
    ~LoadProxyDeviceJobPrivate() override { }

    void postFrame(Qt3DCore::QAspectManager *manager) override;

    QList<QPair<Qt3DCore::QNodeId, QAbstractPhysicalDevice *>> updates;
};
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 73, as local:loadproxydevicejob.cpp:LoadProxyDeviceJobPrivate::postFrame
namespace Qt3DInput::Input {
inline void LoadProxyDeviceJobPrivate::postFrame(Qt3DCore::QAspectManager *manager)
{
    for (const auto &res : std::as_const(updates)) {
        QAbstractPhysicalDeviceProxy *node = qobject_cast<QAbstractPhysicalDeviceProxy *>(manager->lookupNode(res.first));
        if (!node)
            continue;

        auto *device = res.second;
        QAbstractPhysicalDeviceProxyPrivate *dnode = static_cast<QAbstractPhysicalDeviceProxyPrivate *>(QAbstractPhysicalDeviceProxyPrivate::get(node));
        QAbstractPhysicalDevice *oldDevice = dnode->m_device;
        dnode->setDevice(device);
        // Delete the old device if it existed
        delete oldDevice;
    }

    updates.clear();
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 35, as _ZN9Qt3DInput5Input18LoadProxyDeviceJobD1Ev
namespace Qt3DInput::Input {
inline LoadProxyDeviceJob::~LoadProxyDeviceJob()
{
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 39, as _ZN9Qt3DInput5Input18LoadProxyDeviceJob16setProxiesToLoadERK5QListIN8Qt3DCore7QNodeIdEE
namespace Qt3DInput::Input {
inline void LoadProxyDeviceJob::setProxiesToLoad(const QList<Qt3DCore::QNodeId> &wrappers)
{
    m_proxies = wrappers;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 44, as _ZN9Qt3DInput5Input18LoadProxyDeviceJob15setInputHandlerEPNS0_12InputHandlerE
namespace Qt3DInput::Input {
inline void LoadProxyDeviceJob::setInputHandler(InputHandler *handler)
{
    m_inputHandler = handler;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 49, as _ZNK9Qt3DInput5Input18LoadProxyDeviceJob12inputHandlerEv
namespace Qt3DInput::Input {
inline InputHandler *LoadProxyDeviceJob::inputHandler() const
{
    return m_inputHandler;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/loadproxydevicejob.cpp, line 54, as _ZNK9Qt3DInput5Input18LoadProxyDeviceJob7proxiesEv
namespace Qt3DInput::Input {
inline QList<Qt3DCore::QNodeId> LoadProxyDeviceJob::proxies() const
{
    return m_proxies;
}
}  // namespace Qt3DInput::Input

//  -----------------------------------------------------------------------

//  A Qt3DInput::Input::LoadProxyDeviceJob that Python can take functions over in. Every Qt3DInput::Input::LoadProxyDeviceJob
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_Input_LoadProxyDeviceJobCall0)(const void *, Qt3DCore::QAspectEngine *, int *);
typedef bool (*CuteQt3DInput_Input_LoadProxyDeviceJobCall1)(const void *, int *);
class CuteQt3DInput_Input_LoadProxyDeviceJob : public Qt3DInput::Input::LoadProxyDeviceJob {
public:
  using Qt3DInput::Input::LoadProxyDeviceJob::LoadProxyDeviceJob;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob10isRequiredEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
  void postFrame(Qt3DCore::QAspectEngine *aspectEngine) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DInput_Input_LoadProxyDeviceJobCall0 call = reinterpret_cast<CuteQt3DInput_Input_LoadProxyDeviceJobCall0>(taken[0]);
      call(this, aspectEngine, &handled);
      if (handled) return;
    }
    Qt3DCore::QAspectJob::postFrame(aspectEngine);
  }

  //  bool Qt3DCore::QAspectJob::isRequired()
  bool isRequired() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_Input_LoadProxyDeviceJobCall1 call = reinterpret_cast<CuteQt3DInput_Input_LoadProxyDeviceJobCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DCore::QAspectJob::isRequired();
  }
};

//  void Qt3DInput::Input::LoadProxyDeviceJob::setProxiesToLoad(const
//      QList<Qt3DCore::QNodeId> &proxies)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input18LoadProxyDeviceJob16setProxiesToLoadERK5QListIN8Qt3DCore7QNodeIdEE(
    Qt3DInput::Input::LoadProxyDeviceJob *self,
    const QList<Qt3DCore::QNodeId> *proxies) {
  self->setProxiesToLoad(*proxies);
}

//  void Qt3DInput::Input::LoadProxyDeviceJob::setInputHandler(InputHandler
//      *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input18LoadProxyDeviceJob15setInputHandlerEPNS0_12InputHandlerE(
    Qt3DInput::Input::LoadProxyDeviceJob *self,
    Qt3DInput::Input::InputHandler *handler) {
  self->setInputHandler(handler);
}

//  InputHandler *Qt3DInput::Input::LoadProxyDeviceJob::inputHandler() const
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::InputHandler *ritual_ZNK9Qt3DInput5Input18LoadProxyDeviceJob12inputHandlerEv(
    const Qt3DInput::Input::LoadProxyDeviceJob *self) {
  return self->inputHandler();
}

//  QList<Qt3DCore::QNodeId> Qt3DInput::Input::LoadProxyDeviceJob::proxies()
//      const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK9Qt3DInput5Input18LoadProxyDeviceJob7proxiesEv(
    const Qt3DInput::Input::LoadProxyDeviceJob *self) {
  return new QList<Qt3DCore::QNodeId>(self->proxies());
}

//  a Python function taken by a CuteQt3DInput_Input_LoadProxyDeviceJob, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_Input_LoadProxyDeviceJob(
    Qt3DInput::Input::LoadProxyDeviceJob *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_Input_LoadProxyDeviceJob *>(self)->take(key, call);
}
