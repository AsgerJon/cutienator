//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrenderaspect_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrenderaspect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qobjectdefs.h>
#include <cstring>
#include <vector>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DRender::QRenderAspectPrivate that Python can take functions over in. Every Qt3DRender::QRenderAspectPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QRenderAspectPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectPrivateCall1)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectPrivateCall2)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectPrivateCall3)(const void *, Qt3DCore::QNode *, Qt3DCore::QBackendNode *, bool, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QRenderAspectPrivateCall4)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QRenderAspectPrivate : public Qt3DRender::QRenderAspectPrivate {
public:
  using Qt3DRender::QRenderAspectPrivate::QRenderAspectPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore27QAspectJobProviderInterface8jobsDoneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore27QAspectJobProviderInterface9frameDoneEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore22QAbstractAspectPrivate23onEngineAboutToShutdownEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8Qt3DCore22QAbstractAspectPrivate21syncDirtyFrontEndNodeEPNS_5QNodeEPNS_12QBackendNodeEb")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DRender::QRenderAspectPrivate::jobsDone()
  void jobsDone() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QRenderAspectPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QRenderAspectPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DRender::QRenderAspectPrivate::jobsDone();
  }

  //  void Qt3DRender::QRenderAspectPrivate::frameDone()
  void frameDone() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QRenderAspectPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QRenderAspectPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DRender::QRenderAspectPrivate::frameDone();
  }

  //  void Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown()
  void onEngineAboutToShutdown() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QRenderAspectPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QRenderAspectPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown();
  }

  //  void Qt3DCore::QAbstractAspectPrivate::syncDirtyFrontEndNode(QNode
  //      *node, QBackendNode *backend, bool firstTime) const
  void syncDirtyFrontEndNode(
      Qt3DCore::QNode *node,
      Qt3DCore::QBackendNode *backend,
      bool firstTime) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QRenderAspectPrivateCall3 call = reinterpret_cast<CuteQt3DRender_QRenderAspectPrivateCall3>(taken[3]);
      call(this, node, backend, firstTime, &handled);
      if (handled) return;
    }
    Qt3DCore::QAbstractAspectPrivate::syncDirtyFrontEndNode(node, backend, firstTime);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_QRenderAspectPrivateCall4 call = reinterpret_cast<CuteQt3DRender_QRenderAspectPrivateCall4>(taken[4]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QRenderAspectPrivate::QRenderAspectPrivate(QRenderAspect::Sub
//      missionType submissionType)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspectPrivate *ritual_ZN10Qt3DRender20QRenderAspectPrivateC1ENS_13QRenderAspect14SubmissionTypeE(
    Qt3DRender::QRenderAspect::SubmissionType submissionType) {
  return new CuteQt3DRender_QRenderAspectPrivate(submissionType);
}

//  Qt3DRender::QRenderAspectPrivate::~QRenderAspectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivateD1Ev(
    Qt3DRender::QRenderAspectPrivate *self) {
  delete self;
}

//  QRenderAspect *Qt3DRender::QRenderAspectPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_ZN10Qt3DRender20QRenderAspectPrivate6q_funcEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->q_func();
}

//  const QRenderAspect *Qt3DRender::QRenderAspectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderAspect *ritual_ZNK10Qt3DRender20QRenderAspectPrivate6q_funcEv(
    const Qt3DRender::QRenderAspectPrivate *self) {
  return self->q_func();
}

//  QRenderAspectPrivate
//      *Qt3DRender::QRenderAspectPrivate::findPrivate(Qt3DCore::QAspectEngin
//      e *engine)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspectPrivate *ritual_ZN10Qt3DRender20QRenderAspectPrivate11findPrivateEPN8Qt3DCore13QAspectEngineE(
    Qt3DCore::QAspectEngine *engine) {
  return Qt3DRender::QRenderAspectPrivate::findPrivate(engine);
}

