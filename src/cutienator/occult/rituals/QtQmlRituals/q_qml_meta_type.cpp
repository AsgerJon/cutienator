//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlmetatype_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 5. Kept
//  as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlmetatype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlprivate.h>
#include <QtCore/qtyperevision.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qhashedstring_p.h>
#include <QtQml/private/qqmldirparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycache_p.h>
#include <QtQml/private/qqmlmetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtCore/QString>
#include <QtCore/QTypeRevision>
#include <QtCore/qhash.h>

//  QUrl QQmlMetaType::inlineComponentUrl(const QUrl &baseUrl, const QString
//      &name)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN12QQmlMetaType18inlineComponentUrlERK4QUrlRK7QString(
    const QUrl *baseUrl,
    const QString *name) {
  return new QUrl(QQmlMetaType::inlineComponentUrl(*baseUrl, *name));
}

//  bool QQmlMetaType::equalBaseUrls(const QUrl &aUrl, const QUrl &bUrl)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType13equalBaseUrlsERK4QUrlS2_(
    const QUrl *aUrl,
    const QUrl *bUrl) {
  return QQmlMetaType::equalBaseUrls(*aUrl, *bUrl);
}

//  QUrl QQmlMetaType::normalizedUrl(const QUrl &unNormalizedUrl)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN12QQmlMetaType13normalizedUrlERK4QUrl(
    const QUrl *unNormalizedUrl) {
  return new QUrl(QQmlMetaType::normalizedUrl(*unNormalizedUrl));
}

//  QQmlType QQmlMetaType::findCompositeType(const QUrl &url, const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      CompositeTypeLookupMode mode)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType17findCompositeTypeERK4QUrlRK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEENS_23CompositeTypeLookupModeE(
    const QUrl *url,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    QQmlMetaType::CompositeTypeLookupMode mode) {
  return new QQmlType(
      QQmlMetaType::findCompositeType(
          *url,
          *compilationUnit,
          mode));
}

//  QQmlType QQmlMetaType::findOrCreateFactualInlineComponentType(const QUrl
//      &url, const QQmlRefPointer<QV4::CompiledData::CompilationUnit>
//      &compilationUnit)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType38findOrCreateFactualInlineComponentTypeERK4QUrlRK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEE(
    const QUrl *url,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit) {
  return new QQmlType(
      QQmlMetaType::findOrCreateFactualInlineComponentType(
          *url,
          *compilationUnit));
}

//  QQmlType QQmlMetaType::findOrCreateFactualInlineComponentType(const QUrl
//      &baseUrl, const QString &name, const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType38findOrCreateFactualInlineComponentTypeERK4QUrlRK7QStringRK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEE(
    const QUrl *baseUrl,
    const QString *name,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit) {
  return new QQmlType(
      QQmlMetaType::findOrCreateFactualInlineComponentType(
          *baseUrl,
          *name,
          *compilationUnit));
}

//  QQmlType QQmlMetaType::registerType(const QQmlPrivate::RegisterType
//      &type)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType12registerTypeERKN11QQmlPrivate12RegisterTypeE(
    const QQmlPrivate::RegisterType *type) {
  return new QQmlType(QQmlMetaType::registerType(*type));
}

//  QQmlType QQmlMetaType::registerInterface(const
//      QQmlPrivate::RegisterInterface &type)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType17registerInterfaceERKN11QQmlPrivate17RegisterInterfaceE(
    const QQmlPrivate::RegisterInterface *type) {
  return new QQmlType(QQmlMetaType::registerInterface(*type));
}

//  QQmlType QQmlMetaType::registerSingletonType(const
//      QQmlPrivate::RegisterSingletonType &type, const
//      QQmlType::SingletonInstanceInfo::ConstPtr &siinfo)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType21registerSingletonTypeERKN11QQmlPrivate21RegisterSingletonTypeERK14QQmlRefPointerIKN8QQmlType21SingletonInstanceInfoEE(
    const QQmlPrivate::RegisterSingletonType *type,
    const QQmlType::SingletonInstanceInfo::ConstPtr *siinfo) {
  return new QQmlType(QQmlMetaType::registerSingletonType(*type, *siinfo));
}

