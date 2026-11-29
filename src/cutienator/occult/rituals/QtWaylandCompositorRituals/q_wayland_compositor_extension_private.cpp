//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandcompositorextension_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandcompositorextension.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandcompositorextension_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWaylandCompositorExtension *QWaylandCompositorExtensionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandCompositorExtension *ritual_ZN34QWaylandCompositorExtensionPrivate6q_funcEv(
    QWaylandCompositorExtensionPrivate *self) {
  return self->q_func();
}

//  const QWaylandCompositorExtension
//      *QWaylandCompositorExtensionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandCompositorExtension *ritual_ZNK34QWaylandCompositorExtensionPrivate6q_funcEv(
    const QWaylandCompositorExtensionPrivate *self) {
  return self->q_func();
}

//  QWaylandCompositorExtensionPrivate::QWaylandCompositorExtensionPrivate()
extern "C" Q_DECL_EXPORT
QWaylandCompositorExtensionPrivate *ritual_ZN34QWaylandCompositorExtensionPrivateC1Ev() {
  return new QWaylandCompositorExtensionPrivate();
}

//  QWaylandCompositorExtensionPrivate
//      *QWaylandCompositorExtensionPrivate::get(QWaylandCompositorExtension
//      *extension)
extern "C" Q_DECL_EXPORT
QWaylandCompositorExtensionPrivate *ritual_ZN34QWaylandCompositorExtensionPrivate3getEP27QWaylandCompositorExtension(
    QWaylandCompositorExtension *extension) {
  return QWaylandCompositorExtensionPrivate::get(extension);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWaylandObject *
//      QWaylandCompositorExtensionPrivate::extension_container
extern "C" Q_DECL_EXPORT
QWaylandObject *ritual_get_34QWaylandCompositorExtensionPrivate19extension_container(
    QWaylandCompositorExtensionPrivate *self) {
  return self->extension_container;
}

//  writes the data member QWaylandObject *
//      QWaylandCompositorExtensionPrivate::extension_container
extern "C" Q_DECL_EXPORT
void ritual_set_34QWaylandCompositorExtensionPrivate19extension_container(
    QWaylandCompositorExtensionPrivate *self,
    QWaylandObject *value) {
  self->extension_container = value;
}

//  reads the data member bool
//      QWaylandCompositorExtensionPrivate::initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_34QWaylandCompositorExtensionPrivate11initialized(
    QWaylandCompositorExtensionPrivate *self) {
  return self->initialized;
}

//  writes the data member bool
//      QWaylandCompositorExtensionPrivate::initialized
extern "C" Q_DECL_EXPORT
void ritual_set_34QWaylandCompositorExtensionPrivate11initialized(
    QWaylandCompositorExtensionPrivate *self,
    bool value) {
  self->initialized = value;
}
