//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/renderstates_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::MSAAEnabled that Python can take functions over in. Every Qt3DRender::Render::MSAAEnabled
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_MSAAEnabledCall0)(const void *, const Qt3DRender::QRenderState *, int *);
class CuteQt3DRender_Render_MSAAEnabled : public Qt3DRender::Render::MSAAEnabled {
public:
  using Qt3DRender::Render::MSAAEnabled::MSAAEnabled;
  CuteQt3DRender_Render_MSAAEnabled(const Qt3DRender::Render::MSAAEnabled & other) : Qt3DRender::Render::MSAAEnabled(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render11MSAAEnabled16updatePropertiesEPKNS_12QRenderStateE")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::MSAAEnabled::updateProperties(const
  //      QRenderState *node)
  void updateProperties(const Qt3DRender::QRenderState *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_MSAAEnabledCall0 call = reinterpret_cast<CuteQt3DRender_Render_MSAAEnabledCall0>(taken[0]);
      call(this, node, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::MSAAEnabled::updateProperties(node);
  }
};

//  void Qt3DRender::Render::MSAAEnabled::updateProperties(const QRenderState
//      *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render11MSAAEnabled16updatePropertiesEPKNS_12QRenderStateE(
    Qt3DRender::Render::MSAAEnabled *self,
    const Qt3DRender::QRenderState *node) {
  self->updateProperties(node);
}

//  Qt3DRender::Render::MSAAEnabled::~MSAAEnabled()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render11MSAAEnabledD1Ev(
    Qt3DRender::Render::MSAAEnabled *self) {
  delete self;
}

//  a Python function taken by a CuteQt3DRender_Render_MSAAEnabled, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_MSAAEnabled(
    Qt3DRender::Render::MSAAEnabled *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_MSAAEnabled *>(self)->take(key, call);
}

//  void Qt3DRender::Render::MSAAEnabled::updateProperties(const QRenderState
//      *node)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render11MSAAEnabled16updatePropertiesEPKNS_12QRenderStateE(
    Qt3DRender::Render::MSAAEnabled *self,
    const Qt3DRender::QRenderState *node) {
  self->Qt3DRender::Render::MSAAEnabled::updateProperties(node);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::MSAAEnabled::MSAAEnabled()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MSAAEnabled *ritual_ZN10Qt3DRender6Render11MSAAEnabledC1Ev() {
  return new CuteQt3DRender_Render_MSAAEnabled();
}

//  Qt3DRender::Render::MSAAEnabled::MSAAEnabled(const
//      Qt3DRender::Render::MSAAEnabled &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MSAAEnabled *ritual_ZN10Qt3DRender6Render11MSAAEnabledC1ERKS1_(
    const Qt3DRender::Render::MSAAEnabled *other) {
  return new CuteQt3DRender_Render_MSAAEnabled(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Kept by hand, 2026-12-08: not on Windows, whose linker refused
//  this QMetaType (four horsemen 47950941158): it needs what Qt's
//  library there does not export.
#if !defined(Q_OS_WIN)
//  the QMetaType of Qt3DRender::Render::MSAAEnabled, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_MSAAEnabled() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::MSAAEnabled>());
}
#endif  // !defined(Q_OS_WIN)
