//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertycachecreator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycachecreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycachecreator_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlpropertyresolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmlpropertycachecreator.cpp, line 65, as _ZN31QQmlBindingInstantiationContextC1EiPKN3QV412CompiledData7BindingERK7QStringRKN17QQmlPropertyCache8ConstPtrE
inline QQmlBindingInstantiationContext::QQmlBindingInstantiationContext(
        int referencingObjectIndex,
        const QV4::CompiledData::Binding *instantiatingBinding,
        const QString &instantiatingPropertyName,
        const QQmlPropertyCache::ConstPtr &referencingObjectPropertyCache)
    : referencingObjectIndex(referencingObjectIndex)
    , instantiatingBinding(instantiatingBinding)
    , instantiatingPropertyName(instantiatingPropertyName)
    , referencingObjectPropertyCache(referencingObjectPropertyCache)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmlpropertycachecreator.cpp, line 77, as _ZN31QQmlBindingInstantiationContext28resolveInstantiatingPropertyEv
inline bool QQmlBindingInstantiationContext::resolveInstantiatingProperty()
{
    if (!instantiatingBinding
           || instantiatingBinding->type() != QV4::CompiledData::Binding::Type_GroupProperty) {
        return true;
    }

    if (!referencingObjectPropertyCache)
        return false;

    Q_ASSERT(referencingObjectIndex >= 0);
    Q_ASSERT(instantiatingBinding->propertyNameIndex != 0);

    bool notInRevision = false;
    instantiatingProperty = QQmlPropertyResolver(referencingObjectPropertyCache)
                                    .property(instantiatingPropertyName, &notInRevision,
                                              QQmlPropertyResolver::IgnoreRevision);
    return instantiatingProperty != nullptr;
}

//  from ../qtdeclarative/src/qml/qml/qqmlpropertycachecreator.cpp, line 97, as _ZNK31QQmlBindingInstantiationContext26instantiatingPropertyCacheEv
inline QQmlPropertyCache::ConstPtr QQmlBindingInstantiationContext::instantiatingPropertyCache() const
{
    if (instantiatingProperty) {
        if (instantiatingProperty->isQObject()) {
            // rawPropertyCacheForType assumes a given unspecified version means "any version".
            // There is another overload that takes no version, which we shall not use here.
            auto result = QQmlMetaType::rawPropertyCacheForType(instantiatingProperty->propType(),
                                                         instantiatingProperty->typeVersion());
            if (result)
                return result;
            /* We might end up here if there's a grouped property, and the type hasn't been registered.
               Still try to get a property cache, as long as the type of the property is well-behaved
               (i.e., not dynamic)*/
            if (auto metaObject = instantiatingProperty->propType().metaObject(); metaObject) {
                // we'll warn about dynamic meta-object later in the property validator
                if (!(QMetaObjectPrivate::get(metaObject)->flags & DynamicMetaObject))
                    return QQmlMetaType::propertyCache(metaObject);
            }
            // fall through intentional
        } else if (const QMetaObject *vtmo = QQmlMetaType::metaObjectForValueType(instantiatingProperty->propType())) {
            return QQmlMetaType::propertyCache(vtmo, instantiatingProperty->typeVersion());
        }
    }
    return QQmlPropertyCache::ConstPtr();
}
//  -----------------------------------------------------------------------

//  QQmlBindingInstantiationContext::QQmlBindingInstantiationContext()
extern "C" Q_DECL_EXPORT
QQmlBindingInstantiationContext *ritual_ZN31QQmlBindingInstantiationContextC1Ev() {
  return new QQmlBindingInstantiationContext();
}

//  QQmlBindingInstantiationContext::QQmlBindingInstantiationContext(int
//      referencingObjectIndex, const QV4::CompiledData::Binding
//      *instantiatingBinding, const QString &instantiatingPropertyName,
//      const QQmlPropertyCache::ConstPtr &referencingObjectPropertyCache)
extern "C" Q_DECL_EXPORT
QQmlBindingInstantiationContext *ritual_ZN31QQmlBindingInstantiationContextC1EiPKN3QV412CompiledData7BindingERK7QStringRKN17QQmlPropertyCache8ConstPtrE(
    int referencingObjectIndex,
    const QV4::CompiledData::Binding *instantiatingBinding,
    const QString *instantiatingPropertyName,
    const QQmlPropertyCache::ConstPtr *referencingObjectPropertyCache) {
  return new QQmlBindingInstantiationContext(
      referencingObjectIndex,
      instantiatingBinding,
      *instantiatingPropertyName,
      *referencingObjectPropertyCache);
}

