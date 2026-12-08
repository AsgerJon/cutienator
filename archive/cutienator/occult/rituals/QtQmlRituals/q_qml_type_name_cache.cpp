//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypenamecache_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-25: added by hand, instances of templates of the class:
//  4. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypenamecache_p.h>
#include <QtQml/private/qhashedstring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtQml/private/qqmlimport_p.h>
#include <QtQml/private/qv4string_p.h>

//  QQmlTypeNameCache::QQmlTypeNameCache(const QQmlRefPointer<QQmlImports>
//      &imports)
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache *ritual_ZN17QQmlTypeNameCacheC1ERK14QQmlRefPointerI11QQmlImportsE(
    const QQmlRefPointer<QQmlImports> *imports) {
  return new QQmlTypeNameCache(*imports);
}

//  QQmlTypeNameCache::~QQmlTypeNameCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlTypeNameCacheD1Ev(QQmlTypeNameCache *self) {
  delete self;
}

//  bool QQmlTypeNameCache::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlTypeNameCache7isEmptyEv(const QQmlTypeNameCache *self) {
  return self->isEmpty();
}

//  void QQmlTypeNameCache::add(const QHashedString &name, int sciptIndex,
//      const QHashedString &nameSpace)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlTypeNameCache3addERK13QHashedStringiS2_(
    QQmlTypeNameCache *self,
    const QHashedString *name,
    int sciptIndex,
    const QHashedString *nameSpace) {
  self->add(*name, sciptIndex, *nameSpace);
}

//  void QQmlTypeNameCache::add(const QHashedString &name, const QUrl &url,
//      const QHashedString &nameSpace)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlTypeNameCache3addERK13QHashedStringRK4QUrlS2_(
    QQmlTypeNameCache *self,
    const QHashedString *name,
    const QUrl *url,
    const QHashedString *nameSpace) {
  self->add(*name, *url, *nameSpace);
}

//  QHashedStringRef QQmlTypeNameCache::toHashedStringRef(const
//      QHashedStringRef &key)
extern "C" Q_DECL_EXPORT
QHashedStringRef *ritual_ZN17QQmlTypeNameCache17toHashedStringRefERK16QHashedStringRef(
    const QHashedStringRef *key) {
  return new QHashedStringRef(QQmlTypeNameCache::toHashedStringRef(*key));
}

//  QHashedStringRef QQmlTypeNameCache::toHashedStringRef(const QV4::String
//      *key)
extern "C" Q_DECL_EXPORT
QHashedStringRef *ritual_ZN17QQmlTypeNameCache17toHashedStringRefEPKN3QV46StringE(
    const QV4::String *key) {
  return new QHashedStringRef(QQmlTypeNameCache::toHashedStringRef(key));
}

//  QString QQmlTypeNameCache::toQString(const QHashedStringRef &key)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQmlTypeNameCache9toQStringERK16QHashedStringRef(
    const QHashedStringRef *key) {
  return new QString(QQmlTypeNameCache::toQString(*key));
}

//  QString QQmlTypeNameCache::toQString(const QV4::String *key)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQmlTypeNameCache9toQStringEPKN3QV46StringE(
    const QV4::String *key) {
  return new QString(QQmlTypeNameCache::toQString(key));
}

//  QQmlTypeNameCache::Result QQmlTypeNameCache::query<
//      QQmlImport::PreventRecursion>(const QHashedStringRef &key,
//      QQmlTypeLoader *typeLoader) const
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZNK17QQmlTypeNameCache5queryILN10QQmlImport20RecursionRestrictionE0EEENS_6ResultERK16QHashedStringRefP14QQmlTypeLoader(
    const QQmlTypeNameCache *self,
    const QHashedStringRef *key,
    QQmlTypeLoader *typeLoader) {
  return new QQmlTypeNameCache::Result(
      self->query<QQmlImport::PreventRecursion>(*key, typeLoader));
}

//  QQmlTypeNameCache::Result QQmlTypeNameCache::query<
//      QQmlImport::PreventRecursion>(const QV4::String *key,
//      QQmlTypeLoader *typeLoader) const
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZNK17QQmlTypeNameCache5queryILN10QQmlImport20RecursionRestrictionE0EEENS_6ResultEPKN3QV46StringEP14QQmlTypeLoader(
    const QQmlTypeNameCache *self,
    const QV4::String *key,
    QQmlTypeLoader *typeLoader) {
  return new QQmlTypeNameCache::Result(
      self->query<QQmlImport::PreventRecursion>(key, typeLoader));
}

//  QQmlTypeNameCache::Result QQmlTypeNameCache::query<
//      QQmlTypeNameCache::QueryNamespaced::Yes>(
//      const QHashedStringRef &key, const QQmlImportRef *importNamespace,
//      QQmlTypeLoader *typeLoader) const
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZNK17QQmlTypeNameCache5queryILNS_15QueryNamespacedE1EEENS_6ResultERK16QHashedStringRefPK13QQmlImportRefP14QQmlTypeLoader(
    const QQmlTypeNameCache *self,
    const QHashedStringRef *key,
    const QQmlImportRef *importNamespace,
    QQmlTypeLoader *typeLoader) {
  return new QQmlTypeNameCache::Result(
      self->query<QQmlTypeNameCache::QueryNamespaced::Yes>(
          *key, importNamespace, typeLoader));
}

//  QQmlTypeNameCache::Result QQmlTypeNameCache::query<
//      QQmlTypeNameCache::QueryNamespaced::Yes>(
//      const QV4::String *key, const QQmlImportRef *importNamespace,
//      QQmlTypeLoader *typeLoader) const
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZNK17QQmlTypeNameCache5queryILNS_15QueryNamespacedE1EEENS_6ResultEPKN3QV46StringEPK13QQmlImportRefP14QQmlTypeLoader(
    const QQmlTypeNameCache *self,
    const QV4::String *key,
    const QQmlImportRef *importNamespace,
    QQmlTypeLoader *typeLoader) {
  return new QQmlTypeNameCache::Result(
      self->query<QQmlTypeNameCache::QueryNamespaced::Yes>(
          key, importNamespace, typeLoader));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmltypemoduleversion_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QQmlTypeModuleVersion>
//      QQmlTypeNameCache::m_anonymousImports
extern "C" Q_DECL_EXPORT
QList<QQmlTypeModuleVersion> *ritual_get_17QQmlTypeNameCache18m_anonymousImports(
    QQmlTypeNameCache *self) {
  return &self->m_anonymousImports;
}

//  writes the data member QList<QQmlTypeModuleVersion>
//      QQmlTypeNameCache::m_anonymousImports
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlTypeNameCache18m_anonymousImports(
    QQmlTypeNameCache *self,
    const QList<QQmlTypeModuleVersion> *value) {
  self->m_anonymousImports = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeNameCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeNameCache() {
  return new QMetaType(QMetaType::fromType<QQmlTypeNameCache>());
}
