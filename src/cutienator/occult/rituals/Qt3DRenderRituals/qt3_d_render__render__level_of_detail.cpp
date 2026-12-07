//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/levelofdetail_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/levelofdetail_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>
#include <cstring>
#include <QtCore/QList>

//  A Qt3DRender::Render::LevelOfDetail that Python can take functions over in. Every Qt3DRender::Render::LevelOfDetail
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_LevelOfDetailCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_LevelOfDetail : public Qt3DRender::Render::LevelOfDetail {
public:
  using Qt3DRender::Render::LevelOfDetail::LevelOfDetail;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_LevelOfDetailCall0 call = reinterpret_cast<CuteQt3DRender_Render_LevelOfDetailCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::LevelOfDetail::LevelOfDetail()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LevelOfDetail *ritual_ZN10Qt3DRender6Render13LevelOfDetailC1Ev() {
  return new CuteQt3DRender_Render_LevelOfDetail();
}

//  Qt3DRender::Render::LevelOfDetail::~LevelOfDetail()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13LevelOfDetailD1Ev(
    Qt3DRender::Render::LevelOfDetail *self) {
  delete self;
}

//  void Qt3DRender::Render::LevelOfDetail::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13LevelOfDetail7cleanupEv(
    Qt3DRender::Render::LevelOfDetail *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13LevelOfDetail16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::LevelOfDetail *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DCore::QNodeId Qt3DRender::Render::LevelOfDetail::camera() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render13LevelOfDetail6cameraEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return new Qt3DCore::QNodeId(self->camera());
}

//  int Qt3DRender::Render::LevelOfDetail::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render13LevelOfDetail12currentIndexEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return self->currentIndex();
}

//  QLevelOfDetail::ThresholdType
//      Qt3DRender::Render::LevelOfDetail::thresholdType() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetail::ThresholdType ritual_ZNK10Qt3DRender6Render13LevelOfDetail13thresholdTypeEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return self->thresholdType();
}

//  QList<qreal> Qt3DRender::Render::LevelOfDetail::thresholds() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZNK10Qt3DRender6Render13LevelOfDetail10thresholdsEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return new QList<qreal>(self->thresholds());
}

//  float Qt3DRender::Render::LevelOfDetail::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render13LevelOfDetail6radiusEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return self->radius();
}

//  QVector3D Qt3DRender::Render::LevelOfDetail::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render13LevelOfDetail6centerEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return new QVector3D(self->center());
}

//  bool Qt3DRender::Render::LevelOfDetail::hasBoundingVolumeOverride() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render13LevelOfDetail25hasBoundingVolumeOverrideEv(
    const Qt3DRender::Render::LevelOfDetail *self) {
  return self->hasBoundingVolumeOverride();
}

//  void Qt3DRender::Render::LevelOfDetail::setCurrentIndex(int currentIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13LevelOfDetail15setCurrentIndexEi(
    Qt3DRender::Render::LevelOfDetail *self,
    int currentIndex) {
  self->setCurrentIndex(currentIndex);
}

//  a Python function taken by a CuteQt3DRender_Render_LevelOfDetail, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_LevelOfDetail(
    Qt3DRender::Render::LevelOfDetail *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_LevelOfDetail *>(self)->take(key, call);
}

//  void Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render13LevelOfDetail16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::LevelOfDetail *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  a QList<qreal> a ritual of Qt3DRender::Render::LevelOfDetail gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_LevelOfDetail__QList_qreal(
    QList<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/qlevelofdetailboundingsphere.h>

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::LevelOfDetail::m_camera
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render13LevelOfDetail8m_camera(
    Qt3DRender::Render::LevelOfDetail *self) {
  return &self->m_camera;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::LevelOfDetail::m_camera
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LevelOfDetail8m_camera(
    Qt3DRender::Render::LevelOfDetail *self,
    const Qt3DCore::QNodeId *value) {
  self->m_camera = *value;
}

//  reads the data member int
//      Qt3DRender::Render::LevelOfDetail::m_currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render13LevelOfDetail14m_currentIndex(
    Qt3DRender::Render::LevelOfDetail *self) {
  return self->m_currentIndex;
}

//  writes the data member int
//      Qt3DRender::Render::LevelOfDetail::m_currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LevelOfDetail14m_currentIndex(
    Qt3DRender::Render::LevelOfDetail *self,
    int value) {
  self->m_currentIndex = value;
}

//  reads the data member QLevelOfDetail::ThresholdType
//      Qt3DRender::Render::LevelOfDetail::m_thresholdType
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetail::ThresholdType ritual_get_10Qt3DRender6Render13LevelOfDetail15m_thresholdType(
    Qt3DRender::Render::LevelOfDetail *self) {
  return self->m_thresholdType;
}

//  writes the data member QLevelOfDetail::ThresholdType
//      Qt3DRender::Render::LevelOfDetail::m_thresholdType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LevelOfDetail15m_thresholdType(
    Qt3DRender::Render::LevelOfDetail *self,
    Qt3DRender::QLevelOfDetail::ThresholdType value) {
  self->m_thresholdType = value;
}

//  reads the data member QList<qreal>
//      Qt3DRender::Render::LevelOfDetail::m_thresholds
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_10Qt3DRender6Render13LevelOfDetail12m_thresholds(
    Qt3DRender::Render::LevelOfDetail *self) {
  return &self->m_thresholds;
}

//  writes the data member QList<qreal>
//      Qt3DRender::Render::LevelOfDetail::m_thresholds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LevelOfDetail12m_thresholds(
    Qt3DRender::Render::LevelOfDetail *self,
    const QList<double> *value) {
  self->m_thresholds = *value;
}

//  reads the data member QLevelOfDetailBoundingSphere
//      Qt3DRender::Render::LevelOfDetail::m_volumeOverride
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailBoundingSphere *ritual_get_10Qt3DRender6Render13LevelOfDetail16m_volumeOverride(
    Qt3DRender::Render::LevelOfDetail *self) {
  return &self->m_volumeOverride;
}

//  writes the data member QLevelOfDetailBoundingSphere
//      Qt3DRender::Render::LevelOfDetail::m_volumeOverride
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LevelOfDetail16m_volumeOverride(
    Qt3DRender::Render::LevelOfDetail *self,
    const Qt3DRender::QLevelOfDetailBoundingSphere *value) {
  self->m_volumeOverride = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::LevelOfDetail, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_LevelOfDetail() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::LevelOfDetail>());
}
