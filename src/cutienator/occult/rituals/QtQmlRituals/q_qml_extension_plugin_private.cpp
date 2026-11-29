//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlextensionplugin_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_DEPRECATED_SINCE(6, 3)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlextensionplugin.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlextensionplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlExtensionPlugin *ritual_ZN26QQmlExtensionPluginPrivate6q_funcEv(
    QQmlExtensionPluginPrivate *self) {
  return self->q_func();
}

//  const QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlExtensionPlugin *ritual_ZNK26QQmlExtensionPluginPrivate6q_funcEv(
    const QQmlExtensionPluginPrivate *self) {
  return self->q_func();
}

//  QQmlExtensionPluginPrivate
//      *QQmlExtensionPluginPrivate::get(QQmlExtensionPlugin *e)
extern "C" Q_DECL_EXPORT
QQmlExtensionPluginPrivate *ritual_ZN26QQmlExtensionPluginPrivate3getEP19QQmlExtensionPlugin(
    QQmlExtensionPlugin *e) {
  return QQmlExtensionPluginPrivate::get(e);
}

#endif  // QT_DEPRECATED_SINCE(6, 3)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_DEPRECATED_SINCE(6, 3)
#include <QtCore/qurl.h>

//  QQmlExtensionPluginPrivate::QQmlExtensionPluginPrivate()
extern "C" Q_DECL_EXPORT
QQmlExtensionPluginPrivate *ritual_ZN26QQmlExtensionPluginPrivateC1Ev() {
  return new QQmlExtensionPluginPrivate();
}

//  reads the data member QUrl QQmlExtensionPluginPrivate::baseUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_26QQmlExtensionPluginPrivate7baseUrl(
    QQmlExtensionPluginPrivate *self) {
  return &self->baseUrl;
}

//  writes the data member QUrl QQmlExtensionPluginPrivate::baseUrl
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlExtensionPluginPrivate7baseUrl(
    QQmlExtensionPluginPrivate *self,
    const QUrl *value) {
  self->baseUrl = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 3)