//  QRenderAspectPrivate *Qt3DRender::QRenderAspectPrivate::get(QRenderAspect
//      *q)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspectPrivate *ritual_ZN10Qt3DRender20QRenderAspectPrivate3getEPNS_13QRenderAspectE(
    Qt3DRender::QRenderAspect *q) {
  return Qt3DRender::QRenderAspectPrivate::get(q);
}

//  void Qt3DRender::QRenderAspectPrivate::jobsDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate8jobsDoneEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->jobsDone();
}

//  void Qt3DRender::QRenderAspectPrivate::frameDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate9frameDoneEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->frameDone();
}

//  void Qt3DRender::QRenderAspectPrivate::createNodeManagers()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate18createNodeManagersEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->createNodeManagers();
}

//  void Qt3DRender::QRenderAspectPrivate::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate15onEngineStartupEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->onEngineStartup();
}

//  void Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate23onEngineAboutToShutdownEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->onEngineAboutToShutdown();
}

//  void Qt3DRender::QRenderAspectPrivate::registerBackendTypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate20registerBackendTypesEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->registerBackendTypes();
}

//  void Qt3DRender::QRenderAspectPrivate::unregisterBackendTypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate22unregisterBackendTypesEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->unregisterBackendTypes();
}

//  void Qt3DRender::QRenderAspectPrivate::loadSceneImporters()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate18loadSceneImportersEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->loadSceneImporters();
}

//  void Qt3DRender::QRenderAspectPrivate::loadRenderPlugin(const QString
//      &pluginName)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate16loadRenderPluginERK7QString(
    Qt3DRender::QRenderAspectPrivate *self,
    const QString *pluginName) {
  self->loadRenderPlugin(*pluginName);
}

//  void Qt3DRender::QRenderAspectPrivate::registerBackendType(const
//      QMetaObject &a0, const Qt3DCore::QBackendNodeMapperPtr &functor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate19registerBackendTypeERK11QMetaObjectRK14QSharedPointerIN8Qt3DCore18QBackendNodeMapperEE(
    Qt3DRender::QRenderAspectPrivate *self,
    const QMetaObject *a0,
    const Qt3DCore::QBackendNodeMapperPtr *functor) {
  self->registerBackendType(*a0, *functor);
}

//  std::vector<Qt3DCore::QAspectJobPtr>
//      Qt3DRender::QRenderAspectPrivate::createGeometryRendererJobs() const
extern "C" Q_DECL_EXPORT
std::vector<Qt3DCore::QAspectJobPtr> *ritual_ZNK10Qt3DRender20QRenderAspectPrivate26createGeometryRendererJobsEv(
    const Qt3DRender::QRenderAspectPrivate *self) {
  return new std::vector<Qt3DCore::QAspectJobPtr>(
      self->createGeometryRendererJobs());
}

//  std::vector<Qt3DCore::QAspectJobPtr>
//      Qt3DRender::QRenderAspectPrivate::createPreRendererJobs() const
extern "C" Q_DECL_EXPORT
std::vector<Qt3DCore::QAspectJobPtr> *ritual_ZNK10Qt3DRender20QRenderAspectPrivate21createPreRendererJobsEv(
    const Qt3DRender::QRenderAspectPrivate *self) {
  return new std::vector<Qt3DCore::QAspectJobPtr>(
      self->createPreRendererJobs());
}

//  Render::AbstractRenderer
//      *Qt3DRender::QRenderAspectPrivate::loadRendererPlugin()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_ZN10Qt3DRender20QRenderAspectPrivate18loadRendererPluginEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->loadRendererPlugin();
}

//  bool Qt3DRender::QRenderAspectPrivate::processMouseEvent(QObject *obj,
//      QMouseEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender20QRenderAspectPrivate17processMouseEventEP7QObjectP11QMouseEvent(
    Qt3DRender::QRenderAspectPrivate *self,
    QObject *obj,
    QMouseEvent *event) {
  return self->processMouseEvent(obj, event);
}

