//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandkeymap_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandkeymap.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandkeymap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QWaylandKeymap *QWaylandKeymapPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandKeymap *ritual_ZN21QWaylandKeymapPrivate6q_funcEv(
    QWaylandKeymapPrivate *self) {
  return self->q_func();
}

//  const QWaylandKeymap *QWaylandKeymapPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandKeymap *ritual_ZNK21QWaylandKeymapPrivate6q_funcEv(
    const QWaylandKeymapPrivate *self) {
  return self->q_func();
}

//  QWaylandKeymapPrivate::QWaylandKeymapPrivate(const QString &layout, const
//      QString &variant, const QString &options, const QString &model, const
//      QString &rules)
extern "C" Q_DECL_EXPORT
QWaylandKeymapPrivate *ritual_ZN21QWaylandKeymapPrivateC1ERK7QStringS2_S2_S2_S2_(
    const QString *layout,
    const QString *variant,
    const QString *options,
    const QString *model,
    const QString *rules) {
  return new QWaylandKeymapPrivate(
      *layout,
      *variant,
      *options,
      *model,
      *rules);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QWaylandKeymapPrivate::m_layout
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate8m_layout(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_layout);
}

//  writes the data member QString QWaylandKeymapPrivate::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate8m_layout(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_layout = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_variant
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate9m_variant(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_variant);
}

//  writes the data member QString QWaylandKeymapPrivate::m_variant
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate9m_variant(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_variant = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_options
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate9m_options(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_options);
}

//  writes the data member QString QWaylandKeymapPrivate::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate9m_options(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_options = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_rules
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate7m_rules(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_rules);
}

//  writes the data member QString QWaylandKeymapPrivate::m_rules
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate7m_rules(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_rules = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_model
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate7m_model(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_model);
}

//  writes the data member QString QWaylandKeymapPrivate::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate7m_model(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_model = *value;
}
