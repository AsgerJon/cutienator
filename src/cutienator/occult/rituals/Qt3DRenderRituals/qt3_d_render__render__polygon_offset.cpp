//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/renderstates_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::PolygonOffset that Python can take functions over in. Every Qt3DRender::Render::PolygonOffset
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_PolygonOffsetCall0)(const void *, const Qt3DRender::QRenderState *, int *);
class CuteQt3DRender_Render_PolygonOffset : public Qt3DRender::Render::PolygonOffset {
public:
  using Qt3DRender::Render::PolygonOffset::PolygonOffset;
  CuteQt3DRender_Render_PolygonOffset(const Qt3DRender::Render::PolygonOffset & other) : Qt3DRender::Render::PolygonOffset(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render13PolygonOffset16updatePropertiesEPKNS_12QRenderStateE")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::PolygonOffset::updateProperties(const
  //      QRenderState *node)
  void updateProperties(const Qt3DRender::QRenderState *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_PolygonOffsetCall0 call = reinterpret_cast<CuteQt3DRender_Render_PolygonOffsetCall0>(taken[0]);
      call(this, node, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::PolygonOffset::updateProperties(node);
  }
};

//  void Qt3DRender::Render::PolygonOffset::updateProperties(const
//      QRenderState *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PolygonOffset16updatePropertiesEPKNS_12QRenderStateE(
    Qt3DRender::Render::PolygonOffset *self,
    const Qt3DRender::QRenderState *node) {
  self->updateProperties(node);
}

//  Qt3DRender::Render::PolygonOffset::~PolygonOffset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13PolygonOffsetD1Ev(
    Qt3DRender::Render::PolygonOffset *self) {
  delete self;
}

//  a Python function taken by a CuteQt3DRender_Render_PolygonOffset, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_PolygonOffset(
    Qt3DRender::Render::PolygonOffset *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_PolygonOffset *>(self)->take(key, call);
}

//  void Qt3DRender::Render::PolygonOffset::updateProperties(const
//      QRenderState *node)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render13PolygonOffset16updatePropertiesEPKNS_12QRenderStateE(
    Qt3DRender::Render::PolygonOffset *self,
    const Qt3DRender::QRenderState *node) {
  self->Qt3DRender::Render::PolygonOffset::updateProperties(node);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::PolygonOffset::PolygonOffset()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PolygonOffset *ritual_ZN10Qt3DRender6Render13PolygonOffsetC1Ev() {
  return new CuteQt3DRender_Render_PolygonOffset();
}

//  Qt3DRender::Render::PolygonOffset::PolygonOffset(const
//      Qt3DRender::Render::PolygonOffset &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PolygonOffset *ritual_ZN10Qt3DRender6Render13PolygonOffsetC1ERKS1_(
    const Qt3DRender::Render::PolygonOffset *other) {
  return new CuteQt3DRender_Render_PolygonOffset(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Kept by hand, 2026-12-08: not on Windows, whose linker refused
//  this QMetaType (four horsemen 47950941158): it needs what Qt's
//  library there does not export.
#if !defined(Q_OS_WIN)
//  the QMetaType of Qt3DRender::Render::PolygonOffset, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PolygonOffset() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PolygonOffset>());
}
#endif  // !defined(Q_OS_WIN)
