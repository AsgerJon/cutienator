//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/memorybarrier_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/memorybarrier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::MemoryBarrier that Python can take functions over in. Every Qt3DRender::Render::MemoryBarrier
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_MemoryBarrierCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_MemoryBarrier : public Qt3DRender::Render::MemoryBarrier {
public:
  using Qt3DRender::Render::MemoryBarrier::MemoryBarrier;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::MemoryBarrier::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_MemoryBarrierCall0 call = reinterpret_cast<CuteQt3DRender_Render_MemoryBarrierCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::MemoryBarrier::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::MemoryBarrier::MemoryBarrier()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MemoryBarrier *ritual_ZN10Qt3DRender6Render13MemoryBarrierC1Ev() {
  return new CuteQt3DRender_Render_MemoryBarrier();
}

//  Qt3DRender::Render::MemoryBarrier::~MemoryBarrier()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13MemoryBarrierD1Ev(
    Qt3DRender::Render::MemoryBarrier *self) {
  delete self;
}

//  QMemoryBarrier::Operations
//      Qt3DRender::Render::MemoryBarrier::waitOperations() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render13MemoryBarrier14waitOperationsEv(
    const Qt3DRender::Render::MemoryBarrier *self) {
  return static_cast<int>(self->waitOperations().toInt());
}

//  void Qt3DRender::Render::MemoryBarrier::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13MemoryBarrier16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::MemoryBarrier *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  a Python function taken by a CuteQt3DRender_Render_MemoryBarrier, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_MemoryBarrier(
    Qt3DRender::Render::MemoryBarrier *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_MemoryBarrier *>(self)->take(key, call);
}

//  void Qt3DRender::Render::MemoryBarrier::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render13MemoryBarrier16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::MemoryBarrier *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::MemoryBarrier::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QMemoryBarrier::Operations
//      Qt3DRender::Render::MemoryBarrier::m_waitOperations
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render13MemoryBarrier16m_waitOperations(
    Qt3DRender::Render::MemoryBarrier *self) {
  return static_cast<int>(self->m_waitOperations.toInt());
}

//  writes the data member QMemoryBarrier::Operations
//      Qt3DRender::Render::MemoryBarrier::m_waitOperations
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13MemoryBarrier16m_waitOperations(
    Qt3DRender::Render::MemoryBarrier *self,
    int value) {
  self->m_waitOperations = QFlags<Qt3DRender::QMemoryBarrier::Operation>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::MemoryBarrier, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_MemoryBarrier() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::MemoryBarrier>());
}