//  QQmlType QQmlMetaType::registerCompositeSingletonType(const
//      QQmlPrivate::RegisterCompositeSingletonType &type, const
//      QQmlType::SingletonInstanceInfo::ConstPtr &siinfo)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType30registerCompositeSingletonTypeERKN11QQmlPrivate30RegisterCompositeSingletonTypeERK14QQmlRefPointerIKN8QQmlType21SingletonInstanceInfoEE(
    const QQmlPrivate::RegisterCompositeSingletonType *type,
    const QQmlType::SingletonInstanceInfo::ConstPtr *siinfo) {
  return new QQmlType(
      QQmlMetaType::registerCompositeSingletonType(
          *type,
          *siinfo));
}

//  QQmlType QQmlMetaType::registerCompositeType(const
//      QQmlPrivate::RegisterCompositeType &type)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType21registerCompositeTypeERKN11QQmlPrivate21RegisterCompositeTypeE(
    const QQmlPrivate::RegisterCompositeType *type) {
  return new QQmlType(QQmlMetaType::registerCompositeType(*type));
}

//  RegistrationResult QQmlMetaType::registerPluginTypes(QObject *instance,
//      const QString &basePath, const QString &uri, const QString
//      &typeNamespace, QTypeRevision version, QList<QQmlError> *errors)
extern "C" Q_DECL_EXPORT
QQmlMetaType::RegistrationResult ritual_ZN12QQmlMetaType19registerPluginTypesEP7QObjectRK7QStringS4_S4_13QTypeRevisionP5QListI9QQmlErrorE(
    QObject *instance,
    const QString *basePath,
    const QString *uri,
    const QString *typeNamespace,
    const QTypeRevision *version,
    QList<QQmlError> *errors) {
  return QQmlMetaType::registerPluginTypes(
      instance,
      *basePath,
      *uri,
      *typeNamespace,
      *version,
      errors);
}

//  QQmlType QQmlMetaType::typeForUrl(const QUrl &url, const QHashedStringRef
//      &typeName, CompositeTypeLookupMode mode, QList<QQmlError> *errors,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType10typeForUrlERK4QUrlRK16QHashedStringRefNS_23CompositeTypeLookupModeEP5QListI9QQmlErrorE13QTypeRevision(
    const QUrl *url,
    const QHashedStringRef *typeName,
    QQmlMetaType::CompositeTypeLookupMode mode,
    QList<QQmlError> *errors,
    const QTypeRevision *version) {
  return new QQmlType(
      QQmlMetaType::typeForUrl(
          *url,
          *typeName,
          mode,
          errors,
          *version));
}

//  QQmlType QQmlMetaType::findOrCreateSpeculativeInlineComponentType(const
//      QUrl &url)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType42findOrCreateSpeculativeInlineComponentTypeERK4QUrl(
    const QUrl *url) {
  return new QQmlType(
      QQmlMetaType::findOrCreateSpeculativeInlineComponentType(
          *url));
}

//  QQmlType QQmlMetaType::findOrCreateSpeculativeInlineComponentType(const
//      QQmlType &outerType, const QString &name)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType42findOrCreateSpeculativeInlineComponentTypeERK8QQmlTypeRK7QString(
    const QQmlType *outerType,
    const QString *name) {
  return new QQmlType(
      QQmlMetaType::findOrCreateSpeculativeInlineComponentType(
          *outerType,
          *name));
}

//  void QQmlMetaType::unregisterType(int type)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType14unregisterTypeEi(int type) {
  QQmlMetaType::unregisterType(type);
}

//  void QQmlMetaType::registerMetaObjectForType(const QMetaObject
//      *metaobject, const QQmlTypePrivate *type)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType25registerMetaObjectForTypeEPK11QMetaObjectPK15QQmlTypePrivate(
    const QMetaObject *metaobject,
    const QQmlTypePrivate *type) {
  QQmlMetaType::registerMetaObjectForType(metaobject, type);
}

//  void QQmlMetaType::registerModule(const char *uri, QTypeRevision version)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType14registerModuleEPKc13QTypeRevision(
    const char *uri,
    const QTypeRevision *version) {
  QQmlMetaType::registerModule(uri, *version);
}

//  bool QQmlMetaType::protectModule(const QString &uri, QTypeRevision
//      version, bool weakProtectAllVersions)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType13protectModuleERK7QString13QTypeRevisionb(
    const QString *uri,
    const QTypeRevision *version,
    bool weakProtectAllVersions) {
  return QQmlMetaType::protectModule(*uri, *version, weakProtectAllVersions);
}

