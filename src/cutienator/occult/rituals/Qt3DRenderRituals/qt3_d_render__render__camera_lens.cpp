//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/cameralens_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: Qt's 'Matrix4x4' is the SSE class
//  Qt3DCore::Matrix4x4_SSE where __SSE2__ is defined and QMatrix4x4
//  elsewhere (the compiler refused a QMatrix4x4 made from the SSE
//  class); the ritual hands the alias 'Matrix4x4', as Qt writes it, so
//  that it is right for both. Kept as it is when the generator runs
//  again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/cameralens_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <cstring>

//  A Qt3DRender::Render::CameraLens that Python can take functions over in. Every Qt3DRender::Render::CameraLens
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_CameraLensCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_CameraLens : public Qt3DRender::Render::CameraLens {
public:
  using Qt3DRender::Render::CameraLens::CameraLens;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::CameraLens::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_CameraLensCall0 call = reinterpret_cast<CuteQt3DRender_Render_CameraLensCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::CameraLens::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Matrix4x4 Qt3DRender::Render::CameraLens::projection() const
extern "C" Q_DECL_EXPORT
Matrix4x4 *ritual_ZNK10Qt3DRender6Render10CameraLens10projectionEv(
    const Qt3DRender::Render::CameraLens *self) {
  return new Matrix4x4(self->projection());
}

//  float Qt3DRender::Render::CameraLens::exposure() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render10CameraLens8exposureEv(
    const Qt3DRender::Render::CameraLens *self) {
  return self->exposure();
}

//  a Python function taken by a CuteQt3DRender_Render_CameraLens, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_CameraLens(
    Qt3DRender::Render::CameraLens *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_CameraLens *>(self)->take(key, call);
}

//  void Qt3DRender::Render::CameraLens::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render10CameraLens16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::CameraLens *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::CameraLens::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qcameralens_p.h>

//  reads the data member QRenderAspect *
//      Qt3DRender::Render::CameraLens::m_renderAspect
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_get_10Qt3DRender6Render10CameraLens14m_renderAspect(
    Qt3DRender::Render::CameraLens *self) {
  return self->m_renderAspect;
}

//  writes the data member QRenderAspect *
//      Qt3DRender::Render::CameraLens::m_renderAspect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10CameraLens14m_renderAspect(
    Qt3DRender::Render::CameraLens *self,
    Qt3DRender::QRenderAspect *value) {
  self->m_renderAspect = value;
}

//  reads the data member CameraLensRequest
//      Qt3DRender::Render::CameraLens::m_pendingViewAllRequest
extern "C" Q_DECL_EXPORT
Qt3DRender::CameraLensRequest *ritual_get_10Qt3DRender6Render10CameraLens23m_pendingViewAllRequest(
    Qt3DRender::Render::CameraLens *self) {
  return &self->m_pendingViewAllRequest;
}

//  writes the data member CameraLensRequest
//      Qt3DRender::Render::CameraLens::m_pendingViewAllRequest
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10CameraLens23m_pendingViewAllRequest(
    Qt3DRender::Render::CameraLens *self,
    const Qt3DRender::CameraLensRequest *value) {
  self->m_pendingViewAllRequest = *value;
}

//  reads the data member Matrix4x4
//      Qt3DRender::Render::CameraLens::m_projection
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render10CameraLens12m_projection(
    Qt3DRender::Render::CameraLens *self) {
  return new QMatrix4x4([](const auto &member) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QMatrix4x4>) {
      return member;
    } else {
      return member.toQMatrix4x4();
    }
  }(self->m_projection));
}

//  writes the data member Matrix4x4
//      Qt3DRender::Render::CameraLens::m_projection
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10CameraLens12m_projection(
    Qt3DRender::Render::CameraLens *self,
    const QMatrix4x4 *value) {
  self->m_projection = decltype(self->m_projection)(*value);
}

//  reads the data member float Qt3DRender::Render::CameraLens::m_exposure
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render10CameraLens10m_exposure(
    Qt3DRender::Render::CameraLens *self) {
  return self->m_exposure;
}

