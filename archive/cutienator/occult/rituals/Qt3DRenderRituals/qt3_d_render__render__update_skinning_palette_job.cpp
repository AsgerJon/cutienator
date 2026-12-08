//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/updateskinningpalettejob_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/updateskinningpalettejob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <QtCore/QList>

//  Only a class built on Qt3DRender::Render::UpdateSkinningPaletteJob may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQt3DRender_Render_UpdateSkinningPaletteJob : Qt3DRender::Render::UpdateSkinningPaletteJob {
  using Qt3DRender::Render::UpdateSkinningPaletteJob::run;
};

//  A Qt3DRender::Render::UpdateSkinningPaletteJob that Python can take functions over in. Every Qt3DRender::Render::UpdateSkinningPaletteJob
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_UpdateSkinningPaletteJobCall0)(const void *, int *);
typedef void (*CuteQt3DRender_Render_UpdateSkinningPaletteJobCall1)(const void *, Qt3DCore::QAspectEngine *, int *);
typedef bool (*CuteQt3DRender_Render_UpdateSkinningPaletteJobCall2)(const void *, int *);
class CuteQt3DRender_Render_UpdateSkinningPaletteJob : public Qt3DRender::Render::UpdateSkinningPaletteJob {
public:
  using Qt3DRender::Render::UpdateSkinningPaletteJob::UpdateSkinningPaletteJob;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob3runEv")) {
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

  //  void Qt3DRender::Render::UpdateSkinningPaletteJob::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_UpdateSkinningPaletteJobCall0 call = reinterpret_cast<CuteQt3DRender_Render_UpdateSkinningPaletteJobCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::UpdateSkinningPaletteJob::run();
  }

  //  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
  void postFrame(Qt3DCore::QAspectEngine *aspectEngine) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Render_UpdateSkinningPaletteJobCall1 call = reinterpret_cast<CuteQt3DRender_Render_UpdateSkinningPaletteJobCall1>(taken[1]);
      call(this, aspectEngine, &handled);
      if (handled) return;
    }
    Qt3DCore::QAspectJob::postFrame(aspectEngine);
  }

  //  bool Qt3DCore::QAspectJob::isRequired()
  bool isRequired() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_Render_UpdateSkinningPaletteJobCall2 call = reinterpret_cast<CuteQt3DRender_Render_UpdateSkinningPaletteJobCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DCore::QAspectJob::isRequired();
  }
};

//  Qt3DRender::Render::UpdateSkinningPaletteJob::UpdateSkinningPaletteJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateSkinningPaletteJob *ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJobC1Ev() {
  return new CuteQt3DRender_Render_UpdateSkinningPaletteJob();
}

//  Qt3DRender::Render::UpdateSkinningPaletteJob::~UpdateSkinningPaletteJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJobD1Ev(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  delete self;
}

//  void Qt3DRender::Render::UpdateSkinningPaletteJob::setRoot(Entity *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJob7setRootEPNS0_6EntityE(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self,
    Qt3DRender::Render::Entity *root) {
  self->setRoot(root);
}

//  void
//      Qt3DRender::Render::UpdateSkinningPaletteJob::setManagers(NodeManager
//      s *nodeManagers)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJob11setManagersEPNS0_12NodeManagersE(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self,
    Qt3DRender::Render::NodeManagers *nodeManagers) {
  self->setManagers(nodeManagers);
}

//  void Qt3DRender::Render::UpdateSkinningPaletteJob::setDirtyJoints(const
//      QList<HJoint> dirtyJoints)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJob14setDirtyJointsE5QListIN8Qt3DCore7QHandleINS0_5JointEEEE(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self,
    const QList<Qt3DRender::Render::HJoint> *dirtyJoints) {
  self->setDirtyJoints(*dirtyJoints);
}

//  void Qt3DRender::Render::UpdateSkinningPaletteJob::clearDirtyJoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJob16clearDirtyJointsEv(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  self->clearDirtyJoints();
}

//  void Qt3DRender::Render::UpdateSkinningPaletteJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UpdateSkinningPaletteJob3runEv(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  self->run();
}

//  a Python function taken by a
//      CuteQt3DRender_Render_UpdateSkinningPaletteJob, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_UpdateSkinningPaletteJob(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_UpdateSkinningPaletteJob *>(self)->take(key, call);
}

//  void Qt3DRender::Render::UpdateSkinningPaletteJob::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render24UpdateSkinningPaletteJob3runEv(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  static_cast<OwnQt3DRender_Render_UpdateSkinningPaletteJob *>(self)->OwnQt3DRender_Render_UpdateSkinningPaletteJob::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member NodeManagers *
//      Qt3DRender::Render::UpdateSkinningPaletteJob::m_nodeManagers
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render24UpdateSkinningPaletteJob14m_nodeManagers(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  return self->m_nodeManagers;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::UpdateSkinningPaletteJob::m_nodeManagers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render24UpdateSkinningPaletteJob14m_nodeManagers(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_nodeManagers = value;
}

//  reads the data member Entity *
//      Qt3DRender::Render::UpdateSkinningPaletteJob::m_root
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Entity *ritual_get_10Qt3DRender6Render24UpdateSkinningPaletteJob6m_root(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self) {
  return self->m_root;
}

//  writes the data member Entity *
//      Qt3DRender::Render::UpdateSkinningPaletteJob::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render24UpdateSkinningPaletteJob6m_root(
    Qt3DRender::Render::UpdateSkinningPaletteJob *self,
    Qt3DRender::Render::Entity *value) {
  self->m_root = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::UpdateSkinningPaletteJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_UpdateSkinningPaletteJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::UpdateSkinningPaletteJob>());
}
