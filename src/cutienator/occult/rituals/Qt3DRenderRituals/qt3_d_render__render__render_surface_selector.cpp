//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/rendersurfaceselector_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/rendersurfaceselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>

//  Qt3DRender::Render::RenderSurfaceSelector::RenderSurfaceSelector()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderSurfaceSelector *ritual_ZN10Qt3DRender6Render21RenderSurfaceSelectorC1Ev() {
  return new Qt3DRender::Render::RenderSurfaceSelector();
}

//  QSize Qt3DRender::Render::RenderSurfaceSelector::renderTargetSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector16renderTargetSizeEv(
    const Qt3DRender::Render::RenderSurfaceSelector *self) {
  return new QSize(self->renderTargetSize());
}

//  void Qt3DRender::Render::RenderSurfaceSelector::setRenderTargetSize(const
//      QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21RenderSurfaceSelector19setRenderTargetSizeERK5QSize(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    const QSize *size) {
  self->setRenderTargetSize(*size);
}

//  void Qt3DRender::Render::RenderSurfaceSelector::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21RenderSurfaceSelector16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  QSurface *Qt3DRender::Render::RenderSurfaceSelector::surface() const
extern "C" Q_DECL_EXPORT
QSurface *ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector7surfaceEv(
    const Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->surface();
}

//  int Qt3DRender::Render::RenderSurfaceSelector::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector5widthEv(
    const Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->width();
}

//  int Qt3DRender::Render::RenderSurfaceSelector::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector6heightEv(
    const Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->height();
}

//  float Qt3DRender::Render::RenderSurfaceSelector::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector16devicePixelRatioEv(
    const Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->devicePixelRatio();
}

//  void Qt3DRender::Render::RenderSurfaceSelector::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render21RenderSurfaceSelector16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::RenderSurfaceSelector::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QObject *
//      Qt3DRender::Render::RenderSurfaceSelector::m_surfaceObj
extern "C" Q_DECL_EXPORT
QObject *ritual_get_10Qt3DRender6Render21RenderSurfaceSelector12m_surfaceObj(
    Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->m_surfaceObj;
}

//  writes the data member QObject *
//      Qt3DRender::Render::RenderSurfaceSelector::m_surfaceObj
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSurfaceSelector12m_surfaceObj(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    QObject *value) {
  self->m_surfaceObj = value;
}

//  reads the data member QSurface *
//      Qt3DRender::Render::RenderSurfaceSelector::m_surface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_10Qt3DRender6Render21RenderSurfaceSelector9m_surface(
    Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->m_surface;
}

//  writes the data member QSurface *
//      Qt3DRender::Render::RenderSurfaceSelector::m_surface
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSurfaceSelector9m_surface(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    QSurface *value) {
  self->m_surface = value;
}

//  reads the data member QSize
//      Qt3DRender::Render::RenderSurfaceSelector::m_renderTargetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender6Render21RenderSurfaceSelector18m_renderTargetSize(
    Qt3DRender::Render::RenderSurfaceSelector *self) {
  return &self->m_renderTargetSize;
}

//  writes the data member QSize
//      Qt3DRender::Render::RenderSurfaceSelector::m_renderTargetSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSurfaceSelector18m_renderTargetSize(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    const QSize *value) {
  self->m_renderTargetSize = *value;
}

//  reads the data member int
//      Qt3DRender::Render::RenderSurfaceSelector::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render21RenderSurfaceSelector7m_width(
    Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->m_width;
}

//  writes the data member int
//      Qt3DRender::Render::RenderSurfaceSelector::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSurfaceSelector7m_width(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    int value) {
  self->m_width = value;
}

//  reads the data member int
//      Qt3DRender::Render::RenderSurfaceSelector::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render21RenderSurfaceSelector8m_height(
    Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->m_height;
}

//  writes the data member int
//      Qt3DRender::Render::RenderSurfaceSelector::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSurfaceSelector8m_height(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    int value) {
  self->m_height = value;
}

//  reads the data member float
//      Qt3DRender::Render::RenderSurfaceSelector::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render21RenderSurfaceSelector18m_devicePixelRatio(
    Qt3DRender::Render::RenderSurfaceSelector *self) {
  return self->m_devicePixelRatio;
}

//  writes the data member float
//      Qt3DRender::Render::RenderSurfaceSelector::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21RenderSurfaceSelector18m_devicePixelRatio(
    Qt3DRender::Render::RenderSurfaceSelector *self,
    float value) {
  self->m_devicePixelRatio = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::RenderSurfaceSelector, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_RenderSurfaceSelector() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::RenderSurfaceSelector>());
}
