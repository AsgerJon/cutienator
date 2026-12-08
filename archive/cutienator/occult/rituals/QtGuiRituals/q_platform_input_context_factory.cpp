//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatforminputcontextfactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatforminputcontextfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QPlatformInputContextFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN28QPlatformInputContextFactory4keysEv() {
  return new QList<QString>(QPlatformInputContextFactory::keys());
}

//  QStringList QPlatformInputContextFactory::requested()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN28QPlatformInputContextFactory9requestedEv() {
  return new QList<QString>(QPlatformInputContextFactory::requested());
}

//  QPlatformInputContext *QPlatformInputContextFactory::create(const
//      QStringList &keys)
extern "C" Q_DECL_EXPORT
QPlatformInputContext *ritual_ZN28QPlatformInputContextFactory6createERK5QListI7QStringE(
    const QList<QString> *keys) {
  return QPlatformInputContextFactory::create(*keys);
}

//  QPlatformInputContext *QPlatformInputContextFactory::create(const QString
//      &key)
extern "C" Q_DECL_EXPORT
QPlatformInputContext *ritual_ZN28QPlatformInputContextFactory6createERK7QString(
    const QString *key) {
  return QPlatformInputContextFactory::create(*key);
}

//  QPlatformInputContext *QPlatformInputContextFactory::create()
extern "C" Q_DECL_EXPORT
QPlatformInputContext *ritual_ZN28QPlatformInputContextFactory6createEv() {
  return QPlatformInputContextFactory::create();
}

//  QPlatformInputContextFactory::~QPlatformInputContextFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformInputContextFactoryD1Ev(
    QPlatformInputContextFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformInputContextFactory::QPlatformInputContextFactory()
extern "C" Q_DECL_EXPORT
QPlatformInputContextFactory *ritual_ZN28QPlatformInputContextFactoryC1Ev() {
  return new QPlatformInputContextFactory();
}

//  QPlatformInputContextFactory::QPlatformInputContextFactory(const
//      QPlatformInputContextFactory &other)
extern "C" Q_DECL_EXPORT
QPlatformInputContextFactory *ritual_ZN28QPlatformInputContextFactoryC1ERKS_(
    const QPlatformInputContextFactory *other) {
  return new QPlatformInputContextFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformInputContextFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformInputContextFactory() {
  return new QMetaType(QMetaType::fromType<QPlatformInputContextFactory>());
}
