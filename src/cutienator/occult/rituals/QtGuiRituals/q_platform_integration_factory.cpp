//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformintegrationfactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformintegrationfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QPlatformIntegrationFactory::keys(const QString
//      &platformPluginPath)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN27QPlatformIntegrationFactory4keysERK7QString(
    const QString *platformPluginPath) {
  return new QList<QString>(
      QPlatformIntegrationFactory::keys(
          *platformPluginPath));
}

//  QPlatformIntegration *QPlatformIntegrationFactory::create(const QString
//      &name, const QStringList &args, int &argc, char **argv, const QString
//      &platformPluginPath)
extern "C" Q_DECL_EXPORT
QPlatformIntegration *ritual_ZN27QPlatformIntegrationFactory6createERK7QStringRK5QListIS0_ERiPPcS2_(
    const QString *name,
    const QList<QString> *args,
    int *argc,
    char **argv,
    const QString *platformPluginPath) {
  return QPlatformIntegrationFactory::create(
      *name,
      *args,
      *argc,
      argv,
      *platformPluginPath);
}

//  QPlatformIntegrationFactory::~QPlatformIntegrationFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QPlatformIntegrationFactoryD1Ev(
    QPlatformIntegrationFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformIntegrationFactory::QPlatformIntegrationFactory()
extern "C" Q_DECL_EXPORT
QPlatformIntegrationFactory *ritual_ZN27QPlatformIntegrationFactoryC1Ev() {
  return new QPlatformIntegrationFactory();
}

//  QPlatformIntegrationFactory::QPlatformIntegrationFactory(const
//      QPlatformIntegrationFactory &other)
extern "C" Q_DECL_EXPORT
QPlatformIntegrationFactory *ritual_ZN27QPlatformIntegrationFactoryC1ERKS_(
    const QPlatformIntegrationFactory *other) {
  return new QPlatformIntegrationFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformIntegrationFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformIntegrationFactory() {
  return new QMetaType(QMetaType::fromType<QPlatformIntegrationFactory>());
}