//  bool Qt3DRender::QRenderAspectPrivate::processKeyEvent(QObject *obj,
//      QKeyEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender20QRenderAspectPrivate15processKeyEventEP7QObjectP9QKeyEvent(
    Qt3DRender::QRenderAspectPrivate *self,
    QObject *obj,
    QKeyEvent *event) {
  return self->processKeyEvent(obj, event);
}

//  void Qt3DRender::QRenderAspectPrivate::configurePlugin(const QString
//      &plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QRenderAspectPrivate15configurePluginERK7QString(
    const QString *plugin) {
  Qt3DRender::QRenderAspectPrivate::configurePlugin(*plugin);
}

//  a Python function taken by a CuteQt3DRender_QRenderAspectPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderAspectPrivate(
    Qt3DRender::QRenderAspectPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderAspectPrivate *>(self)->take(key, call);
}

//  void Qt3DRender::QRenderAspectPrivate::jobsDone()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender20QRenderAspectPrivate8jobsDoneEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->Qt3DRender::QRenderAspectPrivate::jobsDone();
}

//  void Qt3DRender::QRenderAspectPrivate::frameDone()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender20QRenderAspectPrivate9frameDoneEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->Qt3DRender::QRenderAspectPrivate::frameDone();
}

//  void Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender20QRenderAspectPrivate23onEngineAboutToShutdownEv(
    Qt3DRender::QRenderAspectPrivate *self) {
  self->Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown();
}

//  a std::vector<Qt3DCore::QAspectJobPtr> a ritual of
//      Qt3DRender::QRenderAspectPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__std_vector_Qt3DCore_QAspectJobPtr(
    std::vector<Qt3DCore::QAspectJobPtr> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qsceneimporter_p.h>
#include <Qt3DRender/private/qrenderplugin_p.h>
#include <QtCore/qlist.h>

//  reads the data member Render::NodeManagers *
//      Qt3DRender::QRenderAspectPrivate::m_nodeManagers
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender20QRenderAspectPrivate14m_nodeManagers(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_nodeManagers;
}

//  writes the data member Render::NodeManagers *
//      Qt3DRender::QRenderAspectPrivate::m_nodeManagers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate14m_nodeManagers(
    Qt3DRender::QRenderAspectPrivate *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_nodeManagers = value;
}

//  reads the data member Render::AbstractRenderer *
//      Qt3DRender::QRenderAspectPrivate::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender20QRenderAspectPrivate10m_renderer(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_renderer;
}

//  writes the data member Render::AbstractRenderer *
//      Qt3DRender::QRenderAspectPrivate::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate10m_renderer(
    Qt3DRender::QRenderAspectPrivate *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member bool
//      Qt3DRender::QRenderAspectPrivate::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QRenderAspectPrivate13m_initialized(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_initialized;
}

//  writes the data member bool
//      Qt3DRender::QRenderAspectPrivate::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate13m_initialized(
    Qt3DRender::QRenderAspectPrivate *self,
    bool value) {
  self->m_initialized = value;
}

//  reads the data member const bool
//      Qt3DRender::QRenderAspectPrivate::m_renderAfterJobs
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QRenderAspectPrivate17m_renderAfterJobs(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_renderAfterJobs;
}

//  reads the data member bool
//      Qt3DRender::QRenderAspectPrivate::m_sceneImportersLoaded
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QRenderAspectPrivate22m_sceneImportersLoaded(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_sceneImportersLoaded;
}

//  writes the data member bool
//      Qt3DRender::QRenderAspectPrivate::m_sceneImportersLoaded
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate22m_sceneImportersLoaded(
    Qt3DRender::QRenderAspectPrivate *self,
    bool value) {
  self->m_sceneImportersLoaded = value;
}

//  reads the data member QList<QSceneImporter *>
//      Qt3DRender::QRenderAspectPrivate::m_sceneImporters
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QSceneImporter *> *ritual_get_10Qt3DRender20QRenderAspectPrivate16m_sceneImporters(
    Qt3DRender::QRenderAspectPrivate *self) {
  return &self->m_sceneImporters;
}

