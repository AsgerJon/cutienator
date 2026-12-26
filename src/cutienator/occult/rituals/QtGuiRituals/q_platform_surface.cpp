//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QPlatformSurface, an eldritch class. Qt declares it in
//  'qpa/qplatformsurface.h' and hands out its objects through its public
//  'QSurface::surfaceHandle()'. The dev tooling writes no ritual file for
//  a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtGui/qpa/qplatformoffscreensurface.h>
#include <QtGui/qpa/qplatformsurface.h>
#include <QtGui/qpa/qplatformwindow.h>
#include <QtGui/qsurface.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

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

//  which class built on QPlatformSurface an object is of
//  Added by hand on 2026-12-15. Qt hands out a QPlatformWindow and a
//  QPlatformOffscreenSurface as the class both are built on, and
//  'QSurface::surfaceClass()' does not say which: behind an offscreen
//  surface Qt may have a hidden window. 1 for a QPlatformWindow, 2 for a
//  QPlatformOffscreenSurface, 0 for neither.
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_surface_kind(const QPlatformSurface *self) {
  if (dynamic_cast<const QPlatformWindow *>(self)) {
    return 1;
  }
  if (dynamic_cast<const QPlatformOffscreenSurface *>(self)) {
    return 2;
  }
  return 0;
}

//  An address of a QPlatformSurface and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQPlatformSurface {
  QPlatformSurface *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQPlatformSurface &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QPlatformSurface() {
  return new QMetaType(QMetaType::fromType<CuteSaidQPlatformSurface>());
}
