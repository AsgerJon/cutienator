//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/abstractpickingjob_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/abstractpickingjob_p.h>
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
