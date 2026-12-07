//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/nodraw_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/nodraw_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::NoDraw that Python can take functions over in. Every Qt3DRender::Render::NoDraw
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_NoDrawCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_NoDraw : public Qt3DRender::Render::NoDraw {
public:
  using Qt3DRender::Render::NoDraw::NoDraw;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_NoDrawCall0 call = reinterpret_cast<CuteQt3DRender_Render_NoDrawCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::NoDraw::NoDraw()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NoDraw *ritual_ZN10Qt3DRender6Render6NoDrawC1Ev() {
  return new CuteQt3DRender_Render_NoDraw();
}

//  Qt3DRender::Render::NoDraw::~NoDraw()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6NoDrawD1Ev(
    Qt3DRender::Render::NoDraw *self) {
  delete self;
}

//  a Python function taken by a CuteQt3DRender_Render_NoDraw, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_NoDraw(
    Qt3DRender::Render::NoDraw *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_NoDraw *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::NoDraw, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_NoDraw() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::NoDraw>());
}