//  writes the data member float Qt3DRender::Render::CameraLens::m_exposure
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10CameraLens10m_exposure(
    Qt3DRender::Render::CameraLens *self,
    float value) {
  self->m_exposure = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <Qt3DRender/private/sphere_p.h>
#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::Render::CameraLens::CameraLens()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CameraLens *ritual_ZN10Qt3DRender6Render10CameraLensC1Ev() {
  return new CuteQt3DRender_Render_CameraLens();
}

//  void Qt3DRender::Render::CameraLens::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens7cleanupEv(
    Qt3DRender::Render::CameraLens *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::CameraLens::setRenderAspect(QRenderAspect
//      *renderAspect)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens15setRenderAspectEPNS_13QRenderAspectE(
    Qt3DRender::Render::CameraLens *self,
    Qt3DRender::QRenderAspect *renderAspect) {
  self->setRenderAspect(renderAspect);
}

//  Matrix4x4 Qt3DRender::Render::CameraLens::viewMatrix(const Matrix4x4
//      &worldTransform)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZN10Qt3DRender6Render10CameraLens10viewMatrixERK10QMatrix4x4(
    Qt3DRender::Render::CameraLens *self,
    const QMatrix4x4 *worldTransform) {
  return new QMatrix4x4([](const auto &value) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QMatrix4x4>) {
      return value;
    } else {
      return value.toQMatrix4x4();
    }
  }(self->viewMatrix(Matrix4x4(*worldTransform))));
}

//  void Qt3DRender::Render::CameraLens::setProjection(const Matrix4x4
//      &projection)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens13setProjectionERK10QMatrix4x4(
    Qt3DRender::Render::CameraLens *self,
    const QMatrix4x4 *projection) {
  self->setProjection(Matrix4x4(*projection));
}

//  void Qt3DRender::Render::CameraLens::setExposure(float exposure)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens11setExposureEf(
    Qt3DRender::Render::CameraLens *self,
    float exposure) {
  self->setExposure(exposure);
}

//  void Qt3DRender::Render::CameraLens::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::CameraLens *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::CameraLens::processViewAllResult(Qt3DCore::QAspe
//      ctManager *aspectManager, const Sphere &sphere, Qt3DCore::QNodeId
//      commandId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens20processViewAllResultEPN8Qt3DCore14QAspectManagerERKNS0_6SphereENS2_7QNodeIdE(
    Qt3DRender::Render::CameraLens *self,
    Qt3DCore::QAspectManager *aspectManager,
    const Qt3DRender::Render::Sphere *sphere,
    const Qt3DCore::QNodeId *commandId) {
  self->processViewAllResult(aspectManager, *sphere, *commandId);
}

//  void Qt3DRender::Render::CameraLens::computeSceneBoundingVolume(Qt3DCore:
//      :QNodeId entityId, Qt3DCore::QNodeId cameraId, Qt3DCore::QNodeId
//      requestId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLens26computeSceneBoundingVolumeEN8Qt3DCore7QNodeIdES3_S3_(
    Qt3DRender::Render::CameraLens *self,
    const Qt3DCore::QNodeId *entityId,
    const Qt3DCore::QNodeId *cameraId,
    const Qt3DCore::QNodeId *requestId) {
  self->computeSceneBoundingVolume(*entityId, *cameraId, *requestId);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::CameraLens::~CameraLens()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10CameraLensD1Ev(
    Qt3DRender::Render::CameraLens *self) {
  delete self;
}

//  bool Qt3DRender::Render::CameraLens::viewMatrixForCamera(EntityManager
//      *manager, Qt3DCore::QNodeId cameraId, Matrix4x4 &viewMatrix,
//      Matrix4x4 &projectionMatrix)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render10CameraLens19viewMatrixForCameraEPNS0_13EntityManagerEN8Qt3DCore7QNodeIdER10QMatrix4x4S7_(
    Qt3DRender::Render::EntityManager *manager,
    const Qt3DCore::QNodeId *cameraId,
    Matrix4x4 *viewMatrix,
    Matrix4x4 *projectionMatrix) {
  return Qt3DRender::Render::CameraLens::viewMatrixForCamera(
      manager,
      *cameraId,
      *viewMatrix,
      *projectionMatrix);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::CameraLens, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_CameraLens() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::CameraLens>());
}
