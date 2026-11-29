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
