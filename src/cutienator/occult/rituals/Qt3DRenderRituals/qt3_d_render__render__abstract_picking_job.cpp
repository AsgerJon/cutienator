//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/abstractpickingjob_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/abstractpickingjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::AbstractPickingJob that Python can take functions over in. Every Qt3DRender::Render::AbstractPickingJob
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQt3DRender_Render_AbstractPickingJobCall0)(const void *, int *);
typedef void (*CuteQt3DRender_Render_AbstractPickingJobCall1)(const void *, Qt3DCore::QAspectEngine *, int *);
typedef bool (*CuteQt3DRender_Render_AbstractPickingJobCall2)(const void *, int *);
class CuteQt3DRender_Render_AbstractPickingJob : public Qt3DRender::Render::AbstractPickingJob {
public:
  using Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render18AbstractPickingJob9runHelperEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob10isRequiredEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool Qt3DRender::Render::AbstractPickingJob::runHelper()
  bool runHelper() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_AbstractPickingJobCall0 call = reinterpret_cast<CuteQt3DRender_Render_AbstractPickingJobCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
  void postFrame(Qt3DCore::QAspectEngine *aspectEngine) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Render_AbstractPickingJobCall1 call = reinterpret_cast<CuteQt3DRender_Render_AbstractPickingJobCall1>(taken[1]);
      call(this, aspectEngine, &handled);
      if (handled) return;
    }
    Qt3DCore::QAspectJob::postFrame(aspectEngine);
  }

  //  bool Qt3DCore::QAspectJob::isRequired()
  bool isRequired() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_Render_AbstractPickingJobCall2 call = reinterpret_cast<CuteQt3DRender_Render_AbstractPickingJobCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DCore::QAspectJob::isRequired();
  }
};

//  bool Qt3DRender::Render::AbstractPickingJob::runHelper()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render18AbstractPickingJob9runHelperEv(
    Qt3DRender::Render::AbstractPickingJob *self) {
  return self->runHelper();
}

//  a Python function taken by a CuteQt3DRender_Render_AbstractPickingJob,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_AbstractPickingJob(
    Qt3DRender::Render::AbstractPickingJob *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_AbstractPickingJob *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member NodeManagers *
//      Qt3DRender::Render::AbstractPickingJob::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render18AbstractPickingJob9m_manager(
    Qt3DRender::Render::AbstractPickingJob *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::AbstractPickingJob::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18AbstractPickingJob9m_manager(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member Entity *
//      Qt3DRender::Render::AbstractPickingJob::m_node
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Entity *ritual_get_10Qt3DRender6Render18AbstractPickingJob6m_node(
    Qt3DRender::Render::AbstractPickingJob *self) {
  return self->m_node;
}

//  writes the data member Entity *
//      Qt3DRender::Render::AbstractPickingJob::m_node
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18AbstractPickingJob6m_node(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::Entity *value) {
  self->m_node = value;
}

//  reads the data member FrameGraphNode *
//      Qt3DRender::Render::AbstractPickingJob::m_frameGraphRoot
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode *ritual_get_10Qt3DRender6Render18AbstractPickingJob16m_frameGraphRoot(
    Qt3DRender::Render::AbstractPickingJob *self) {
  return self->m_frameGraphRoot;
}

//  writes the data member FrameGraphNode *
//      Qt3DRender::Render::AbstractPickingJob::m_frameGraphRoot
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18AbstractPickingJob16m_frameGraphRoot(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::FrameGraphNode *value) {
  self->m_frameGraphRoot = value;
}

//  reads the data member RenderSettings *
//      Qt3DRender::Render::AbstractPickingJob::m_renderSettings
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderSettings *ritual_get_10Qt3DRender6Render18AbstractPickingJob16m_renderSettings(
    Qt3DRender::Render::AbstractPickingJob *self) {
  return self->m_renderSettings;
}

//  writes the data member RenderSettings *
//      Qt3DRender::Render::AbstractPickingJob::m_renderSettings
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18AbstractPickingJob16m_renderSettings(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::RenderSettings *value) {
  self->m_renderSettings = value;
}

//  reads the data member bool
//      Qt3DRender::Render::AbstractPickingJob::m_oneEnabledAtLeast
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render18AbstractPickingJob19m_oneEnabledAtLeast(
    Qt3DRender::Render::AbstractPickingJob *self) {
  return self->m_oneEnabledAtLeast;
}

//  writes the data member bool
//      Qt3DRender::Render::AbstractPickingJob::m_oneEnabledAtLeast
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18AbstractPickingJob19m_oneEnabledAtLeast(
    Qt3DRender::Render::AbstractPickingJob *self,
    bool value) {
  self->m_oneEnabledAtLeast = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qpoint.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qrect.h>
#include <Qt3DRender/private/qray3d_p.h>
#include <QtCore/qsize.h>
#include <Qt3DRender/private/pickboundingvolumeutils_p.h>

//  Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractPickingJob *ritual_ZN10Qt3DRender6Render18AbstractPickingJobC1Ev() {
  return new CuteQt3DRender_Render_AbstractPickingJob();
}

//  void Qt3DRender::Render::AbstractPickingJob::setRoot(Entity *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18AbstractPickingJob7setRootEPNS0_6EntityE(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::Entity *root) {
  self->setRoot(root);
}

