//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qoffscreensurface_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/qoffscreensurface.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qoffscreensurface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOffscreenSurface *QOffscreenSurfacePrivate::q_func()
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_ZN24QOffscreenSurfacePrivate6q_funcEv(
    QOffscreenSurfacePrivate *self) {
  return self->q_func();
}

//  const QOffscreenSurface *QOffscreenSurfacePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOffscreenSurface *ritual_ZNK24QOffscreenSurfacePrivate6q_funcEv(
    const QOffscreenSurfacePrivate *self) {
  return self->q_func();
}

//  QOffscreenSurfacePrivate::QOffscreenSurfacePrivate()
extern "C" Q_DECL_EXPORT
QOffscreenSurfacePrivate *ritual_ZN24QOffscreenSurfacePrivateC1Ev() {
  return new QOffscreenSurfacePrivate();
}

//  QOffscreenSurfacePrivate::~QOffscreenSurfacePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOffscreenSurfacePrivateD1Ev(
    QOffscreenSurfacePrivate *self) {
  delete self;
}

//  QOffscreenSurfacePrivate *QOffscreenSurfacePrivate::get(QOffscreenSurface
//      *surface)
extern "C" Q_DECL_EXPORT
QOffscreenSurfacePrivate *ritual_ZN24QOffscreenSurfacePrivate3getEP17QOffscreenSurface(
    QOffscreenSurface *surface) {
  return QOffscreenSurfacePrivate::get(surface);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>

//  reads the data member QSurface::SurfaceType
//      QOffscreenSurfacePrivate::surfaceType
extern "C" Q_DECL_EXPORT
QSurface::SurfaceType ritual_get_24QOffscreenSurfacePrivate11surfaceType(
    QOffscreenSurfacePrivate *self) {
  return self->surfaceType;
}

//  writes the data member QSurface::SurfaceType
//      QOffscreenSurfacePrivate::surfaceType
extern "C" Q_DECL_EXPORT
void ritual_set_24QOffscreenSurfacePrivate11surfaceType(
    QOffscreenSurfacePrivate *self,
    QSurface::SurfaceType value) {
  self->surfaceType = value;
}

//  reads the data member QPlatformOffscreenSurface *
//      QOffscreenSurfacePrivate::platformOffscreenSurface
extern "C" Q_DECL_EXPORT
QPlatformOffscreenSurface *ritual_get_24QOffscreenSurfacePrivate24platformOffscreenSurface(
    QOffscreenSurfacePrivate *self) {
  return self->platformOffscreenSurface;
}

//  writes the data member QPlatformOffscreenSurface *
//      QOffscreenSurfacePrivate::platformOffscreenSurface
extern "C" Q_DECL_EXPORT
void ritual_set_24QOffscreenSurfacePrivate24platformOffscreenSurface(
    QOffscreenSurfacePrivate *self,
    QPlatformOffscreenSurface *value) {
  self->platformOffscreenSurface = value;
}

//  reads the data member QWindow * QOffscreenSurfacePrivate::offscreenWindow
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_24QOffscreenSurfacePrivate15offscreenWindow(
    QOffscreenSurfacePrivate *self) {
  return self->offscreenWindow;
}

//  writes the data member QWindow *
//      QOffscreenSurfacePrivate::offscreenWindow
extern "C" Q_DECL_EXPORT
void ritual_set_24QOffscreenSurfacePrivate15offscreenWindow(
    QOffscreenSurfacePrivate *self,
    QWindow *value) {
  self->offscreenWindow = value;
}

//  reads the data member QSurfaceFormat
//      QOffscreenSurfacePrivate::requestedFormat
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_24QOffscreenSurfacePrivate15requestedFormat(
    QOffscreenSurfacePrivate *self) {
  return &self->requestedFormat;
}

//  writes the data member QSurfaceFormat
//      QOffscreenSurfacePrivate::requestedFormat
extern "C" Q_DECL_EXPORT
void ritual_set_24QOffscreenSurfacePrivate15requestedFormat(
    QOffscreenSurfacePrivate *self,
    const QSurfaceFormat *value) {
  self->requestedFormat = *value;
}

//  reads the data member QScreen * QOffscreenSurfacePrivate::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_24QOffscreenSurfacePrivate6screen(
    QOffscreenSurfacePrivate *self) {
  return self->screen;
}

//  writes the data member QScreen * QOffscreenSurfacePrivate::screen
extern "C" Q_DECL_EXPORT
void ritual_set_24QOffscreenSurfacePrivate6screen(
    QOffscreenSurfacePrivate *self,
    QScreen *value) {
  self->screen = value;
}

//  reads the data member QSize QOffscreenSurfacePrivate::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_24QOffscreenSurfacePrivate4size(
    QOffscreenSurfacePrivate *self) {
  return &self->size;
}

//  writes the data member QSize QOffscreenSurfacePrivate::size
extern "C" Q_DECL_EXPORT
void ritual_set_24QOffscreenSurfacePrivate4size(
    QOffscreenSurfacePrivate *self,
    const QSize *value) {
  self->size = *value;
}