//  void QQmlMetaType::registerModuleImport(const QString &uri, QTypeRevision
//      version, const QQmlDirParser::Import &import)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType20registerModuleImportERK7QString13QTypeRevisionRKN13QQmlDirParser6ImportE(
    const QString *uri,
    const QTypeRevision *version,
    const QQmlDirParser::Import *import) {
  QQmlMetaType::registerModuleImport(*uri, *version, *import);
}

//  void QQmlMetaType::unregisterModuleImport(const QString &uri,
//      QTypeRevision version, const QQmlDirParser::Import &import)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType22unregisterModuleImportERK7QString13QTypeRevisionRKN13QQmlDirParser6ImportE(
    const QString *uri,
    const QTypeRevision *version,
    const QQmlDirParser::Import *import) {
  QQmlMetaType::unregisterModuleImport(*uri, *version, *import);
}

//  QList<QQmlDirParser::Import> QQmlMetaType::moduleImports(const QString
//      &uri, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_ZN12QQmlMetaType13moduleImportsERK7QString13QTypeRevision(
    const QString *uri,
    const QTypeRevision *version) {
  return new QList<QQmlDirParser::Import>(
      QQmlMetaType::moduleImports(
          *uri,
          *version));
}

//  int QQmlMetaType::typeId(const char *uri, QTypeRevision version, const
//      char *qmlName)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QQmlMetaType6typeIdEPKc13QTypeRevisionS1_(
    const char *uri,
    const QTypeRevision *version,
    const char *qmlName) {
  return QQmlMetaType::typeId(uri, *version, qmlName);
}

//  void QQmlMetaType::registerUndeletableType(const QQmlType &dtype)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType23registerUndeletableTypeERK8QQmlType(
    const QQmlType *dtype) {
  QQmlMetaType::registerUndeletableType(*dtype);
}

//  QList<QString> QQmlMetaType::qmlTypeNames()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN12QQmlMetaType12qmlTypeNamesEv() {
  return new QList<QString>(QQmlMetaType::qmlTypeNames());
}

//  QList<QQmlType> QQmlMetaType::qmlTypes()
extern "C" Q_DECL_EXPORT
QList<QQmlType> *ritual_ZN12QQmlMetaType8qmlTypesEv() {
  return new QList<QQmlType>(QQmlMetaType::qmlTypes());
}

//  QList<QQmlType> QQmlMetaType::qmlSingletonTypes()
extern "C" Q_DECL_EXPORT
QList<QQmlType> *ritual_ZN12QQmlMetaType17qmlSingletonTypesEv() {
  return new QList<QQmlType>(QQmlMetaType::qmlSingletonTypes());
}

//  QList<QQmlType> QQmlMetaType::qmlAllTypes()
extern "C" Q_DECL_EXPORT
QList<QQmlType> *ritual_ZN12QQmlMetaType11qmlAllTypesEv() {
  return new QList<QQmlType>(QQmlMetaType::qmlAllTypes());
}

//  QQmlType QQmlMetaType::qmlType(const QString &qualifiedName,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType7qmlTypeERK7QString13QTypeRevision(
    const QString *qualifiedName,
    const QTypeRevision *version) {
  return new QQmlType(QQmlMetaType::qmlType(*qualifiedName, *version));
}

//  QQmlType QQmlMetaType::qmlType(const QHashedStringRef &name, const
//      QHashedStringRef &module, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType7qmlTypeERK16QHashedStringRefS2_13QTypeRevision(
    const QHashedStringRef *name,
    const QHashedStringRef *module,
    const QTypeRevision *version) {
  return new QQmlType(QQmlMetaType::qmlType(*name, *module, *version));
}

//  QQmlType QQmlMetaType::qmlType(const QMetaObject *a0)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType7qmlTypeEPK11QMetaObject(
    const QMetaObject *a0) {
  return new QQmlType(QQmlMetaType::qmlType(a0));
}

//  QQmlType QQmlMetaType::qmlType(const QMetaObject *metaObject, const
//      QHashedStringRef &module, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType7qmlTypeEPK11QMetaObjectRK16QHashedStringRef13QTypeRevision(
    const QMetaObject *metaObject,
    const QHashedStringRef *module,
    const QTypeRevision *version) {
  return new QQmlType(QQmlMetaType::qmlType(metaObject, *module, *version));
}

//  QQmlType QQmlMetaType::qmlTypeById(int qmlTypeId)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType11qmlTypeByIdEi(int qmlTypeId) {
  return new QQmlType(QQmlMetaType::qmlTypeById(qmlTypeId));
}