//  void
//      Qt3DRender::Render::AbstractPickingJob::setFrameGraphRoot(FrameGraphN
//      ode *frameGraphRoot)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18AbstractPickingJob17setFrameGraphRootEPNS0_14FrameGraphNodeE(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::FrameGraphNode *frameGraphRoot) {
  self->setFrameGraphRoot(frameGraphRoot);
}

//  void
//      Qt3DRender::Render::AbstractPickingJob::setRenderSettings(RenderSetti
//      ngs *settings)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18AbstractPickingJob17setRenderSettingsEPNS0_14RenderSettingsE(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::RenderSettings *settings) {
  self->setRenderSettings(settings);
}

//  void Qt3DRender::Render::AbstractPickingJob::setManagers(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18AbstractPickingJob11setManagersEPNS0_12NodeManagersE(
    Qt3DRender::Render::AbstractPickingJob *self,
    Qt3DRender::Render::NodeManagers *manager) {
  self->setManagers(manager);
}

//  RayCasting::QRay3D
//      Qt3DRender::Render::AbstractPickingJob::intersectionRay(const QPoint
//      &pos, const Matrix4x4 &viewMatrix, const Matrix4x4 &projectionMatrix,
//      const QRect &viewport)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZN10Qt3DRender6Render18AbstractPickingJob15intersectionRayERK6QPointRK10QMatrix4x4S7_RK5QRect(
    const QPoint *pos,
    const QMatrix4x4 *viewMatrix,
    const QMatrix4x4 *projectionMatrix,
    const QRect *viewport) {
  return new Qt3DRender::RayCasting::QRay3D(
      Qt3DRender::Render::AbstractPickingJob::intersectionRay(
          *pos,
          Matrix4x4(*viewMatrix),
          Matrix4x4(*projectionMatrix),
          *viewport));
}

//  Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob(Qt3DCore::QAsp
//      ectJobPrivate &dd)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractPickingJob *ritual_ZN10Qt3DRender6Render18AbstractPickingJobC1ERN8Qt3DCore17QAspectJobPrivateE(
    Qt3DCore::QAspectJobPrivate *dd) {
  return new CuteQt3DRender_Render_AbstractPickingJob(*dd);
}

//  void Qt3DRender::Render::AbstractPickingJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18AbstractPickingJob3runEv(
    Qt3DRender::Render::AbstractPickingJob *self) {
  self->run();
}

//  QRect Qt3DRender::Render::AbstractPickingJob::windowViewport(const QSize
//      &area, const QRectF &relativeViewport) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK10Qt3DRender6Render18AbstractPickingJob14windowViewportERK5QSizeRK6QRectF(
    const Qt3DRender::Render::AbstractPickingJob *self,
    const QSize *area,
    const QRectF *relativeViewport) {
  return new QRect(self->windowViewport(*area, *relativeViewport));
}

//  RayCasting::QRay3D
//      Qt3DRender::Render::AbstractPickingJob::rayForViewportAndCamera(const
//      PickingUtils::ViewportCameraAreaDetails &vca, QObject *eventSource,
//      const QPoint &pos) const
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZNK10Qt3DRender6Render18AbstractPickingJob23rayForViewportAndCameraERKNS0_12PickingUtils25ViewportCameraAreaDetailsEP7QObjectRK6QPoint(
    const Qt3DRender::Render::AbstractPickingJob *self,
    const Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *vca,
    QObject *eventSource,
    const QPoint *pos) {
  return new Qt3DRender::RayCasting::QRay3D(
      self->rayForViewportAndCamera(
          *vca,
          eventSource,
          *pos));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::AbstractPickingJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_AbstractPickingJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::AbstractPickingJob>());
}