//  writes the data member QList<QSceneImporter *>
//      Qt3DRender::QRenderAspectPrivate::m_sceneImporters
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate16m_sceneImporters(
    Qt3DRender::QRenderAspectPrivate *self,
    const QList<Qt3DRender::QSceneImporter *> *value) {
  self->m_sceneImporters = *value;
}

//  reads the data member QList<QString>
//      Qt3DRender::QRenderAspectPrivate::m_loadedPlugins
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender20QRenderAspectPrivate15m_loadedPlugins(
    Qt3DRender::QRenderAspectPrivate *self) {
  return &self->m_loadedPlugins;
}

//  writes the data member QList<QString>
//      Qt3DRender::QRenderAspectPrivate::m_loadedPlugins
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate15m_loadedPlugins(
    Qt3DRender::QRenderAspectPrivate *self,
    const QList<QString> *value) {
  self->m_loadedPlugins = *value;
}

//  reads the data member QList<Render::QRenderPlugin *>
//      Qt3DRender::QRenderAspectPrivate::m_renderPlugins
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::QRenderPlugin *> *ritual_get_10Qt3DRender20QRenderAspectPrivate15m_renderPlugins(
    Qt3DRender::QRenderAspectPrivate *self) {
  return &self->m_renderPlugins;
}

//  writes the data member QList<Render::QRenderPlugin *>
//      Qt3DRender::QRenderAspectPrivate::m_renderPlugins
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate15m_renderPlugins(
    Qt3DRender::QRenderAspectPrivate *self,
    const QList<Qt3DRender::Render::QRenderPlugin *> *value) {
  self->m_renderPlugins = *value;
}

//  reads the data member Render::OffscreenSurfaceHelper *
//      Qt3DRender::QRenderAspectPrivate::m_offscreenHelper
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::OffscreenSurfaceHelper *ritual_get_10Qt3DRender20QRenderAspectPrivate17m_offscreenHelper(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_offscreenHelper;
}

//  writes the data member Render::OffscreenSurfaceHelper *
//      Qt3DRender::QRenderAspectPrivate::m_offscreenHelper
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate17m_offscreenHelper(
    Qt3DRender::QRenderAspectPrivate *self,
    Qt3DRender::Render::OffscreenSurfaceHelper *value) {
  self->m_offscreenHelper = value;
}

//  reads the data member QScreen *
//      Qt3DRender::QRenderAspectPrivate::m_screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_10Qt3DRender20QRenderAspectPrivate8m_screen(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_screen;
}

//  writes the data member QScreen *
//      Qt3DRender::QRenderAspectPrivate::m_screen
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate8m_screen(
    Qt3DRender::QRenderAspectPrivate *self,
    QScreen *value) {
  self->m_screen = value;
}

//  reads the data member QRenderAspect::SubmissionType
//      Qt3DRender::QRenderAspectPrivate::m_submissionType
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect::SubmissionType ritual_get_10Qt3DRender20QRenderAspectPrivate16m_submissionType(
    Qt3DRender::QRenderAspectPrivate *self) {
  return self->m_submissionType;
}

//  writes the data member QRenderAspect::SubmissionType
//      Qt3DRender::QRenderAspectPrivate::m_submissionType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate16m_submissionType(
    Qt3DRender::QRenderAspectPrivate *self,
    Qt3DRender::QRenderAspect::SubmissionType value) {
  self->m_submissionType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/private/updatetreeenabledjob_p.h>
#include <Qt3DRender/private/updateworldtransformjob_p.h>
#include <Qt3DRender/private/expandboundingvolumejob_p.h>
#include <Qt3DRender/private/calcboundingvolumejob_p.h>
#include <Qt3DRender/private/updateworldboundingvolumejob_p.h>
#include <Qt3DRender/private/updateskinningpalettejob_p.h>
#include <Qt3DRender/private/updatelevelofdetailjob_p.h>
#include <Qt3DRender/private/updateentitylayersjob_p.h>
#include <Qt3DRender/private/pickboundingvolumejob_p.h>
#include <Qt3DRender/private/raycastingjob_p.h>

//  reads the data member Render::UpdateTreeEnabledJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateTreeEnabledJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate22m_updateTreeEnabledJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob>(self->m_updateTreeEnabledJob);
}

