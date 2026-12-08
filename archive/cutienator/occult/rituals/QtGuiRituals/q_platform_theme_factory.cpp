//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformthemefactory_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformthemefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QPlatformThemeFactory::keys(const QString
//      &platformPluginPath)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN21QPlatformThemeFactory4keysERK7QString(
    const QString *platformPluginPath) {
  return new QList<QString>(
      QPlatformThemeFactory::keys(
          *platformPluginPath));
}

//  QPlatformTheme *QPlatformThemeFactory::create(const QString &key, const
//      QString &platformPluginPath)
extern "C" Q_DECL_EXPORT
QPlatformTheme *ritual_ZN21QPlatformThemeFactory6createERK7QStringS2_(
    const QString *key,
    const QString *platformPluginPath) {
  return QPlatformThemeFactory::create(*key, *platformPluginPath);
}

//  QPlatformThemeFactory::~QPlatformThemeFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformThemeFactoryD1Ev(QPlatformThemeFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformThemeFactory::QPlatformThemeFactory()
extern "C" Q_DECL_EXPORT
QPlatformThemeFactory *ritual_ZN21QPlatformThemeFactoryC1Ev() {
  return new QPlatformThemeFactory();
}

//  QPlatformThemeFactory::QPlatformThemeFactory(const QPlatformThemeFactory
//      &other)
extern "C" Q_DECL_EXPORT
QPlatformThemeFactory *ritual_ZN21QPlatformThemeFactoryC1ERKS_(
    const QPlatformThemeFactory *other) {
  return new QPlatformThemeFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformThemeFactory, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformThemeFactory() {
  return new QMetaType(QMetaType::fromType<QPlatformThemeFactory>());
}