//  QQmlType QQmlMetaType::firstQmlTypeForAttachmentMetaObject(const
//      QMetaObject *attachmentMetaObject)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType35firstQmlTypeForAttachmentMetaObjectEPK11QMetaObject(
    const QMetaObject *attachmentMetaObject) {
  return new QQmlType(
      QQmlMetaType::firstQmlTypeForAttachmentMetaObject(
          attachmentMetaObject));
}

//  QQmlType QQmlMetaType::qmlType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType7qmlTypeE9QMetaType(
    const QMetaType *metaType) {
  return new QQmlType(QQmlMetaType::qmlType(*metaType));
}

//  QQmlType QQmlMetaType::qmlListType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType11qmlListTypeE9QMetaType(
    const QMetaType *metaType) {
  return new QQmlType(QQmlMetaType::qmlListType(*metaType));
}

//  QQmlType QQmlMetaType::qmlType(const QUrl &unNormalizedUrl)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType7qmlTypeERK4QUrl(
    const QUrl *unNormalizedUrl) {
  return new QQmlType(QQmlMetaType::qmlType(*unNormalizedUrl));
}

//  QQmlPropertyCache::ConstPtr QQmlMetaType::propertyCache(QObject *object,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType13propertyCacheEP7QObject13QTypeRevision(
    QObject *object,
    const QTypeRevision *version) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::propertyCache(
          object,
          *version));
}

//  QQmlPropertyCache::ConstPtr QQmlMetaType::propertyCache(const QMetaObject
//      *metaObject, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType13propertyCacheEPK11QMetaObject13QTypeRevision(
    const QMetaObject *metaObject,
    const QTypeRevision *version) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::propertyCache(
          metaObject,
          *version));
}

//  QQmlPropertyCache::ConstPtr QQmlMetaType::propertyCache(const QQmlType
//      &type, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType13propertyCacheERK8QQmlType13QTypeRevision(
    const QQmlType *type,
    const QTypeRevision *version) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::propertyCache(
          *type,
          *version));
}

//  QQmlMetaObject QQmlMetaType::rawMetaObjectForType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QQmlMetaObject *ritual_ZN12QQmlMetaType20rawMetaObjectForTypeE9QMetaType(
    const QMetaType *metaType) {
  return new QQmlMetaObject(QQmlMetaType::rawMetaObjectForType(*metaType));
}

//  QQmlMetaObject QQmlMetaType::metaObjectForType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QQmlMetaObject *ritual_ZN12QQmlMetaType17metaObjectForTypeE9QMetaType(
    const QMetaType *metaType) {
  return new QQmlMetaObject(QQmlMetaType::metaObjectForType(*metaType));
}

//  QQmlPropertyCache::ConstPtr QQmlMetaType::propertyCacheForType(QMetaType
//      metaType)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType20propertyCacheForTypeE9QMetaType(
    const QMetaType *metaType) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::propertyCacheForType(
          *metaType));
}

//  QQmlPropertyCache::ConstPtr
//      QQmlMetaType::rawPropertyCacheForType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType23rawPropertyCacheForTypeE9QMetaType(
    const QMetaType *metaType) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::rawPropertyCacheForType(
          *metaType));
}

//  QQmlPropertyCache::ConstPtr
//      QQmlMetaType::rawPropertyCacheForType(QMetaType metaType,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType23rawPropertyCacheForTypeE9QMetaType13QTypeRevision(
    const QMetaType *metaType,
    const QTypeRevision *version) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::rawPropertyCacheForType(
          *metaType,
          *version));
}

//  bool QQmlMetaType::canConvert(QObject *o, QMetaType metaType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType10canConvertEP7QObject9QMetaType(
    QObject *o,
    const QMetaType *metaType) {
  return QQmlMetaType::canConvert(o, *metaType);
}

//  bool QQmlMetaType::canConvert(const QQmlPropertyCache::ConstPtr &from,
//      QMetaType metaType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType10canConvertERKN17QQmlPropertyCache8ConstPtrE9QMetaType(
    const QQmlPropertyCache::ConstPtr *from,
    const QMetaType *metaType) {
  return QQmlMetaType::canConvert(*from, *metaType);
}

//  void QQmlMetaType::freeUnusedTypesAndCaches()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType24freeUnusedTypesAndCachesEv() {
  QQmlMetaType::freeUnusedTypesAndCaches();
}