//  bool QQmlBindingInstantiationContext::resolveInstantiatingProperty()
extern "C" Q_DECL_EXPORT
bool ritual_ZN31QQmlBindingInstantiationContext28resolveInstantiatingPropertyEv(
    QQmlBindingInstantiationContext *self) {
  return self->resolveInstantiatingProperty();
}

//  QQmlPropertyCache::ConstPtr
//      QQmlBindingInstantiationContext::instantiatingPropertyCache() const
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZNK31QQmlBindingInstantiationContext26instantiatingPropertyCacheEv(
    const QQmlBindingInstantiationContext *self) {
  return new QQmlPropertyCache::ConstPtr(self->instantiatingPropertyCache());
}

//  QQmlBindingInstantiationContext::~QQmlBindingInstantiationContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlBindingInstantiationContextD1Ev(
    QQmlBindingInstantiationContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlBindingInstantiationContext::QQmlBindingInstantiationContext(const
//      QQmlBindingInstantiationContext &other)
extern "C" Q_DECL_EXPORT
QQmlBindingInstantiationContext *ritual_ZN31QQmlBindingInstantiationContextC1ERKS_(
    const QQmlBindingInstantiationContext *other) {
  return new QQmlBindingInstantiationContext(*other);
}

//  reads the data member int
//      QQmlBindingInstantiationContext::referencingObjectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_31QQmlBindingInstantiationContext22referencingObjectIndex(
    QQmlBindingInstantiationContext *self) {
  return self->referencingObjectIndex;
}

//  writes the data member int
//      QQmlBindingInstantiationContext::referencingObjectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_31QQmlBindingInstantiationContext22referencingObjectIndex(
    QQmlBindingInstantiationContext *self,
    int value) {
  self->referencingObjectIndex = value;
}

//  reads the data member const QV4::CompiledData::Binding *
//      QQmlBindingInstantiationContext::instantiatingBinding
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Binding *ritual_get_31QQmlBindingInstantiationContext20instantiatingBinding(
    QQmlBindingInstantiationContext *self) {
  return self->instantiatingBinding;
}

//  writes the data member const QV4::CompiledData::Binding *
//      QQmlBindingInstantiationContext::instantiatingBinding
extern "C" Q_DECL_EXPORT
void ritual_set_31QQmlBindingInstantiationContext20instantiatingBinding(
    QQmlBindingInstantiationContext *self,
    const QV4::CompiledData::Binding *value) {
  self->instantiatingBinding = value;
}

//  reads the data member QString
//      QQmlBindingInstantiationContext::instantiatingPropertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QQmlBindingInstantiationContext25instantiatingPropertyName(
    QQmlBindingInstantiationContext *self) {
  return new QString(self->instantiatingPropertyName);
}

//  writes the data member QString
//      QQmlBindingInstantiationContext::instantiatingPropertyName
extern "C" Q_DECL_EXPORT
void ritual_set_31QQmlBindingInstantiationContext25instantiatingPropertyName(
    QQmlBindingInstantiationContext *self,
    const QString *value) {
  self->instantiatingPropertyName = *value;
}

//  reads the data member QQmlPropertyCache::ConstPtr
//      QQmlBindingInstantiationContext::referencingObjectPropertyCache
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_get_31QQmlBindingInstantiationContext30referencingObjectPropertyCache(
    QQmlBindingInstantiationContext *self) {
  return &self->referencingObjectPropertyCache;
}

//  writes the data member QQmlPropertyCache::ConstPtr
//      QQmlBindingInstantiationContext::referencingObjectPropertyCache
extern "C" Q_DECL_EXPORT
void ritual_set_31QQmlBindingInstantiationContext30referencingObjectPropertyCache(
    QQmlBindingInstantiationContext *self,
    const QQmlPropertyCache::ConstPtr *value) {
  self->referencingObjectPropertyCache = *value;
}

//  reads the data member const QQmlPropertyData *
//      QQmlBindingInstantiationContext::instantiatingProperty
extern "C" Q_DECL_EXPORT
const QQmlPropertyData *ritual_get_31QQmlBindingInstantiationContext21instantiatingProperty(
    QQmlBindingInstantiationContext *self) {
  return self->instantiatingProperty;
}

//  writes the data member const QQmlPropertyData *
//      QQmlBindingInstantiationContext::instantiatingProperty
extern "C" Q_DECL_EXPORT
void ritual_set_31QQmlBindingInstantiationContext21instantiatingProperty(
    QQmlBindingInstantiationContext *self,
    const QQmlPropertyData *value) {
  self->instantiatingProperty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlBindingInstantiationContext, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlBindingInstantiationContext() {
  return new QMetaType(QMetaType::fromType<QQmlBindingInstantiationContext>());
}
