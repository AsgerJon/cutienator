//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/resourceaccessor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/resourceaccessor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>

//  A Qt3DRender::Render::RenderBackendResourceAccessor that Python can take functions over in. Every Qt3DRender::Render::RenderBackendResourceAccessor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQt3DRender_Render_RenderBackendResourceAccessorCall0)(const void *, int, const Qt3DCore::QNodeId *, void **, QMutex **, int *);
class CuteQt3DRender_Render_RenderBackendResourceAccessor : public Qt3DRender::Render::RenderBackendResourceAccessor {
public:
  using Qt3DRender::Render::RenderBackendResourceAccessor::RenderBackendResourceAccessor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render29RenderBackendResourceAccessor14accessResourceENS1_12ResourceTypeEN8Qt3DCore7QNodeIdEPPvPP6QMutex")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  bool Qt3DRender::Render::RenderBackendResourceAccessor::accessResourc
  //      e(ResourceType type, Qt3DCore::QNodeId nodeId, void **handle,
  //      QMutex **lock)
  bool accessResource(
      Qt3DRender::Render::RenderBackendResourceAccessor::ResourceType type,
      Qt3DCore::QNodeId nodeId,
      void **handle,
      QMutex **lock) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_RenderBackendResourceAccessorCall0 cuteCall = reinterpret_cast<CuteQt3DRender_Render_RenderBackendResourceAccessorCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(type), &nodeId, handle, lock, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
};

//  Qt3DRender::Render::RenderBackendResourceAccessor::~RenderBackendResource
//      Accessor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render29RenderBackendResourceAccessorD1Ev(
    Qt3DRender::Render::RenderBackendResourceAccessor *self) {
  delete self;
}

//  bool Qt3DRender::Render::RenderBackendResourceAccessor::accessResource(Re
//      sourceType type, Qt3DCore::QNodeId nodeId, void **handle, QMutex
//      **lock)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render29RenderBackendResourceAccessor14accessResourceENS1_12ResourceTypeEN8Qt3DCore7QNodeIdEPPvPP6QMutex(
    Qt3DRender::Render::RenderBackendResourceAccessor *self,
    Qt3DRender::Render::RenderBackendResourceAccessor::ResourceType type,
    const Qt3DCore::QNodeId *nodeId,
    void **handle,
    QMutex **lock) {
  return self->accessResource(type, *nodeId, handle, lock);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Qt3DRender::Render::RenderBackendResourceAccessor::RenderBackendResourceA
//      ccessor()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderBackendResourceAccessor *ritual_ZN10Qt3DRender6Render29RenderBackendResourceAccessorC1Ev() {
  return new CuteQt3DRender_Render_RenderBackendResourceAccessor();
}

//  a Python function taken by a
//      CuteQt3DRender_Render_RenderBackendResourceAccessor, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_RenderBackendResourceAccessor(
    Qt3DRender::Render::RenderBackendResourceAccessor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_RenderBackendResourceAccessor *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::Render::RenderBackendResourceAccessor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_RenderBackendResourceAccessor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::RenderBackendResourceAccessor>());
}
