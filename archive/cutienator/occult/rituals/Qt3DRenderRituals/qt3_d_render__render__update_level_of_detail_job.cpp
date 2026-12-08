//  Written by hand on 2026-11-25 from
//  Qt3DRender/6.12.0/Qt3DRender/private/updatelevelofdetailjob_p.h, Qt
//  6.12.0, from Qt's source. Kept as it is when the generator runs
//  again. Left out: d_func() (the private class is only declared where
//  the header is read, so it cannot be named).
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/updatelevelofdetailjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::UpdateLevelOfDetailJob that Python can take
//      functions over in. Every Qt3DRender::Render::UpdateLevelOfDetailJob
//      Python makes is one. Each function below asks the Python function
//      handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_UpdateLevelOfDetailJobCall0)(const void *, Qt3DCore::QAspectEngine *, int *);
typedef bool (*CuteQt3DRender_Render_UpdateLevelOfDetailJobCall1)(const void *, int *);
class CuteQt3DRender_Render_UpdateLevelOfDetailJob : public Qt3DRender::Render::UpdateLevelOfDetailJob {
public:
  using Qt3DRender::Render::UpdateLevelOfDetailJob::UpdateLevelOfDetailJob;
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
      CuteQt3DRender_Render_UpdateLevelOfDetailJobCall0 call = reinterpret_cast<CuteQt3DRender_Render_UpdateLevelOfDetailJobCall0>(taken[0]);
      call(this, aspectEngine, &handled);
      if (handled) return;
    }
    Qt3DCore::QAspectJob::postFrame(aspectEngine);
  }

  //  bool Qt3DCore::QAspectJob::isRequired()
  bool isRequired() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Render_UpdateLevelOfDetailJobCall1 call = reinterpret_cast<CuteQt3DRender_Render_UpdateLevelOfDetailJobCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DCore::QAspectJob::isRequired();
  }
};

//  Qt3DRender::Render::UpdateLevelOfDetailJob::UpdateLevelOfDetailJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateLevelOfDetailJob *ritual_ZN10Qt3DRender6Render22UpdateLevelOfDetailJobC1Ev() {
  return new CuteQt3DRender_Render_UpdateLevelOfDetailJob();
}

//  Qt3DRender::Render::UpdateLevelOfDetailJob::~UpdateLevelOfDetailJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22UpdateLevelOfDetailJobD1Ev(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  delete self;
}

//  void Qt3DRender::Render::UpdateLevelOfDetailJob::setManagers(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22UpdateLevelOfDetailJob11setManagersEPNS0_12NodeManagersE(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    Qt3DRender::Render::NodeManagers *manager) {
  self->setManagers(manager);
}

//  void
//      Qt3DRender::Render::UpdateLevelOfDetailJob::setFrameGraphRoot(FrameGraphNode
//      *frameGraphRoot)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22UpdateLevelOfDetailJob17setFrameGraphRootEPNS0_14FrameGraphNodeE(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    Qt3DRender::Render::FrameGraphNode *frameGraphRoot) {
  self->setFrameGraphRoot(frameGraphRoot);
}

//  void Qt3DRender::Render::UpdateLevelOfDetailJob::setRoot(Entity *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22UpdateLevelOfDetailJob7setRootEPNS0_6EntityE(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    Qt3DRender::Render::Entity *root) {
  self->setRoot(root);
}

//  NodeManagers *Qt3DRender::Render::UpdateLevelOfDetailJob::managers()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers * ritual_ZNK10Qt3DRender6Render22UpdateLevelOfDetailJob8managersEv(
    const Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return self->managers();
}

//  Entity *Qt3DRender::Render::UpdateLevelOfDetailJob::root() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Entity * ritual_ZNK10Qt3DRender6Render22UpdateLevelOfDetailJob4rootEv(
    const Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return self->root();
}

//  void Qt3DRender::Render::UpdateLevelOfDetailJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22UpdateLevelOfDetailJob3runEv(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  self->run();
}

//  a Python function taken by a
//      CuteQt3DRender_Render_UpdateLevelOfDetailJob, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_UpdateLevelOfDetailJob(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_UpdateLevelOfDetailJob *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member NodeManagers *
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render22UpdateLevelOfDetailJob9m_manager(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22UpdateLevelOfDetailJob9m_manager(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member FrameGraphNode *
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_frameGraphRoot
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphNode *ritual_get_10Qt3DRender6Render22UpdateLevelOfDetailJob16m_frameGraphRoot(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return self->m_frameGraphRoot;
}

//  writes the data member FrameGraphNode *
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_frameGraphRoot
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22UpdateLevelOfDetailJob16m_frameGraphRoot(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    Qt3DRender::Render::FrameGraphNode *value) {
  self->m_frameGraphRoot = value;
}

//  reads the data member Entity *
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_root
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Entity *ritual_get_10Qt3DRender6Render22UpdateLevelOfDetailJob6m_root(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return self->m_root;
}

//  writes the data member Entity *
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22UpdateLevelOfDetailJob6m_root(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    Qt3DRender::Render::Entity *value) {
  self->m_root = value;
}

//  reads the data member double
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_filterValue
extern "C" Q_DECL_EXPORT
double ritual_get_10Qt3DRender6Render22UpdateLevelOfDetailJob13m_filterValue(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self) {
  return self->m_filterValue;
}

//  writes the data member double
//      Qt3DRender::Render::UpdateLevelOfDetailJob::m_filterValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22UpdateLevelOfDetailJob13m_filterValue(
    Qt3DRender::Render::UpdateLevelOfDetailJob *self,
    double value) {
  self->m_filterValue = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::UpdateLevelOfDetailJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_UpdateLevelOfDetailJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::UpdateLevelOfDetailJob>());
}
