//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/computecommand_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/computecommand_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::ComputeCommand that Python can take functions over in. Every Qt3DRender::Render::ComputeCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_ComputeCommandCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_ComputeCommand : public Qt3DRender::Render::ComputeCommand {
public:
  using Qt3DRender::Render::ComputeCommand::ComputeCommand;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::ComputeCommand::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_ComputeCommandCall0 call = reinterpret_cast<CuteQt3DRender_Render_ComputeCommandCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::ComputeCommand::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::ComputeCommand::ComputeCommand()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ComputeCommand *ritual_ZN10Qt3DRender6Render14ComputeCommandC1Ev() {
  return new CuteQt3DRender_Render_ComputeCommand();
}

//  Qt3DRender::Render::ComputeCommand::~ComputeCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14ComputeCommandD1Ev(
    Qt3DRender::Render::ComputeCommand *self) {
  delete self;
}

//  void Qt3DRender::Render::ComputeCommand::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14ComputeCommand7cleanupEv(
    Qt3DRender::Render::ComputeCommand *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::ComputeCommand::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14ComputeCommand16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ComputeCommand *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  int Qt3DRender::Render::ComputeCommand::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render14ComputeCommand1xEv(
    const Qt3DRender::Render::ComputeCommand *self) {
  return self->x();
}

//  int Qt3DRender::Render::ComputeCommand::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render14ComputeCommand1yEv(
    const Qt3DRender::Render::ComputeCommand *self) {
  return self->y();
}

//  int Qt3DRender::Render::ComputeCommand::z() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render14ComputeCommand1zEv(
    const Qt3DRender::Render::ComputeCommand *self) {
  return self->z();
}

//  int Qt3DRender::Render::ComputeCommand::frameCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render14ComputeCommand10frameCountEv(
    const Qt3DRender::Render::ComputeCommand *self) {
  return self->frameCount();
}

//  QComputeCommand::RunType Qt3DRender::Render::ComputeCommand::runType()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QComputeCommand::RunType ritual_ZNK10Qt3DRender6Render14ComputeCommand7runTypeEv(
    const Qt3DRender::Render::ComputeCommand *self) {
  return self->runType();
}

//  void Qt3DRender::Render::ComputeCommand::updateFrameCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14ComputeCommand16updateFrameCountEv(
    Qt3DRender::Render::ComputeCommand *self) {
  self->updateFrameCount();
}

//  bool Qt3DRender::Render::ComputeCommand::hasReachedFrameCount() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render14ComputeCommand20hasReachedFrameCountEv(
    const Qt3DRender::Render::ComputeCommand *self) {
  return self->hasReachedFrameCount();
}

//  void Qt3DRender::Render::ComputeCommand::resetHasReachedFrameCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14ComputeCommand25resetHasReachedFrameCountEv(
    Qt3DRender::Render::ComputeCommand *self) {
  self->resetHasReachedFrameCount();
}

//  a Python function taken by a CuteQt3DRender_Render_ComputeCommand, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_ComputeCommand(
    Qt3DRender::Render::ComputeCommand *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_ComputeCommand *>(self)->take(key, call);
}

//  void Qt3DRender::Render::ComputeCommand::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render14ComputeCommand16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ComputeCommand *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::ComputeCommand::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      Qt3DRender::Render::ComputeCommand::m_frameCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render14ComputeCommand12m_frameCount(
    Qt3DRender::Render::ComputeCommand *self) {
  return self->m_frameCount;
}

//  writes the data member int
//      Qt3DRender::Render::ComputeCommand::m_frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14ComputeCommand12m_frameCount(
    Qt3DRender::Render::ComputeCommand *self,
    int value) {
  self->m_frameCount = value;
}

//  reads the data member QComputeCommand::RunType
//      Qt3DRender::Render::ComputeCommand::m_runType
extern "C" Q_DECL_EXPORT
Qt3DRender::QComputeCommand::RunType ritual_get_10Qt3DRender6Render14ComputeCommand9m_runType(
    Qt3DRender::Render::ComputeCommand *self) {
  return self->m_runType;
}

//  writes the data member QComputeCommand::RunType
//      Qt3DRender::Render::ComputeCommand::m_runType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14ComputeCommand9m_runType(
    Qt3DRender::Render::ComputeCommand *self,
    Qt3DRender::QComputeCommand::RunType value) {
  self->m_runType = value;
}

//  reads the data member bool
//      Qt3DRender::Render::ComputeCommand::m_hasReachedFrameCount
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render14ComputeCommand22m_hasReachedFrameCount(
    Qt3DRender::Render::ComputeCommand *self) {
  return self->m_hasReachedFrameCount;
}

//  writes the data member bool
//      Qt3DRender::Render::ComputeCommand::m_hasReachedFrameCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14ComputeCommand22m_hasReachedFrameCount(
    Qt3DRender::Render::ComputeCommand *self,
    bool value) {
  self->m_hasReachedFrameCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ComputeCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ComputeCommand() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ComputeCommand>());
}