//  QMetaProperty QQmlMetaType::defaultProperty(const QMetaObject *a0)
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZN12QQmlMetaType15defaultPropertyEPK11QMetaObject(
    const QMetaObject *a0) {
  return new QMetaProperty(QQmlMetaType::defaultProperty(a0));
}

//  QMetaProperty QQmlMetaType::defaultProperty(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZN12QQmlMetaType15defaultPropertyEP7QObject(
    QObject *a0) {
  return new QMetaProperty(QQmlMetaType::defaultProperty(a0));
}

//  QMetaMethod QQmlMetaType::defaultMethod(const QMetaObject *a0)
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_ZN12QQmlMetaType13defaultMethodEPK11QMetaObject(
    const QMetaObject *a0) {
  return new QMetaMethod(QQmlMetaType::defaultMethod(a0));
}

//  QMetaMethod QQmlMetaType::defaultMethod(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_ZN12QQmlMetaType13defaultMethodEP7QObject(QObject *a0) {
  return new QMetaMethod(QQmlMetaType::defaultMethod(a0));
}

//  QObject *QQmlMetaType::toQObject(const QVariant &a0, bool *ok)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN12QQmlMetaType9toQObjectERK8QVariantPb(
    const QVariant *a0,
    bool *ok) {
  return QQmlMetaType::toQObject(*a0, ok);
}

//  QMetaType QQmlMetaType::listValueType(QMetaType type)
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZN12QQmlMetaType13listValueTypeE9QMetaType(
    const QMetaType *type) {
  return new QMetaType(QQmlMetaType::listValueType(*type));
}

//  QQmlAttachedPropertiesFunc
//      QQmlMetaType::attachedPropertiesFunc(QQmlTypeLoader *typeLoader,
//      const QMetaObject *a1)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QQmlMetaType22attachedPropertiesFuncEP14QQmlTypeLoaderPK11QMetaObject(
    QQmlTypeLoader *typeLoader,
    const QMetaObject *a1) {
  return reinterpret_cast<void *>(
      QQmlMetaType::attachedPropertiesFunc(
          typeLoader,
          a1));
}

//  bool QQmlMetaType::isInterface(QMetaType type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType11isInterfaceE9QMetaType(const QMetaType *type) {
  return QQmlMetaType::isInterface(*type);
}

//  const char *QQmlMetaType::interfaceIId(QMetaType type)
extern "C" Q_DECL_EXPORT
const char *ritual_ZN12QQmlMetaType12interfaceIIdE9QMetaType(
    const QMetaType *type) {
  return QQmlMetaType::interfaceIId(*type);
}

//  bool QQmlMetaType::isList(QMetaType type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType6isListE9QMetaType(const QMetaType *type) {
  return QQmlMetaType::isList(*type);
}

//  QTypeRevision QQmlMetaType::latestModuleVersion(const QString &uri)
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZN12QQmlMetaType19latestModuleVersionERK7QString(
    const QString *uri) {
  return new QTypeRevision(QQmlMetaType::latestModuleVersion(*uri));
}

//  bool QQmlMetaType::isStronglyLockedModule(const QString &uri,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType22isStronglyLockedModuleERK7QString13QTypeRevision(
    const QString *uri,
    const QTypeRevision *version) {
  return QQmlMetaType::isStronglyLockedModule(*uri, *version);
}

//  QTypeRevision QQmlMetaType::matchingModuleVersion(const QString &module,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZN12QQmlMetaType21matchingModuleVersionERK7QString13QTypeRevision(
    const QString *module,
    const QTypeRevision *version) {
  return new QTypeRevision(
      QQmlMetaType::matchingModuleVersion(
          *module,
          *version));
}

//  QQmlTypeModule *QQmlMetaType::typeModule(const QString &uri,
//      QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlTypeModule *ritual_ZN12QQmlMetaType10typeModuleERK7QString13QTypeRevision(
    const QString *uri,
    const QTypeRevision *version) {
  return QQmlMetaType::typeModule(*uri, *version);
}

//  QList<QQmlPrivate::AutoParentFunction> QQmlMetaType::parentFunctions()
extern "C" Q_DECL_EXPORT
QList<QQmlPrivate::AutoParentFunction> *ritual_ZN12QQmlMetaType15parentFunctionsEv() {
  return new QList<QQmlPrivate::AutoParentFunction>(
      QQmlMetaType::parentFunctions());
}

