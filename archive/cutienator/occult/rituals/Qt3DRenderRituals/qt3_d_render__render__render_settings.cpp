//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/rendersettings_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/rendersettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qstring.h>

//  Qt3DRender::Render::RenderSettings::RenderSettings()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderSettings *ritual_ZN10Qt3DRender6Render14RenderSettingsC1Ev() {
  return new Qt3DRender::Render::RenderSettings();
}

//  void Qt3DRender::Render::RenderSettings::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14RenderSettings16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::RenderSettings *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DCore::QNodeId
//      Qt3DRender::Render::RenderSettings::activeFrameGraphID() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render14RenderSettings18activeFrameGraphIDEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return new Qt3DCore::QNodeId(self->activeFrameGraphID());
}

//  QRenderSettings::RenderPolicy
//      Qt3DRender::Render::RenderSettings::renderPolicy() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSettings::RenderPolicy ritual_ZNK10Qt3DRender6Render14RenderSettings12renderPolicyEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return self->renderPolicy();
}

//  QPickingSettings::PickMethod
//      Qt3DRender::Render::RenderSettings::pickMethod() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickMethod ritual_ZNK10Qt3DRender6Render14RenderSettings10pickMethodEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return self->pickMethod();
}

//  QPickingSettings::PickResultMode
//      Qt3DRender::Render::RenderSettings::pickResultMode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickResultMode ritual_ZNK10Qt3DRender6Render14RenderSettings14pickResultModeEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return self->pickResultMode();
}

//  QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::Render::RenderSettings::faceOrientationPickingMode()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::FaceOrientationPickingMode ritual_ZNK10Qt3DRender6Render14RenderSettings26faceOrientationPickingModeEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return self->faceOrientationPickingMode();
}

//  float Qt3DRender::Render::RenderSettings::pickWorldSpaceTolerance() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render14RenderSettings23pickWorldSpaceToleranceEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return self->pickWorldSpaceTolerance();
}

//  QString Qt3DRender::Render::RenderSettings::capabilities() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender6Render14RenderSettings12capabilitiesEv(
    const Qt3DRender::Render::RenderSettings *self) {
  return new QString(self->capabilities());
}

//  void Qt3DRender::Render::RenderSettings::setActiveFrameGraphId(Qt3DCore::
//      QNodeId frameGraphNodeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14RenderSettings21setActiveFrameGraphIdEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::RenderSettings *self,
    const Qt3DCore::QNodeId *frameGraphNodeId) {
  self->setActiveFrameGraphId(*frameGraphNodeId);
}

//  void Qt3DRender::Render::RenderSettings::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render14RenderSettings16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::RenderSettings *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::RenderSettings::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRenderSettings::RenderPolicy
//      Qt3DRender::Render::RenderSettings::m_renderPolicy
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSettings::RenderPolicy ritual_get_10Qt3DRender6Render14RenderSettings14m_renderPolicy(
    Qt3DRender::Render::RenderSettings *self) {
  return self->m_renderPolicy;
}

//  writes the data member QRenderSettings::RenderPolicy
//      Qt3DRender::Render::RenderSettings::m_renderPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings14m_renderPolicy(
    Qt3DRender::Render::RenderSettings *self,
    Qt3DRender::QRenderSettings::RenderPolicy value) {
  self->m_renderPolicy = value;
}

//  reads the data member QPickingSettings::PickMethod
//      Qt3DRender::Render::RenderSettings::m_pickMethod
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickMethod ritual_get_10Qt3DRender6Render14RenderSettings12m_pickMethod(
    Qt3DRender::Render::RenderSettings *self) {
  return self->m_pickMethod;
}

//  writes the data member QPickingSettings::PickMethod
//      Qt3DRender::Render::RenderSettings::m_pickMethod
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings12m_pickMethod(
    Qt3DRender::Render::RenderSettings *self,
    Qt3DRender::QPickingSettings::PickMethod value) {
  self->m_pickMethod = value;
}

//  reads the data member QPickingSettings::PickResultMode
//      Qt3DRender::Render::RenderSettings::m_pickResultMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickResultMode ritual_get_10Qt3DRender6Render14RenderSettings16m_pickResultMode(
    Qt3DRender::Render::RenderSettings *self) {
  return self->m_pickResultMode;
}

//  writes the data member QPickingSettings::PickResultMode
//      Qt3DRender::Render::RenderSettings::m_pickResultMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings16m_pickResultMode(
    Qt3DRender::Render::RenderSettings *self,
    Qt3DRender::QPickingSettings::PickResultMode value) {
  self->m_pickResultMode = value;
}

//  reads the data member QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::Render::RenderSettings::m_faceOrientationPickingMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::FaceOrientationPickingMode ritual_get_10Qt3DRender6Render14RenderSettings28m_faceOrientationPickingMode(
    Qt3DRender::Render::RenderSettings *self) {
  return self->m_faceOrientationPickingMode;
}

//  writes the data member QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::Render::RenderSettings::m_faceOrientationPickingMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings28m_faceOrientationPickingMode(
    Qt3DRender::Render::RenderSettings *self,
    Qt3DRender::QPickingSettings::FaceOrientationPickingMode value) {
  self->m_faceOrientationPickingMode = value;
}

//  reads the data member float
//      Qt3DRender::Render::RenderSettings::m_pickWorldSpaceTolerance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render14RenderSettings25m_pickWorldSpaceTolerance(
    Qt3DRender::Render::RenderSettings *self) {
  return self->m_pickWorldSpaceTolerance;
}

//  writes the data member float
//      Qt3DRender::Render::RenderSettings::m_pickWorldSpaceTolerance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings25m_pickWorldSpaceTolerance(
    Qt3DRender::Render::RenderSettings *self,
    float value) {
  self->m_pickWorldSpaceTolerance = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::RenderSettings::m_activeFrameGraph
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render14RenderSettings18m_activeFrameGraph(
    Qt3DRender::Render::RenderSettings *self) {
  return &self->m_activeFrameGraph;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::RenderSettings::m_activeFrameGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings18m_activeFrameGraph(
    Qt3DRender::Render::RenderSettings *self,
    const Qt3DCore::QNodeId *value) {
  self->m_activeFrameGraph = *value;
}

//  reads the data member QString
//      Qt3DRender::Render::RenderSettings::m_capabilities
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render14RenderSettings14m_capabilities(
    Qt3DRender::Render::RenderSettings *self) {
  return new QString(self->m_capabilities);
}

//  writes the data member QString
//      Qt3DRender::Render::RenderSettings::m_capabilities
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render14RenderSettings14m_capabilities(
    Qt3DRender::Render::RenderSettings *self,
    const QString *value) {
  self->m_capabilities = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::RenderSettings, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_RenderSettings() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::RenderSettings>());
}
