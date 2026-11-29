//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandshell_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandshell.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandshell_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWaylandShell *QWaylandShellPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandShell *ritual_ZN20QWaylandShellPrivate6q_funcEv(
    QWaylandShellPrivate *self) {
  return self->q_func();
}

//  const QWaylandShell *QWaylandShellPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandShell *ritual_ZNK20QWaylandShellPrivate6q_funcEv(
    const QWaylandShellPrivate *self) {
  return self->q_func();
}

//  QWaylandShellPrivate::QWaylandShellPrivate()
extern "C" Q_DECL_EXPORT
QWaylandShellPrivate *ritual_ZN20QWaylandShellPrivateC1Ev() {
  return new QWaylandShellPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWaylandShell::FocusPolicy
//      QWaylandShellPrivate::focusPolicy
extern "C" Q_DECL_EXPORT
QWaylandShell::FocusPolicy ritual_get_20QWaylandShellPrivate11focusPolicy(
    QWaylandShellPrivate *self) {
  return self->focusPolicy;
}

//  writes the data member QWaylandShell::FocusPolicy
//      QWaylandShellPrivate::focusPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_20QWaylandShellPrivate11focusPolicy(
    QWaylandShellPrivate *self,
    QWaylandShell::FocusPolicy value) {
  self->focusPolicy = value;
}