//  const QQmlPrivate::CachedQmlUnit
//      *QQmlMetaType::findCachedCompilationUnit(const QUrl &uri, CacheMode
//      mode, CachedUnitLookupError *status)
extern "C" Q_DECL_EXPORT
const QQmlPrivate::CachedQmlUnit *ritual_ZN12QQmlMetaType25findCachedCompilationUnitERK4QUrlNS_9CacheModeEPNS_21CachedUnitLookupErrorE(
    const QUrl *uri,
    QQmlMetaType::CacheMode mode,
    QQmlMetaType::CachedUnitLookupError *status) {
  return QQmlMetaType::findCachedCompilationUnit(*uri, mode, status);
}

//  void QQmlMetaType::prependCachedUnitLookupFunction(QQmlPrivate::QmlUnitCa
//      cheLookupFunction handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType31prependCachedUnitLookupFunctionEPFPKN11QQmlPrivate13CachedQmlUnitERK4QUrlE(
    void *handler) {
  QQmlMetaType::prependCachedUnitLookupFunction(
      reinterpret_cast<QQmlPrivate::QmlUnitCacheLookupFunction>(handler));
}

//  void QQmlMetaType::removeCachedUnitLookupFunction(QQmlPrivate::QmlUnitCac
//      heLookupFunction handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType30removeCachedUnitLookupFunctionEPFPKN11QQmlPrivate13CachedQmlUnitERK4QUrlE(
    void *handler) {
  QQmlMetaType::removeCachedUnitLookupFunction(
      reinterpret_cast<QQmlPrivate::QmlUnitCacheLookupFunction>(handler));
}

//  QString QQmlMetaType::prettyTypeName(const QObject *object)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QQmlMetaType14prettyTypeNameEPK7QObject(
    const QObject *object) {
  return new QString(QQmlMetaType::prettyTypeName(object));
}

//  void QQmlMetaType::removeFromInlineComponents(QSet<QUrl> &container,
//      const QQmlTypePrivate *reference)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType26removeFromInlineComponentsER4QSetI4QUrlEPK15QQmlTypePrivate(
    QSet<QUrl> *container,
    const QQmlTypePrivate *reference) {
  QQmlMetaType::removeFromInlineComponents(*container, reference);
}

//  void QQmlMetaType::registerTypeAlias(int typeId, const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType17registerTypeAliasEiRK7QString(
    int typeId,
    const QString *name) {
  QQmlMetaType::registerTypeAlias(typeId, *name);
}

//  int QQmlMetaType::registerAutoParentFunction(const
//      QQmlPrivate::RegisterAutoParent &autoparent)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QQmlMetaType26registerAutoParentFunctionERKN11QQmlPrivate18RegisterAutoParentE(
    const QQmlPrivate::RegisterAutoParent *autoparent) {
  return QQmlMetaType::registerAutoParentFunction(*autoparent);
}

//  void QQmlMetaType::unregisterAutoParentFunction(const
//      QQmlPrivate::AutoParentFunction &function)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType28unregisterAutoParentFunctionERKPFN11QQmlPrivate16AutoParentResultEP7QObjectS3_E(
    const QQmlPrivate::AutoParentFunction *function) {
  QQmlMetaType::unregisterAutoParentFunction(*function);
}

//  QQmlType QQmlMetaType::registerSequentialContainer(const
//      QQmlPrivate::RegisterSequentialContainer &sequenceRegistration)
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZN12QQmlMetaType27registerSequentialContainerERKN11QQmlPrivate27RegisterSequentialContainerE(
    const QQmlPrivate::RegisterSequentialContainer *sequenceRegistration) {
  return new QQmlType(
      QQmlMetaType::registerSequentialContainer(
          *sequenceRegistration));
}

//  void QQmlMetaType::unregisterSequentialContainer(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType29unregisterSequentialContainerEi(int id) {
  QQmlMetaType::unregisterSequentialContainer(id);
}

//  int QQmlMetaType::registerUnitCacheHook(const
//      QQmlPrivate::RegisterQmlUnitCacheHook &hookRegistration)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QQmlMetaType21registerUnitCacheHookERKN11QQmlPrivate24RegisterQmlUnitCacheHookE(
    const QQmlPrivate::RegisterQmlUnitCacheHook *hookRegistration) {
  return QQmlMetaType::registerUnitCacheHook(*hookRegistration);
}

//  void QQmlMetaType::clearTypeRegistrations()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType22clearTypeRegistrationsEv() {
  QQmlMetaType::clearTypeRegistrations();
}

