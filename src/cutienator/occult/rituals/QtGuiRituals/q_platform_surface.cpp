//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QPlatformSurface, an eldritch class. Qt declares it in
//  'qpa/qplatformsurface.h' and hands out its objects through its public
//  'QSurface::surfaceHandle()'. The dev tooling writes no ritual file for
//  a class of that folder.
#include <QtGui/qpa/qplatformsurface.h>
#include <QtGui/qsurface.h>
#include <QtGui/qsurfaceformat.h>

//  QSurfaceFormat QPlatformSurface::format() const
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_cute_platform_surface_format(
    const QPlatformSurface *self) {
  return new QSurfaceFormat(self->format());
}

//  QSurface *QPlatformSurface::surface() const
extern "C" Q_DECL_EXPORT
QSurface *ritual_cute_platform_surface_surface(
    const QPlatformSurface *self) {
  return self->surface();
}

//  QPlatformScreen *QPlatformSurface::screen() const
//  Added by hand on 2026-12-15: QPlatformScreen is an eldritch class, which
//  Qt hands out here.
extern "C" Q_DECL_EXPORT
QPlatformScreen *ritual_cute_platform_surface_screen(
    const QPlatformSurface *self) {
  return self->screen();
}