//  writes the data member Render::UpdateTreeEnabledJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateTreeEnabledJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate22m_updateTreeEnabledJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> *value) {
  self->m_updateTreeEnabledJob = value ? *value : QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob>();
}

//  reads the data member Render::UpdateWorldTransformJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_worldTransformJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate19m_worldTransformJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob>(self->m_worldTransformJob);
}

//  writes the data member Render::UpdateWorldTransformJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_worldTransformJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate19m_worldTransformJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> *value) {
  self->m_worldTransformJob = value ? *value : QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob>();
}

//  reads the data member Render::ExpandBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_expandBoundingVolumeJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate25m_expandBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob>(self->m_expandBoundingVolumeJob);
}

//  writes the data member Render::ExpandBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_expandBoundingVolumeJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate25m_expandBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> *value) {
  self->m_expandBoundingVolumeJob = value ? *value : QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob>();
}

//  reads the data member Render::CalculateBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_calculateBoundingVolumeJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate28m_calculateBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob>(self->m_calculateBoundingVolumeJob);
}

//  writes the data member Render::CalculateBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_calculateBoundingVolumeJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate28m_calculateBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> *value) {
  self->m_calculateBoundingVolumeJob = value ? *value : QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob>();
}

//  reads the data member Render::UpdateWorldBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateWorldBoundingVolumeJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate30m_updateWorldBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob>(self->m_updateWorldBoundingVolumeJob);
}

//  writes the data member Render::UpdateWorldBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateWorldBoundingVolumeJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate30m_updateWorldBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> *value) {
  self->m_updateWorldBoundingVolumeJob = value ? *value : QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob>();
}

//  reads the data member Render::UpdateSkinningPaletteJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateSkinningPaletteJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate26m_updateSkinningPaletteJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob>(self->m_updateSkinningPaletteJob);
}

//  writes the data member Render::UpdateSkinningPaletteJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateSkinningPaletteJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate26m_updateSkinningPaletteJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> *value) {
  self->m_updateSkinningPaletteJob = value ? *value : QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob>();
}

//  reads the data member Render::UpdateLevelOfDetailJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateLevelOfDetailJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate24m_updateLevelOfDetailJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob>(self->m_updateLevelOfDetailJob);
}

//  writes the data member Render::UpdateLevelOfDetailJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateLevelOfDetailJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate24m_updateLevelOfDetailJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> *value) {
  self->m_updateLevelOfDetailJob = value ? *value : QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob>();
}

//  reads the data member Render::UpdateEntityLayersJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateEntityLayersJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate23m_updateEntityLayersJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob>(self->m_updateEntityLayersJob);
}

//  writes the data member Render::UpdateEntityLayersJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_updateEntityLayersJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate23m_updateEntityLayersJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> *value) {
  self->m_updateEntityLayersJob = value ? *value : QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob>();
}

//  reads the data member Render::PickBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_pickBoundingVolumeJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate23m_pickBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob>(self->m_pickBoundingVolumeJob);
}

//  writes the data member Render::PickBoundingVolumeJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_pickBoundingVolumeJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate23m_pickBoundingVolumeJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> *value) {
  self->m_pickBoundingVolumeJob = value ? *value : QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob>();
}