//  QList<QQmlProxyMetaObject::ProxyData> QQmlMetaType::proxyData(const
//      QMetaObject *mo, const QMetaObject *baseMetaObject, QMetaObject
//      *lastMetaObject)
extern "C" Q_DECL_EXPORT
QList<QQmlProxyMetaObject::ProxyData> *ritual_ZN12QQmlMetaType9proxyDataEPK11QMetaObjectS2_PS0_(
    const QMetaObject *mo,
    const QMetaObject *baseMetaObject,
    QMetaObject *lastMetaObject) {
  return new QList<QQmlProxyMetaObject::ProxyData>(
      QQmlMetaType::proxyData(
          mo,
          baseMetaObject,
          lastMetaObject));
}

//  void QQmlMetaType::clone(QMetaObjectBuilder &builder, const QMetaObject
//      *mo, const QMetaObject *ignoreStart, const QMetaObject *ignoreEnd,
//      ClonePolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType5cloneER18QMetaObjectBuilderPK11QMetaObjectS4_S4_NS_11ClonePolicyE(
    QMetaObjectBuilder *builder,
    const QMetaObject *mo,
    const QMetaObject *ignoreStart,
    const QMetaObject *ignoreEnd,
    QQmlMetaType::ClonePolicy policy) {
  QQmlMetaType::clone(*builder, mo, ignoreStart, ignoreEnd, policy);
}

//  void QQmlMetaType::qmlInsertModuleRegistration(const QString &uri, void
//      (*)() registerFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType27qmlInsertModuleRegistrationERK7QStringPFvvE(
    const QString *uri,
    void *registerFunction) {
  QQmlMetaType::qmlInsertModuleRegistration(
      *uri,
      reinterpret_cast<void (*)()>(registerFunction));
}

//  void QQmlMetaType::qmlRemoveModuleRegistration(const QString &uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType27qmlRemoveModuleRegistrationERK7QString(
    const QString *uri) {
  QQmlMetaType::qmlRemoveModuleRegistration(*uri);
}

//  bool QQmlMetaType::qmlRegisterModuleTypes(const QString &uri)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType22qmlRegisterModuleTypesERK7QString(
    const QString *uri) {
  return QQmlMetaType::qmlRegisterModuleTypes(*uri);
}

//  bool QQmlMetaType::isValueType(QMetaType type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlMetaType11isValueTypeE9QMetaType(const QMetaType *type) {
  return QQmlMetaType::isValueType(*type);
}

//  QQmlValueType *QQmlMetaType::valueType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
QQmlValueType *ritual_ZN12QQmlMetaType9valueTypeE9QMetaType(
    const QMetaType *metaType) {
  return QQmlMetaType::valueType(*metaType);
}

//  const QMetaObject *QQmlMetaType::metaObjectForValueType(QMetaType type)
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZN12QQmlMetaType22metaObjectForValueTypeE9QMetaType(
    const QMetaType *type) {
  return QQmlMetaType::metaObjectForValueType(*type);
}

//  QQmlPropertyCache::ConstPtr
//      QQmlMetaType::findPropertyCacheInCompositeTypes(QMetaType t)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN12QQmlMetaType33findPropertyCacheInCompositeTypesE9QMetaType(
    const QMetaType *t) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlMetaType::findPropertyCacheInCompositeTypes(
          *t));
}

//  void QQmlMetaType::registerInternalCompositeType(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType29registerInternalCompositeTypeERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEE(
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit) {
  QQmlMetaType::registerInternalCompositeType(*compilationUnit);
}

//  void QQmlMetaType::unregisterInternalCompositeType(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType31unregisterInternalCompositeTypeERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEE(
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit) {
  QQmlMetaType::unregisterInternalCompositeType(*compilationUnit);
}

//  void QQmlMetaType::deepClearCompositeType(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &oldUnit)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType22deepClearCompositeTypeERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEE(
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *oldUnit) {
  QQmlMetaType::deepClearCompositeType(*oldUnit);
}

//  int QQmlMetaType::countInternalCompositeTypeSelfReferences(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QQmlMetaType40countInternalCompositeTypeSelfReferencesERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEE(
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit) {
  return QQmlMetaType::countInternalCompositeTypeSelfReferences(
      *compilationUnit);
}

//  QQmlMetaType::~QQmlMetaType()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaTypeD1Ev(QQmlMetaType *self) {
  delete self;
}

