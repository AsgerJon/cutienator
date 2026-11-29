//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwlserverbufferintegrationfactor
//  y_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwlserverbufferintegrationfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QtWayland::ServerBufferIntegrationFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN9QtWayland30ServerBufferIntegrationFactory4keysEv() {
  return new QList<QString>(
      QtWayland::ServerBufferIntegrationFactory::keys());
}

//  ServerBufferIntegration
//      *QtWayland::ServerBufferIntegrationFactory::create(const QString
//      &name, const QStringList &args)
extern "C" Q_DECL_EXPORT
QtWayland::ServerBufferIntegration *ritual_ZN9QtWayland30ServerBufferIntegrationFactory6createERK7QStringRK5QListIS1_E(
    const QString *name,
    const QList<QString> *args) {
  return QtWayland::ServerBufferIntegrationFactory::create(*name, *args);
}

//  QtWayland::ServerBufferIntegrationFactory::~ServerBufferIntegrationFactor
//      y()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtWayland30ServerBufferIntegrationFactoryD1Ev(
    QtWayland::ServerBufferIntegrationFactory *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QtWayland::ServerBufferIntegrationFactory::ServerBufferIntegrationFactory
//      ()
extern "C" Q_DECL_EXPORT
QtWayland::ServerBufferIntegrationFactory *ritual_ZN9QtWayland30ServerBufferIntegrationFactoryC1Ev() {
  return new QtWayland::ServerBufferIntegrationFactory();
}

//  QtWayland::ServerBufferIntegrationFactory::ServerBufferIntegrationFactory
//      (const QtWayland::ServerBufferIntegrationFactory &other)
extern "C" Q_DECL_EXPORT
QtWayland::ServerBufferIntegrationFactory *ritual_ZN9QtWayland30ServerBufferIntegrationFactoryC1ERKS0_(
    const QtWayland::ServerBufferIntegrationFactory *other) {
  return new QtWayland::ServerBufferIntegrationFactory(*other);
}

#endif  // QT_CONFIG(opengl)