//  reads the data member Render::RayCastingJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_rayCastingJob
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::RayCastingJob> *ritual_get_10Qt3DRender20QRenderAspectPrivate15m_rayCastingJob(
    Qt3DRender::QRenderAspectPrivate *self) {
  return new QSharedPointer<Qt3DRender::Render::RayCastingJob>(self->m_rayCastingJob);
}

//  writes the data member Render::RayCastingJobPtr
//      Qt3DRender::QRenderAspectPrivate::m_rayCastingJob
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QRenderAspectPrivate15m_rayCastingJob(
    Qt3DRender::QRenderAspectPrivate *self,
    const QSharedPointer<Qt3DRender::Render::RayCastingJob> *value) {
  self->m_rayCastingJob = value ? *value : QSharedPointer<Qt3DRender::Render::RayCastingJob>();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateTreeEnabledJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateTreeEnabledJob(
    QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateTreeEnabledJob(
    Qt3DRender::Render::UpdateTreeEnabledJob *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateTreeEnabledJob(
    QSharedPointer<Qt3DRender::Render::UpdateTreeEnabledJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> Python
//      holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateWorldTransformJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateWorldTransformJob(
    QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> Python
//      holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateWorldTransformJob(
    Qt3DRender::Render::UpdateWorldTransformJob *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> Python
//      holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateWorldTransformJob(
    QSharedPointer<Qt3DRender::Render::UpdateWorldTransformJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> Python
//      holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ExpandBoundingVolumeJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_ExpandBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> Python
//      holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_ExpandBoundingVolumeJob(
    Qt3DRender::Render::ExpandBoundingVolumeJob *self) {
  return new QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> Python
//      holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_ExpandBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::ExpandBoundingVolumeJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> Python
//      holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CalculateBoundingVolumeJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_CalculateBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> Python
//      holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_CalculateBoundingVolumeJob(
    Qt3DRender::Render::CalculateBoundingVolumeJob *self) {
  return new QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> Python
//      holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_CalculateBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::CalculateBoundingVolumeJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> Python
//      holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateWorldBoundingVolumeJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateWorldBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> Python
//      holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateWorldBoundingVolumeJob(
    Qt3DRender::Render::UpdateWorldBoundingVolumeJob *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> Python
//      holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateWorldBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::UpdateWorldBoundingVolumeJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> Python
//      holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateSkinningPaletteJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateSkinningPaletteJob(
    QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> Python
//      holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateSkinningPaletteJob(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> Python
//      holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateSkinningPaletteJob(
    QSharedPointer<Qt3DRender::Render::UpdateSkinningPaletteJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateLevelOfDetailJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateLevelOfDetailJob(
    QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateLevelOfDetailJob(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateLevelOfDetailJob(
    QSharedPointer<Qt3DRender::Render::UpdateLevelOfDetailJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateEntityLayersJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateEntityLayersJob(
    QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateEntityLayersJob(
    Qt3DRender::Render::UpdateEntityLayersJob *self) {
  return new QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_UpdateEntityLayersJob(
    QSharedPointer<Qt3DRender::Render::UpdateEntityLayersJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickBoundingVolumeJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_PickBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_PickBoundingVolumeJob(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return new QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_PickBoundingVolumeJob(
    QSharedPointer<Qt3DRender::Render::PickBoundingVolumeJob> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::Render::RayCastingJob> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RayCastingJob *ritual_get_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_RayCastingJob(
    QSharedPointer<Qt3DRender::Render::RayCastingJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Render::RayCastingJob> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Render::RayCastingJob> *ritual_share_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_RayCastingJob(
    Qt3DRender::Render::RayCastingJob *self) {
  return new QSharedPointer<Qt3DRender::Render::RayCastingJob>(self);
}

//  a QSharedPointer<Qt3DRender::Render::RayCastingJob> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_RayCastingJob(
    QSharedPointer<Qt3DRender::Render::RayCastingJob> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderAspectPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderAspectPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderAspectPrivate>());
}