//  a QList<QQmlDirParser::Import> a ritual of QQmlMetaType gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlMetaType__QList_QQmlDirParser_Import(
    QList<QQmlDirParser::Import> *self) {
  delete self;
}

//  a QList<QQmlPrivate::AutoParentFunction> a ritual of QQmlMetaType gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlMetaType__QList_QQmlPrivate_AutoParentFunction(
    QList<QQmlPrivate::AutoParentFunction> *self) {
  delete self;
}

//  a QList<QQmlProxyMetaObject::ProxyData> a ritual of QQmlMetaType gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlMetaType__QList_QQmlProxyMetaObject_ProxyData(
    QList<QQmlProxyMetaObject::ProxyData> *self) {
  delete self;
}

//  static void QQmlMetaType::removeQQmlTypePrivate<QHash<int,
//      QQmlTypePrivate *>>(QHash<int, QQmlTypePrivate *> &container, const
//      QQmlTypePrivate *reference)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType21removeQQmlTypePrivateI5QHashIiP15QQmlTypePrivateEEEvRT_PKS2_(
    QHash<int, QQmlTypePrivate *> *container,
    const QQmlTypePrivate *reference) {
  QQmlMetaType::removeQQmlTypePrivate<QHash<int, QQmlTypePrivate *>>(
      *container, reference);
}

//  static void QQmlMetaType::removeQQmlTypePrivate<QMultiHash<QString, const
//      QQmlTypePrivate *>>(QMultiHash<QString, const QQmlTypePrivate *>
//      &container, const QQmlTypePrivate *reference)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType21removeQQmlTypePrivateI10QMultiHashI7QStringPK15QQmlTypePrivateEEEvRT_S5_(
    QMultiHash<QString, const QQmlTypePrivate *> *container,
    const QQmlTypePrivate *reference) {
  QQmlMetaType::removeQQmlTypePrivate<QMultiHash<QString, const QQmlTypePrivate *>>(
      *container, reference);
}

//  static void QQmlMetaType::removeQQmlTypePrivate<QHash<QUrl, const
//      QQmlTypePrivate *>>(QHash<QUrl, const QQmlTypePrivate *> &container,
//      const QQmlTypePrivate *reference)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType21removeQQmlTypePrivateI5QHashI4QUrlPK15QQmlTypePrivateEEEvRT_S5_(
    QHash<QUrl, const QQmlTypePrivate *> *container,
    const QQmlTypePrivate *reference) {
  QQmlMetaType::removeQQmlTypePrivate<QHash<QUrl, const QQmlTypePrivate *>>(
      *container, reference);
}

//  static void QQmlMetaType::removeQQmlTypePrivate<QMultiHash<const
//      QMetaObject *, const QQmlTypePrivate *>>(QMultiHash<const QMetaObject
//      *, const QQmlTypePrivate *> &container, const QQmlTypePrivate
//      *reference)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType21removeQQmlTypePrivateI10QMultiHashIPK11QMetaObjectPK15QQmlTypePrivateEEEvRT_S7_(
    QMultiHash<const QMetaObject *, const QQmlTypePrivate *> *container,
    const QQmlTypePrivate *reference) {
  QQmlMetaType::removeQQmlTypePrivate<QMultiHash<const QMetaObject *, const QQmlTypePrivate *>>(
      *container, reference);
}

//  static void QQmlMetaType::removeFromInlineComponents<QHash<QUrl, const
//      QQmlTypePrivate *>>(QHash<QUrl, const QQmlTypePrivate *> &container,
//      const QQmlTypePrivate *reference)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlMetaType26removeFromInlineComponentsI5QHashI4QUrlPK15QQmlTypePrivateEEEvRT_S5_(
    QHash<QUrl, const QQmlTypePrivate *> *container,
    const QQmlTypePrivate *reference) {
  QQmlMetaType::removeFromInlineComponents<
      QHash<QUrl, const QQmlTypePrivate *>>(*container, reference);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlMetaType::QQmlMetaType()
extern "C" Q_DECL_EXPORT
QQmlMetaType *ritual_ZN12QQmlMetaTypeC1Ev() {
  return new QQmlMetaType();
}

//  QQmlMetaType::QQmlMetaType(const QQmlMetaType &other)
extern "C" Q_DECL_EXPORT
QQmlMetaType *ritual_ZN12QQmlMetaTypeC1ERKS_(const QQmlMetaType *other) {
  return new QQmlMetaType(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlMetaType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlMetaType() {
  return new QMetaType(QMetaType::fromType<QQmlMetaType>());
}
