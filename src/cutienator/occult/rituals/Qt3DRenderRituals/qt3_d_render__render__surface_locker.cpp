//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/platformsurfacefilter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/platformsurfacefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::SurfaceLocker::SurfaceLocker(QSurface *surface)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SurfaceLocker *ritual_ZN10Qt3DRender6Render13SurfaceLockerC1EP8QSurface(
    QSurface *surface) {
  return new Qt3DRender::Render::SurfaceLocker(surface);
}

//  Qt3DRender::Render::SurfaceLocker::~SurfaceLocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13SurfaceLockerD1Ev(
    Qt3DRender::Render::SurfaceLocker *self) {
  delete self;
}

//  bool Qt3DRender::Render::SurfaceLocker::isSurfaceValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render13SurfaceLocker14isSurfaceValidEv(
    const Qt3DRender::Render::SurfaceLocker *self) {
  return self->isSurfaceValid();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::SurfaceLocker::SurfaceLocker(const
//      Qt3DRender::Render::SurfaceLocker &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SurfaceLocker *ritual_ZN10Qt3DRender6Render13SurfaceLockerC1ERKS1_(
    const Qt3DRender::Render::SurfaceLocker *other) {
  return new Qt3DRender::Render::SurfaceLocker(*other);
}

//  reads the data member QSurface *
//      Qt3DRender::Render::SurfaceLocker::m_surface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_10Qt3DRender6Render13SurfaceLocker9m_surface(
    Qt3DRender::Render::SurfaceLocker *self) {
  return self->m_surface;
}

//  writes the data member QSurface *
//      Qt3DRender::Render::SurfaceLocker::m_surface
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13SurfaceLocker9m_surface(
    Qt3DRender::Render::SurfaceLocker *self,
    QSurface *value) {
  self->m_surface = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::SurfaceLocker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SurfaceLocker() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SurfaceLocker>());
}
