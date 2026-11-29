//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandshellsurface_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandshellsurface.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandshellsurface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandShellSurface *ritual_ZN27QWaylandShellSurfacePrivate6q_funcEv(
    QWaylandShellSurfacePrivate *self) {
  return self->q_func();
}

//  const QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandShellSurface *ritual_ZNK27QWaylandShellSurfacePrivate6q_funcEv(
    const QWaylandShellSurfacePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWaylandShellSurfacePrivate::QWaylandShellSurfacePrivate()
extern "C" Q_DECL_EXPORT
QWaylandShellSurfacePrivate *ritual_ZN27QWaylandShellSurfacePrivateC1Ev() {
  return new QWaylandShellSurfacePrivate();
}

//  reads the data member bool QWaylandShellSurfacePrivate::modal
extern "C" Q_DECL_EXPORT
bool ritual_get_27QWaylandShellSurfacePrivate5modal(
    QWaylandShellSurfacePrivate *self) {
  return self->modal;
}

//  writes the data member bool QWaylandShellSurfacePrivate::modal
extern "C" Q_DECL_EXPORT
void ritual_set_27QWaylandShellSurfacePrivate5modal(
    QWaylandShellSurfacePrivate *self,
    bool value) {
  self->modal = value;
}
