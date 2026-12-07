//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwlhardwarelayerintegrationfacto
//  ry_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwlhardwarelayerintegrationfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QtWayland::HardwareLayerIntegrationFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN9QtWayland31HardwareLayerIntegrationFactory4keysEv() {
  return new QList<QString>(
      QtWayland::HardwareLayerIntegrationFactory::keys());
}

//  HardwareLayerIntegration
//      *QtWayland::HardwareLayerIntegrationFactory::create(const QString
//      &name, const QStringList &args)
extern "C" Q_DECL_EXPORT
QtWayland::HardwareLayerIntegration *ritual_ZN9QtWayland31HardwareLayerIntegrationFactory6createERK7QStringRK5QListIS1_E(
    const QString *name,
    const QList<QString> *args) {
  return QtWayland::HardwareLayerIntegrationFactory::create(*name, *args);
}

//  QtWayland::HardwareLayerIntegrationFactory::~HardwareLayerIntegrationFact
//      ory()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtWayland31HardwareLayerIntegrationFactoryD1Ev(
    QtWayland::HardwareLayerIntegrationFactory *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QtWayland::HardwareLayerIntegrationFactory::HardwareLayerIntegrationFacto
//      ry()
extern "C" Q_DECL_EXPORT
QtWayland::HardwareLayerIntegrationFactory *ritual_ZN9QtWayland31HardwareLayerIntegrationFactoryC1Ev() {
  return new QtWayland::HardwareLayerIntegrationFactory();
}

//  QtWayland::HardwareLayerIntegrationFactory::HardwareLayerIntegrationFacto
//      ry(const QtWayland::HardwareLayerIntegrationFactory &other)
extern "C" Q_DECL_EXPORT
QtWayland::HardwareLayerIntegrationFactory *ritual_ZN9QtWayland31HardwareLayerIntegrationFactoryC1ERKS0_(
    const QtWayland::HardwareLayerIntegrationFactory *other) {
  return new QtWayland::HardwareLayerIntegrationFactory(*other);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QtWayland::HardwareLayerIntegrationFactory, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtWayland_HardwareLayerIntegrationFactory() {
  return new QMetaType(QMetaType::fromType<QtWayland::HardwareLayerIntegrationFactory>());
}

#endif  // QT_CONFIG(opengl)
