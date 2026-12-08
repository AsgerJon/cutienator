//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/effect_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/effect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DRender::Render::Effect that Python can take functions over in. Every Qt3DRender::Render::Effect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_EffectCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_Effect : public Qt3DRender::Render::Effect {
public:
  using Qt3DRender::Render::Effect::Effect;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::Effect::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_EffectCall0 call = reinterpret_cast<CuteQt3DRender_Render_EffectCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::Effect::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::Effect::Effect()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Effect *ritual_ZN10Qt3DRender6Render6EffectC1Ev() {
  return new CuteQt3DRender_Render_Effect();
}

//  Qt3DRender::Render::Effect::~Effect()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6EffectD1Ev(
    Qt3DRender::Render::Effect *self) {
  delete self;
}

//  void Qt3DRender::Render::Effect::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Effect7cleanupEv(
    Qt3DRender::Render::Effect *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::Effect::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Effect16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Effect *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::Effect::appendRenderTechnique(Qt3DCore::QNodeId
//      t)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Effect21appendRenderTechniqueEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::Effect *self,
    const Qt3DCore::QNodeId *t) {
  self->appendRenderTechnique(*t);
}

//  QList<Qt3DCore::QNodeId> Qt3DRender::Render::Effect::techniques() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render6Effect10techniquesEv(
    const Qt3DRender::Render::Effect *self) {
  return new QList<Qt3DCore::QNodeId>(self->techniques());
}

//  QList<Qt3DCore::QNodeId> Qt3DRender::Render::Effect::parameters() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render6Effect10parametersEv(
    const Qt3DRender::Render::Effect *self) {
  return new QList<Qt3DCore::QNodeId>(self->parameters());
}

//  a Python function taken by a CuteQt3DRender_Render_Effect, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_Effect(
    Qt3DRender::Render::Effect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_Effect *>(self)->take(key, call);
}

//  void Qt3DRender::Render::Effect::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render6Effect16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Effect *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Effect::syncFromFrontEnd(frontEnd, firstTime);
}

//  a QList<Qt3DCore::QNodeId> a ritual of Qt3DRender::Render::Effect gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Effect__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/parameterpack_p.h>

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::Effect::m_techniques
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render6Effect12m_techniques(
    Qt3DRender::Render::Effect *self) {
  return &self->m_techniques;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::Effect::m_techniques
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Effect12m_techniques(
    Qt3DRender::Render::Effect *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_techniques = *value;
}

//  reads the data member ParameterPack
//      Qt3DRender::Render::Effect::m_parameterPack
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ParameterPack *ritual_get_10Qt3DRender6Render6Effect15m_parameterPack(
    Qt3DRender::Render::Effect *self) {
  return &self->m_parameterPack;
}

//  writes the data member ParameterPack
//      Qt3DRender::Render::Effect::m_parameterPack
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Effect15m_parameterPack(
    Qt3DRender::Render::Effect *self,
    const Qt3DRender::Render::ParameterPack *value) {
  self->m_parameterPack = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Effect, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Effect() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Effect>());
}
