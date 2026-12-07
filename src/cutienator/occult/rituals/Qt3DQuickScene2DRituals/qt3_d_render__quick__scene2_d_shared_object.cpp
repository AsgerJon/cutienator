//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/scene2dsharedobject_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <Qt3DQuickScene2D/private/qt3dquickscene2d_global_p.h>
#include <Qt3DQuickScene2D/Qt3DQuickScene2D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/private/scene2dsharedobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Quick::Scene2DSharedObject::Scene2DSharedObject(Scene2DManage
//      r *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::Scene2DSharedObject *ritual_ZN10Qt3DRender5Quick19Scene2DSharedObjectC1EPNS0_14Scene2DManagerE(
    Qt3DRender::Quick::Scene2DManager *manager) {
  return new Qt3DRender::Quick::Scene2DSharedObject(manager);
}

//  Qt3DRender::Quick::Scene2DSharedObject::~Scene2DSharedObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObjectD1Ev(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  delete self;
}

//  bool Qt3DRender::Quick::Scene2DSharedObject::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject13isInitializedEv(
    const Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->isInitialized();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::setInitialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject14setInitializedEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->setInitialized();
}

//  bool Qt3DRender::Quick::Scene2DSharedObject::isQuitting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject10isQuittingEv(
    const Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->isQuitting();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::setQuitting()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject11setQuittingEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->setQuitting();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::requestQuit()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject11requestQuitEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->requestQuit();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::requestInvalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject17requestInvalidateEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->requestInvalidate();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::requestRender(bool sync)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject13requestRenderEb(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    bool sync) {
  self->requestRender(sync);
}

//  bool Qt3DRender::Quick::Scene2DSharedObject::isSyncRequested() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject15isSyncRequestedEv(
    const Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->isSyncRequested();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::clearSyncRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject16clearSyncRequestEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->clearSyncRequest();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::wait()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject4waitEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->wait();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::wake()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject4wakeEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->wake();
}

//  bool Qt3DRender::Quick::Scene2DSharedObject::isPrepared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject10isPreparedEv(
    const Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->isPrepared();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::setPrepared()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject11setPreparedEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->setPrepared();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::disallowRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject14disallowRenderEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->disallowRender();
}

//  bool Qt3DRender::Quick::Scene2DSharedObject::canRender() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject9canRenderEv(
    const Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->canRender();
}

//  void Qt3DRender::Quick::Scene2DSharedObject::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject7cleanupEv(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  self->cleanup();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickRenderControl *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderControl
extern "C" Q_DECL_EXPORT
QQuickRenderControl *ritual_get_10Qt3DRender5Quick19Scene2DSharedObject15m_renderControl(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_renderControl;
}

//  writes the data member QQuickRenderControl *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderControl
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject15m_renderControl(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    QQuickRenderControl *value) {
  self->m_renderControl = value;
}

//  reads the data member QQuickWindow *
//      Qt3DRender::Quick::Scene2DSharedObject::m_quickWindow
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_10Qt3DRender5Quick19Scene2DSharedObject13m_quickWindow(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_quickWindow;
}

//  writes the data member QQuickWindow *
//      Qt3DRender::Quick::Scene2DSharedObject::m_quickWindow
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject13m_quickWindow(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    QQuickWindow *value) {
  self->m_quickWindow = value;
}

//  reads the data member Scene2DManager *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::Scene2DManager *ritual_get_10Qt3DRender5Quick19Scene2DSharedObject15m_renderManager(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_renderManager;
}

//  writes the data member Scene2DManager *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject15m_renderManager(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    Qt3DRender::Quick::Scene2DManager *value) {
  self->m_renderManager = value;
}

//  reads the data member QThread *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderThread
extern "C" Q_DECL_EXPORT
QThread *ritual_get_10Qt3DRender5Quick19Scene2DSharedObject14m_renderThread(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_renderThread;
}

//  writes the data member QThread *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderThread
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject14m_renderThread(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    QThread *value) {
  self->m_renderThread = value;
}

//  reads the data member QObject *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_10Qt3DRender5Quick19Scene2DSharedObject14m_renderObject(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_renderObject;
}

//  writes the data member QObject *
//      Qt3DRender::Quick::Scene2DSharedObject::m_renderObject
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject14m_renderObject(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    QObject *value) {
  self->m_renderObject = value;
}

//  reads the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_disallowed
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender5Quick19Scene2DSharedObject12m_disallowed(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_disallowed;
}

//  writes the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_disallowed
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject12m_disallowed(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    bool value) {
  self->m_disallowed = value;
}

//  reads the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_quitting
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender5Quick19Scene2DSharedObject10m_quitting(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_quitting;
}

//  writes the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_quitting
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject10m_quitting(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    bool value) {
  self->m_quitting = value;
}

//  reads the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_requestSync
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender5Quick19Scene2DSharedObject13m_requestSync(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_requestSync;
}

//  writes the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_requestSync
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject13m_requestSync(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    bool value) {
  self->m_requestSync = value;
}

//  reads the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_prepared
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender5Quick19Scene2DSharedObject10m_prepared(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_prepared;
}

//  writes the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_prepared
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject10m_prepared(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    bool value) {
  self->m_prepared = value;
}

//  reads the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender5Quick19Scene2DSharedObject13m_initialized(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return self->m_initialized;
}

//  writes the data member bool
//      Qt3DRender::Quick::Scene2DSharedObject::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick19Scene2DSharedObject13m_initialized(
    Qt3DRender::Quick::Scene2DSharedObject *self,
    bool value) {
  self->m_initialized = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Quick::Scene2DSharedObject, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Quick_Scene2DSharedObject() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Quick::Scene2DSharedObject>());
}
