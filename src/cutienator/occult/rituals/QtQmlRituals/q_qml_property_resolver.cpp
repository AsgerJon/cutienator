//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertyresolver_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertyresolver_p.h>
#include <QtQml/private/qqmlpropertycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQmlPropertyResolver::QQmlPropertyResolver(const
//      QQmlPropertyCache::ConstPtr &cache)
extern "C" Q_DECL_EXPORT
QQmlPropertyResolver *ritual_ZN20QQmlPropertyResolverC1ERKN17QQmlPropertyCache8ConstPtrE(
    const QQmlPropertyCache::ConstPtr *cache) {
  return new QQmlPropertyResolver(*cache);
}

//  const QQmlPropertyData *QQmlPropertyResolver::property(int index) const
extern "C" Q_DECL_EXPORT
const QQmlPropertyData *ritual_ZNK20QQmlPropertyResolver8propertyEi(
    const QQmlPropertyResolver *self,
    int index) {
  return self->property(index);
}

//  const QQmlPropertyData *QQmlPropertyResolver::property(const QString
//      &name, bool *notInRevision, RevisionCheck check) const
extern "C" Q_DECL_EXPORT
const QQmlPropertyData *ritual_ZNK20QQmlPropertyResolver8propertyERK7QStringPbNS_13RevisionCheckE(
    const QQmlPropertyResolver *self,
    const QString *name,
    bool *notInRevision,
    QQmlPropertyResolver::RevisionCheck check) {
  return self->property(*name, notInRevision, check);
}

//  const QQmlPropertyData *QQmlPropertyResolver::signal(const QString &name,
//      bool *notInRevision, RevisionCheck check) const
extern "C" Q_DECL_EXPORT
const QQmlPropertyData *ritual_ZNK20QQmlPropertyResolver6signalERK7QStringPbNS_13RevisionCheckE(
    const QQmlPropertyResolver *self,
    const QString *name,
    bool *notInRevision,
    QQmlPropertyResolver::RevisionCheck check) {
  return self->signal(*name, notInRevision, check);
}

//  QQmlPropertyResolver::~QQmlPropertyResolver()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlPropertyResolverD1Ev(QQmlPropertyResolver *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPropertyResolver::QQmlPropertyResolver(const QQmlPropertyResolver
//      &other)
extern "C" Q_DECL_EXPORT
QQmlPropertyResolver *ritual_ZN20QQmlPropertyResolverC1ERKS_(
    const QQmlPropertyResolver *other) {
  return new QQmlPropertyResolver(*other);
}

//  reads the data member QQmlPropertyCache::ConstPtr
//      QQmlPropertyResolver::cache
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_get_20QQmlPropertyResolver5cache(
    QQmlPropertyResolver *self) {
  return &self->cache;
}

//  writes the data member QQmlPropertyCache::ConstPtr
//      QQmlPropertyResolver::cache
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlPropertyResolver5cache(
    QQmlPropertyResolver *self,
    const QQmlPropertyCache::ConstPtr *value) {
  self->cache = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyResolver, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyResolver() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyResolver>());
}
