//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformOffscreenSurface, an eldritch class: what Qt's platform has
//  behind a QOffscreenSurface, where it needs no hidden window for one. Qt
//  declares it in 'qpa/qplatformoffscreensurface.h' and hands out its
//  objects through its public 'QOffscreenSurface::handle()'. 'format',
//  'surface' and 'screen' have theirs in q_platform_surface.cpp. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/qpa/qplatformoffscreensurface.h>
#include <QtGui/qoffscreensurface.h>

//  QOffscreenSurface *QPlatformOffscreenSurface::offscreenSurface() const
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_cute_platform_offscreen_surface_offscreen_surface(
    const QPlatformOffscreenSurface *self) {
  return self->offscreenSurface();
}

//  bool QPlatformOffscreenSurface::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_offscreen_surface_is_valid(
    const QPlatformOffscreenSurface *self) {
  return self->isValid();
}
