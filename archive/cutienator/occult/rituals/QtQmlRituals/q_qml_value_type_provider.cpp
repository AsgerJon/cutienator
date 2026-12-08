//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
//  are lost.
//  Edited by hand on 2026-12-05: the rituals of both populateValueType
//  and of createValueType taking a QJSValue, a QV4::Value or a QVariant
//  were refused by the linker on every system, because QtQml exports
//  none of them. Their code and every helper they use is now copied
//  from Qt's qqmlglobal.cpp into the block below, as constructValueType
//  already was; createValueType taking a QString is copied too, so its
//  ritual no longer leans on the copy in q_qml_property_validator.cpp.
//  The copied coerceToJSValue lost a stray 'inline' before 'template'
//  and gained Qt's nullValue above it, which it calls.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmltype_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qjsvalue_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/qqmlengine.h>
#include <QtCore/private/qvariant_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdebug.h>
#include <QtCore/qstringlist.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 19, as local:qqmlglobal.cpp:printConversionWarning
static void printConversionWarning(QV4::ExecutionEngine *engine, const QString &propertyValue,
                                   const QString &propertyType, const QString &propertyName) {
    auto stackTrace = engine->stackTrace(1);
    QString errorLocation;
    if (!stackTrace.isEmpty()) {
        const auto& stackTop = stackTrace[0];
        errorLocation = QString::fromLatin1("%1:%2: ").arg(stackTop.source, QString::number(stackTop.line));
    }
    qWarning().noquote()
        << QLatin1String("%4Could not convert %1 to %2 for property %3")
                .arg(propertyValue, propertyType, propertyName, errorLocation);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 33, as local:qqmlglobal.cpp:isConstructibleMetaType
static bool isConstructibleMetaType(const QMetaType metaType)
{
    switch (metaType.id()) {
        // The builtins are not constructible this way.
        case QMetaType::Void:
        case QMetaType::Nullptr:
        case QMetaType::QVariant:
        case QMetaType::Int:
        case QMetaType::UInt:
        case QMetaType::LongLong:
        case QMetaType::ULongLong:
        case QMetaType::Float:
        case QMetaType::Double:
        case QMetaType::Long:
        case QMetaType::ULong:
        case QMetaType::Short:
        case QMetaType::UShort:
        case QMetaType::Char:
        case QMetaType::SChar:
        case QMetaType::UChar:
        case QMetaType::QChar:
        case QMetaType::QString:
        case QMetaType::Bool:
        case QMetaType::QDateTime:
        case QMetaType::QDate:
        case QMetaType::QTime:
        case QMetaType::QUrl:
        case QMetaType::QRegularExpression:
        case QMetaType::QByteArray:
        case QMetaType::QLocale:
        return false;
    default:
        break;
    }

    // QJSValue is also builtin
    if (metaType == QMetaType::fromType<QJSValue>())
        return false;

    // We also don't want to construct pointers of any kind, or lists, or enums.
    if (metaType.flags() &
            (QMetaType::PointerToQObject
             | QMetaType::IsEnumeration
             | QMetaType::SharedPointerToQObject
             | QMetaType::WeakPointerToQObject
             | QMetaType::TrackingPointerToQObject
             | QMetaType::IsUnsignedEnumeration
             | QMetaType::PointerToGadget
             | QMetaType::IsPointer
             | QMetaType::IsQmlList)) {
        return false;
    }

    return true;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 89, as local:qqmlglobal.cpp:nullValue
template<typename JSValue>
JSValue nullValue()
{
    if constexpr (std::is_same_v<JSValue, QJSValue>)
        return QJSValue::NullValue;
    if constexpr (std::is_same_v<JSValue, QJSPrimitiveValue>)
        return QJSPrimitiveNull();
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 98, as local:qqmlglobal.cpp:coerceToJSValue
template<typename JSValue>
bool coerceToJSValue(QMetaType fromType, const void *from, JSValue *to)
{
    if (!fromType.isValid()) {
        *to = JSValue();
        return true;
    }

    if ((fromType.flags() & QMetaType::PointerToQObject)
            && *static_cast<QObject *const *>(from) == nullptr) {
        *to = nullValue<JSValue>();
        return true;
    }

    switch (fromType.id()) {
    case QMetaType::Void:
        *to = JSValue();
        return true;
    case QMetaType::Bool:
        *to = JSValue(*static_cast<const bool *>(from));
        return true;
    case QMetaType::Int:
        *to = JSValue(*static_cast<const int *>(from));
        return true;
    case QMetaType::Double:
        *to = JSValue(*static_cast<const double *>(from));
        return true;
    case QMetaType::QString:
        *to = JSValue(*static_cast<const QString *>(from));
        return true;
    case QMetaType::Nullptr:
        *to = nullValue<JSValue>();
        return true;
    }

    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 136, as local:qqmlglobal.cpp:coerceValue
static bool coerceValue(
        QMetaType fromType, const void *from, QMetaType toType, void *to,
        QV4::ExecutionEngine *engine)
{
    // We would like to convert via metaTypeFromJS here, but that would allow conversion of
    // anything to numbers and strings. That would mean a value type with a ctor that takes
    // a number or a string would be constructible from any other value. While this would be
    // quite JavaScript-y, it's probably too permissive here.

    if (QMetaType::convert(fromType, from, toType, to))
        return true;

    if (toType == QMetaType::fromType<QJSPrimitiveValue>())
        return coerceToJSValue(fromType, from, static_cast<QJSPrimitiveValue *>(to));

    if (toType == QMetaType::fromType<QJSValue>()) {
        if (coerceToJSValue(fromType, from, static_cast<QJSValue *>(to)))
            return true;

        if (!engine)
            return false;

        QV4::Scope scope(engine);
        QV4::ScopedValue v(scope, scope.engine->metaTypeToJS(fromType, from));
        *static_cast<QJSValue *>(to) = QJSValuePrivate::fromReturnedValue(v->asReturnedValue());
        return true;
    }

    if (toType == QMetaType::fromType<QJSManagedValue>()) {
        if (!engine)
            return false;

        QV4::Scope scope(engine);
        QV4::ScopedValue v(scope, scope.engine->metaTypeToJS(fromType, from));
        *static_cast<QJSManagedValue *>(to) = QJSManagedValue(
                QJSValuePrivate::fromReturnedValue(v->asReturnedValue()), engine->jsEngine());
        return true;
    }


    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 179, as local:qqmlglobal.cpp:createVariantData
static void *createVariantData(QMetaType type, QVariant *variant)
{
    const QtPrivate::QMetaTypeInterface *iface = type.iface();
    QVariant::Private *d = &variant->data_ptr();
    Q_ASSERT(d->is_null && !d->is_shared);
    *d = QVariant::Private(iface);
    if (QVariant::Private::canUseInternalSpace(iface))
        return d->data.data;

    // This is not exception safe.
    // If your value type throws an exception from its ctor bad things will happen anyway.
    d->data.shared = QVariant::PrivateShared::create(iface->size, iface->alignment);
    d->is_shared = true;
    return d->data.shared->data();
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 195, as local:qqmlglobal.cpp:callConstructor
static void callConstructor(
        const QMetaObject *targetMetaObject, int i, void **args, int argc, void *target)
{
    Q_ALLOCA_INIT();
    Q_ALLOCA_VAR(void *, p, (argc + 1) * sizeof(void *));
    p[0] = target;
    memcpy(p + 1, args, argc * sizeof(void *));
    targetMetaObject->static_metacall(QMetaObject::ConstructInPlace, i, p);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 205, as local:qqmlglobal.cpp:callConstructor@205
static void callConstructor(
        const QMetaObject *targetMetaObject, int i, void *source, void *target)
{
    void *p[] = { target, source };
    targetMetaObject->static_metacall(QMetaObject::ConstructInPlace, i, p);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 213, as local:qqmlglobal.cpp:fromVerifiedType
template<typename Allocate>
static void fromVerifiedType(
        const QMetaObject *targetMetaObject, int ctorIndex, void **args,
        Allocate &&allocate)
{
    const QMetaMethod ctor = targetMetaObject->constructor(ctorIndex);
    callConstructor(targetMetaObject, ctorIndex, args, ctor.parameterCount(), allocate());
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 223, as local:qqmlglobal.cpp:fromMatchingType
template<typename Allocate, typename Retrieve>
static bool fromMatchingType(
        const QMetaObject *targetMetaObject, Allocate &&allocate, Retrieve &&retrieve,
        QV4::ExecutionEngine *engine)
{
    const int end = targetMetaObject->constructorCount();
    for (int i = 0; i < end; ++i) {
        // Try construction from exact matches. (Score 0)
        const QMetaMethod ctor = targetMetaObject->constructor(i);
        if (ctor.parameterCount() != 1)
            continue;

        if (retrieve([&](QMetaType sourceMetaType, void *sourceData) {
            if (sourceMetaType != ctor.parameterMetaType(0))
                return false;
            callConstructor(targetMetaObject, i, sourceData, allocate());
            return true;
        })) {
            return true;
        }
    }

    for (int i = 0; i < end; ++i) {
        // Try construction from derived types. (Score 1)
        const QMetaMethod ctor = targetMetaObject->constructor(i);
        if (ctor.parameterCount() != 1)
            continue;

        const QMetaType parameterType = ctor.parameterMetaType(0);
        const QMetaObject *parameterMetaObject = parameterType.metaObject();
        if (!parameterMetaObject)
            continue;

        if (retrieve([&](QMetaType sourceMetaType, void *sourceData) {
            Q_ASSERT(sourceMetaType != parameterType);
            if (const QMetaObject *sourceMetaObject = sourceMetaType.metaObject();
                    sourceMetaObject && sourceMetaObject->inherits(parameterMetaObject)) {
                callConstructor(targetMetaObject, i, sourceData, allocate());
                return true;
            }
            return false;
        })) {
            return true;
        }
    }

    for (int i = 0; i < end; ++i) {
        // Try construction from converted types.
        // Do not recursively try to create parameters here. This may end up in infinite recursion.

        const QMetaMethod ctor = targetMetaObject->constructor(i);
        if (ctor.parameterCount() != 1)
            continue;

        const QMetaType parameterType = ctor.parameterMetaType(0);

        if (retrieve([&](QMetaType sourceMetaType, void *sourceData) {
            QVariant converted(parameterType);
            if (coerceValue(sourceMetaType, sourceData, parameterType, converted.data(), engine)) {
                callConstructor(targetMetaObject, i, converted.data(), allocate());
                return true;
            }

            return false;
        })) {
            return true;
        }
    }

    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 295, as local:qqmlglobal.cpp:fromMatchingType@295
template<typename Allocate>
static bool fromMatchingType(
        const QMetaObject *targetMetaObject, const QV4::Value &source, Allocate &&allocate,
        QV4::ExecutionEngine *engine)
{
    QVariant variant;
    return fromMatchingType(targetMetaObject, std::forward<Allocate>(allocate), [&](auto callback) {
        if (!variant.isValid())
            variant = QV4::ExecutionEngine::toVariant(source, QMetaType());
        return callback(variant.metaType(), variant.data());
    }, engine);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 308, as local:qqmlglobal.cpp:fromMatchingType@308
template<typename Allocate>
static bool fromMatchingType(
        const QMetaObject *targetMetaObject, QVariant source, Allocate &&allocate,
        QV4::ExecutionEngine *engine)
{
    return fromMatchingType(targetMetaObject, std::forward<Allocate>(allocate), [&](auto callback) {
        return callback(source.metaType(), source.data());
    }, engine);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 318, as local:qqmlglobal.cpp:fromString
template<typename Allocate>
static bool fromString(const QMetaObject *mo, QString s, Allocate &&allocate)
{
    for (int i = 0, end = mo->constructorCount(); i < end; ++i) {
        const QMetaMethod ctor = mo->constructor(i);
        if (ctor.parameterCount() != 1)
            continue;

        if (ctor.parameterMetaType(0) == QMetaType::fromType<QString>()) {
            callConstructor(mo, i, &s, allocate());
            return true;
        }
    }

    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 335, as local:qqmlglobal.cpp:doWriteProperty
template<typename Get, typename Convert>
static bool doWriteProperty(
        const QMetaProperty &metaProperty, void *target, Get &&get, Convert &&convert,
        QV4::ExecutionEngine *engine)
{
    const QMetaType propertyType = metaProperty.metaType();
    QVariant property = get(propertyType);
    if (property.metaType() == propertyType) {
        metaProperty.writeOnGadget(target, std::move(property));
        return true;
    }

    QVariant converted = convert(propertyType);
    if (converted.isValid()) {
        metaProperty.writeOnGadget(target, std::move(converted));
        return true;
    }

    converted = QVariant(propertyType);
    if (coerceValue(
                property.metaType(), property.constData(), propertyType, converted.data(),
                engine)) {
        metaProperty.writeOnGadget(target, std::move(converted));
        return true;
    }

    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 364, as local:qqmlglobal.cpp:doWriteProperties
static void doWriteProperties(
        const QMetaObject *targetMetaObject, void *target, const QV4::Value &source,
        QV4::ExecutionEngine *engine)
{
    const QV4::Object *o = static_cast<const QV4::Object *>(&source);
    QV4::Scope scope(o->engine());
    QV4::ScopedObject object(scope, o);

    for (int i = 0; i < targetMetaObject->propertyCount(); ++i) {
        const QMetaProperty metaProperty = targetMetaObject->property(i);
        const QString propertyName = QString::fromUtf8(metaProperty.name());

        QV4::ScopedString v4PropName(scope, scope.engine->newString(propertyName));
        QV4::ScopedValue v4PropValue(scope, object->get(v4PropName));

        // We assume that data is freshly constructed.
        // There is no point in reset()'ing properties of a freshly created object.
        if (v4PropValue->isUndefined())
            continue;

        if (doWriteProperty(metaProperty, target, [&](const QMetaType &propertyType) {
            return QV4::ExecutionEngine::toVariant(v4PropValue, propertyType);
        }, [&](const QMetaType &propertyType) {
            return QQmlValueTypeProvider::createValueType(v4PropValue, propertyType, engine);
        }, engine)) {
            continue;
        }

        const QMetaType propertyType = metaProperty.metaType();
        QVariant property = QV4::ExecutionEngine::toVariant(v4PropValue, propertyType);
        if (property.metaType() == propertyType) {
            metaProperty.writeOnGadget(target, std::move(property));
            continue;
        }

        QVariant converted = QQmlValueTypeProvider::createValueType(
                v4PropValue, propertyType, engine);
        if (converted.isValid()) {
            metaProperty.writeOnGadget(target, std::move(converted));
            continue;
        }

        converted = QVariant(propertyType);
        if (coerceValue(
                    property.metaType(), property.constData(), propertyType, converted.data(),
                    engine)) {
            metaProperty.writeOnGadget(target, std::move(converted));
            continue;
        }

        printConversionWarning(engine, v4PropValue->toQStringNoThrow(),
                               QString::fromUtf8(propertyType.name()), propertyName);
    }
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 419, as local:qqmlglobal.cpp:byProperties
static QVariant byProperties(
    const QMetaObject *targetMetaObject, QMetaType metaType, const QV4::Value &source,
        QV4::ExecutionEngine *engine)
{
    if (!source.isObject() || !targetMetaObject)
        return QVariant();

    QVariant result(metaType);
    doWriteProperties(targetMetaObject, result.data(), source, engine);
    return result;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 431, as local:qqmlglobal.cpp:doWriteProperties@431
template<typename Read>
static void doWriteProperties(
    const QMetaObject *targetMetaObject, void *target,
    const QMetaObject *sourceMetaObject, Read &&read, QV4::ExecutionEngine *engine)
{
    for (int i = 0; i < targetMetaObject->propertyCount(); ++i) {
        const QMetaProperty metaProperty = targetMetaObject->property(i);

        const int sourceProperty = sourceMetaObject->indexOfProperty(metaProperty.name());

        // We assume that data is freshly constructed.
        // There is no point in reset()'ing properties of a freshly created object.
        if (sourceProperty == -1)
            continue;

        const QMetaType propertyType = metaProperty.metaType();
        QVariant property = read(sourceMetaObject, sourceProperty);
        if (property.metaType() == propertyType) {
            metaProperty.writeOnGadget(target, std::move(property));
            continue;
        }

        QVariant converted = QQmlValueTypeProvider::createValueType(property, propertyType, engine);
        if (converted.isValid()) {
            metaProperty.writeOnGadget(target, std::move(converted));
            continue;
        }

        converted = QVariant(propertyType);
        if (coerceValue(
                    property.metaType(), property.constData(), propertyType, converted.data(),
                    engine)) {
            metaProperty.writeOnGadget(target, std::move(converted));
            continue;
        }

        printConversionWarning(engine, QDebug::toString(property),
                               QString::fromUtf8(propertyType.name()),
                               QString::fromUtf8(metaProperty.name()));
    }
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 474, as local:qqmlglobal.cpp:doWriteProperties@474
static void doWriteProperties(
        const QMetaObject *targetMeta, void *target, QObject *source, QV4::ExecutionEngine *engine)
{
    doWriteProperties(
            targetMeta, target, source->metaObject(),
            [source](const QMetaObject *sourceMetaObject, int sourceProperty) {
        return sourceMetaObject->property(sourceProperty).read(source);
    }, engine);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 484, as local:qqmlglobal.cpp:byProperties@484
static QVariant byProperties(
        const QMetaObject *targetMetaObject, QMetaType targetMetaType, QObject *source,
        QV4::ExecutionEngine *engine)
{
    if (!source || !targetMetaObject)
        return QVariant();

    QVariant result(targetMetaType);
    doWriteProperties(targetMetaObject, result.data(), source, engine);
    return result;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 496, as local:qqmlglobal.cpp:byProperties@496
static QVariant byProperties(
        const QMetaObject *targetMetaObject, QMetaType targetMetaType,
        const QMetaObject *sourceMetaObject, const void *source, QV4::ExecutionEngine *engine)
{
    if (!source || !sourceMetaObject || !targetMetaObject)
        return QVariant();

    QVariant result(targetMetaType);
    doWriteProperties(
            targetMetaObject, result.data(), sourceMetaObject,
            [source](const QMetaObject *sourceMetaObject, int sourceProperty) {
        return sourceMetaObject->property(sourceProperty).readOnGadget(source);
    }, engine);
    return result;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 512, as local:qqmlglobal.cpp:doWriteProperties@512
template<typename Map>
void doWriteProperties(
        const QMetaObject *targetMetaObject, void *target, const Map &source,
        QV4::ExecutionEngine *engine)
{
    for (int i = 0; i < targetMetaObject->propertyCount(); ++i) {
        const QMetaProperty metaProperty = targetMetaObject->property(i);

        // We assume that data is freshly constructed.
        // There is no point in reset()'ing properties of a freshly created object.
        const auto it = source.constFind(QString::fromUtf8(metaProperty.name()));
        if (it == source.constEnd())
            continue;

        const QMetaType propertyType = metaProperty.metaType();
        QVariant property = *it;
        if (property.metaType() == propertyType) {
            metaProperty.writeOnGadget(target, std::move(property));
            continue;
        }

        QVariant converted = QQmlValueTypeProvider::createValueType(property, propertyType, engine);
        if (converted.isValid()) {
            metaProperty.writeOnGadget(target, std::move(converted));
            continue;
        }

        converted = QVariant(propertyType);
        if (coerceValue(
                    property.metaType(), property.constData(), propertyType, converted.data(),
                    engine)) {
            metaProperty.writeOnGadget(target, std::move(converted));
            continue;
        }

        printConversionWarning(engine, QDebug::toString(property),
                               QString::fromUtf8(propertyType.name()),
                               QString::fromUtf8(metaProperty.name()));
    }
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 553, as local:qqmlglobal.cpp:byProperties@553
template<typename Map>
QVariant byProperties(
        const QMetaObject *targetMetaObject, QMetaType targetMetaType, const Map &source,
        QV4::ExecutionEngine *engine)
{
    QVariant result(targetMetaType);
    doWriteProperties(targetMetaObject, result.data(), source, engine);
    return result;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 563, as local:qqmlglobal.cpp:byProperties@563
static QVariant byProperties(
        const QMetaObject *targetMetaObject, QMetaType targetMetaType, const QVariant &source,
        QV4::ExecutionEngine *engine)
{
    if (!targetMetaObject)
        return QVariant();

    if (source.metaType() == QMetaType::fromType<QJSValue>()) {
        QJSValue val = source.value<QJSValue>();
        // Generally, the GC might collect a Value at any point so that
        // a `ScopedValue` should be used.
        // In this case, the Value is tied to a `QJSValue` which is
        // persistent to the GC and thus fromReturnedValue is safe.
        return byProperties(
                targetMetaObject, targetMetaType,
                QV4::Value::fromReturnedValue(QJSValuePrivate::asReturnedValue(&val)),
                engine);
    }

    if (source.metaType() == QMetaType::fromType<QVariantMap>()) {
        return byProperties(
                targetMetaObject, targetMetaType,
                *static_cast<const QVariantMap *>(source.constData()), engine);
    }

    if (source.metaType() == QMetaType::fromType<QVariantHash>()) {
        return byProperties(
                targetMetaObject, targetMetaType,
                *static_cast<const QVariantHash *>(source.constData()), engine);
    }

    if (source.metaType().flags() & QMetaType::PointerToQObject)
        return byProperties(targetMetaObject, targetMetaType, source.value<QObject *>(), engine);

    if (const QMetaObject *sourceMeta = QQmlMetaType::metaObjectForValueType(source.metaType())) {
        return byProperties(
                targetMetaObject, targetMetaType, sourceMeta, source.constData(), engine);
    }

    return QVariant();
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 605, as local:qqmlglobal.cpp:createOrConstructValueType
template<typename Allocate, typename DefaultConstruct>
bool createOrConstructValueType(
        const QQmlType &targetType, const QV4::Value &source,
        Allocate &&allocate, DefaultConstruct &&defaultConstruct, QV4::ExecutionEngine *engine)
{
    const auto warn = [&](const QMetaObject *targetMetaObject) {
        qWarning().noquote()
                << "Could not find any constructor for value type"
                << targetMetaObject->className() << "to call with value"
                << source.toQStringNoThrow();
    };

    if (targetType.canPopulateValueType()) {
        if (const QMetaObject *targetMetaObject = targetType.metaObjectForValueType()) {
            if (source.isObject()) {
                doWriteProperties(targetMetaObject, defaultConstruct(), source, engine);
                return true;
            }
            if (targetType.canConstructValueType()) {
                if (fromMatchingType(targetMetaObject, source, allocate, engine))
                    return true;
                warn(targetMetaObject);
            }
        }
    } else if (targetType.canConstructValueType()) {
        if (const QMetaObject *targetMetaObject = targetType.metaObjectForValueType()) {
            if (fromMatchingType(targetMetaObject, source, allocate, engine))
                return true;
            warn(targetMetaObject);
        }
    }

    if (const auto valueTypeFunction = targetType.createValueTypeFunction()) {
        const QVariant result
            = valueTypeFunction(QJSValuePrivate::fromReturnedValue(source.asReturnedValue()));
        const QMetaType resultType = result.metaType();
        if (resultType == targetType.typeId()) {
            resultType.construct(allocate(), result.constData());
            return true;
        }
    }

    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 650, as local:qqmlglobal.cpp:createOrConstructValueType@650
template<typename Allocate, typename DefaultConstruct>
bool createOrConstructValueType(
        const QQmlType &targetType, QMetaType sourceMetaType, void *source,
        Allocate &&allocate, DefaultConstruct &&defaultConstruct, QV4::ExecutionEngine *engine)
{

    const auto warn = [&](const QMetaObject *targetMetaObject) {
        qWarning().noquote()
            << "Could not find any constructor for value type"
            << targetMetaObject->className() << "to call with value" << source;
    };

    if (targetType.canPopulateValueType()) {
        if (const QMetaObject *targetMetaObject = targetType.metaObjectForValueType()) {
            if (const QMetaObject *sourceMetaObject
                    = QQmlMetaType::metaObjectForValueType(sourceMetaType)) {
                doWriteProperties(
                    targetMetaObject, defaultConstruct(), sourceMetaObject,
                    [&source](const QMetaObject *sourceMetaObject, int sourceProperty) {
                        return sourceMetaObject->property(sourceProperty).readOnGadget(source);
                    }, engine);
                return true;
            }

            if (sourceMetaType == QMetaType::fromType<QVariantMap>()) {
                doWriteProperties(
                        targetMetaObject, defaultConstruct(),
                        *static_cast<const QVariantMap *>(source), engine);
                return true;
            }

            if (sourceMetaType == QMetaType::fromType<QVariantHash>()) {
                doWriteProperties(
                        targetMetaObject, defaultConstruct(),
                        *static_cast<const QVariantHash *>(source), engine);
                return true;
            }

            if (sourceMetaType.flags() & QMetaType::PointerToQObject) {
                doWriteProperties(
                        targetMetaObject, defaultConstruct(),
                        *static_cast<QObject *const *>(source), engine);
                return true;
            }
        }
    }

    if (targetType.canConstructValueType()) {
        if (const QMetaObject *targetMetaObject = targetType.metaObjectForValueType()) {
            if (fromMatchingType(
                        targetMetaObject, std::forward<Allocate>(allocate), [&](auto callback) {
                    return callback(sourceMetaType, source);
                }, engine)) {
                return true;
            }
            warn(targetMetaObject);
        }
    }

    return false;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 720, as _ZN21QQmlValueTypeProvider17populateValueTypeE9QMetaTypePvS0_S1_PN3QV415ExecutionEngineE
inline bool QQmlValueTypeProvider::populateValueType(
        QMetaType targetMetaType, void *target, QMetaType sourceMetaType, void *source,
        QV4::ExecutionEngine *engine)
{
    if (sourceMetaType == QMetaType::fromType<QJSValue>()) {
        const QJSValue *val = static_cast<const QJSValue *>(source);
        // Generally, the GC might collect a Value at any point so that
        // a `ScopedValue` should be used.
        // In this case, the Value is tied to a `QJSValue` which is
        // persistent to the GC and thus fromReturnedValue is safe.
        return populateValueType(
            targetMetaType, target,
            QV4::Value::fromReturnedValue(QJSValuePrivate::asReturnedValue(val)),
            engine);
    }

    if (!isConstructibleMetaType(targetMetaType))
        return false;

    return createOrConstructValueType(
            QQmlMetaType::qmlType(targetMetaType), sourceMetaType, source,
            [targetMetaType, target]() {
                targetMetaType.destruct(target);
                return target;
            }, [target]() {
                return target;
            }, engine);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 757, as _ZN21QQmlValueTypeProvider17populateValueTypeE9QMetaTypePvRKN3QV45ValueEPNS2_15ExecutionEngineE
inline bool QQmlValueTypeProvider::populateValueType(
        QMetaType targetMetaType, void *target, const QV4::Value &source,
        QV4::ExecutionEngine *engine)
{
    if (!isConstructibleMetaType(targetMetaType))
        return false;

    return createOrConstructValueType(
        QQmlMetaType::qmlType(targetMetaType), source, [targetMetaType, target]() {
            targetMetaType.destruct(target);
            return target;
        }, [target]() {
            return target;
        }, engine);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 799, as _ZN21QQmlValueTypeProvider18constructValueTypeE9QMetaTypePK11QMetaObjectiPPv
inline QVariant QQmlValueTypeProvider::constructValueType(
        QMetaType targetMetaType, const QMetaObject *targetMetaObject,
        int ctorIndex, void **args)
{
    QVariant result;
    fromVerifiedType(targetMetaObject, ctorIndex, args,
                     [&]() { return createVariantData(targetMetaType, &result); });
    return result;
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 809, as local:qqmlglobal.cpp:fromJSValue
static QVariant fromJSValue(const QQmlType &type, const QJSValue &s, QMetaType metaType)
{
    if (const auto valueTypeFunction = type.createValueTypeFunction()) {
        const QVariant result = valueTypeFunction(s);
        if (result.metaType() == metaType)
            return result;
    }

    return QVariant();
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 820, as _ZN21QQmlValueTypeProvider15createValueTypeERK8QJSValue9QMetaType
inline QVariant QQmlValueTypeProvider::createValueType(const QJSValue &s, QMetaType metaType)
{
    if (!isConstructibleMetaType(metaType))
        return QVariant();
    return fromJSValue(QQmlMetaType::qmlType(metaType), s, metaType);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 827, as _ZN21QQmlValueTypeProvider15createValueTypeERK7QString9QMetaType
inline QVariant QQmlValueTypeProvider::createValueType(const QString &s, QMetaType metaType)
{
    if (!isConstructibleMetaType(metaType))
        return QVariant();
    const QQmlType type = QQmlMetaType::qmlType(metaType);
    if (type.canConstructValueType()) {
        if (const QMetaObject *mo = type.metaObjectForValueType()) {
            QVariant result;
            if (fromString(mo, s, [&]() { return createVariantData(metaType, &result); }))
                return result;
        }
    }

    return fromJSValue(type, s, metaType);
}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 843, as _ZN21QQmlValueTypeProvider15createValueTypeERKN3QV45ValueE9QMetaTypePNS0_15ExecutionEngineE
inline QVariant QQmlValueTypeProvider::createValueType(
        const QV4::Value &s, QMetaType metaType, QV4::ExecutionEngine *engine)
{
    if (!isConstructibleMetaType(metaType))
        return QVariant();
    const QQmlType type = QQmlMetaType::qmlType(metaType);
    const auto warn = [&](const QMetaObject *mo) {
        qWarning().noquote()
                << "Could not find any constructor for value type"
                << mo->className() << "to call with value" << s.toQStringNoThrow();
    };

    if (type.canPopulateValueType()) {
        if (const QMetaObject *mo = type.metaObject()) {
            QVariant result = byProperties(mo, metaType, s, engine);
            if (result.isValid())
                return result;
            if (type.canConstructValueType()) {
                if (fromMatchingType(
                            mo, s, [&]() { return createVariantData(metaType, &result); },
                            engine)) {
                    return result;
                }
                warn(mo);
            }
        }
    } else if (type.canConstructValueType()) {
        if (const QMetaObject *mo = type.metaObject()) {
            QVariant result;
            if (fromMatchingType(
                        mo, s, [&]() { return createVariantData(metaType, &result); },
                        engine)) {
                return result;
            }
            warn(mo);
        }
    }

    return fromJSValue(type, QJSValuePrivate::fromReturnedValue(s.asReturnedValue()), metaType);

}

//  from ../qtdeclarative/src/qml/qml/qqmlglobal.cpp, line 889, as _ZN21QQmlValueTypeProvider15createValueTypeERK8QVariant9QMetaTypePN3QV415ExecutionEngineE
inline QVariant QQmlValueTypeProvider::createValueType(
        const QVariant &s, QMetaType metaType, QV4::ExecutionEngine *engine)
{
    if (!isConstructibleMetaType(metaType))
        return QVariant();
    const QQmlType type = QQmlMetaType::qmlType(metaType);
    const auto warn = [&](const QMetaObject *mo) {
        qWarning().noquote()
                << "Could not find any constructor for value type"
                << mo->className() << "to call with value" << s;
    };

    if (type.canPopulateValueType()) {
        if (const QMetaObject *mo = type.metaObjectForValueType()) {
            QVariant result = byProperties(mo, metaType, s, engine);
            if (result.isValid())
                return result;
            if (type.canConstructValueType()) {
                if (fromMatchingType(
                            mo, s, [&]() { return createVariantData(metaType, &result); },
                            engine)) {
                    return result;
                }
                warn(mo);
            }
        }
    } else if (type.canConstructValueType()) {
        if (const QMetaObject *mo = type.metaObjectForValueType()) {
            QVariant result;
            if (fromMatchingType(
                        mo, s, [&]() { return createVariantData(metaType, &result); },
                        engine)) {
                return result;
            }
            warn(mo);
        }
    }

    return QVariant();
}
//  -----------------------------------------------------------------------

//  void *QQmlValueTypeProvider::heapCreateValueType(const QQmlType
//      &targetType, const QV4::Value &source, QV4::ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQmlValueTypeProvider19heapCreateValueTypeERK8QQmlTypeRKN3QV45ValueEPNS3_15ExecutionEngineE(
    const QQmlType *targetType,
    const QV4::Value *source,
    QV4::ExecutionEngine *engine) {
  return QQmlValueTypeProvider::heapCreateValueType(
      *targetType,
      *source,
      engine);
}

//  QVariant QQmlValueTypeProvider::constructValueType(QMetaType
//      targetMetaType, const QMetaObject *targetMetaObject, int ctorIndex,
//      void **args)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN21QQmlValueTypeProvider18constructValueTypeE9QMetaTypePK11QMetaObjectiPPv(
    const QMetaType *targetMetaType,
    const QMetaObject *targetMetaObject,
    int ctorIndex,
    void **args) {
  return new QVariant(
      QQmlValueTypeProvider::constructValueType(
          *targetMetaType,
          targetMetaObject,
          ctorIndex,
          args));
}

//  QQmlValueTypeProvider::~QQmlValueTypeProvider()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlValueTypeProviderD1Ev(QQmlValueTypeProvider *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlValueTypeProvider::QQmlValueTypeProvider()
extern "C" Q_DECL_EXPORT
QQmlValueTypeProvider *ritual_ZN21QQmlValueTypeProviderC1Ev() {
  return new QQmlValueTypeProvider();
}

//  QQmlValueTypeProvider::QQmlValueTypeProvider(const QQmlValueTypeProvider
//      &other)
extern "C" Q_DECL_EXPORT
QQmlValueTypeProvider *ritual_ZN21QQmlValueTypeProviderC1ERKS_(
    const QQmlValueTypeProvider *other) {
  return new QQmlValueTypeProvider(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/qjsvalue.h>
#include <QtCore/qstring.h>

//  bool QQmlValueTypeProvider::populateValueType(QMetaType targetMetaType,
//      void *target, const QV4::Value &source, QV4::ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQmlValueTypeProvider17populateValueTypeE9QMetaTypePvRKN3QV45ValueEPNS2_15ExecutionEngineE(
    const QMetaType *targetMetaType,
    void *target,
    const QV4::Value *source,
    QV4::ExecutionEngine *engine) {
  return QQmlValueTypeProvider::populateValueType(
      *targetMetaType,
      target,
      *source,
      engine);
}

//  bool QQmlValueTypeProvider::populateValueType(QMetaType targetMetaType,
//      void *target, QMetaType sourceMetaType, void *source,
//      QV4::ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQmlValueTypeProvider17populateValueTypeE9QMetaTypePvS0_S1_PN3QV415ExecutionEngineE(
    const QMetaType *targetMetaType,
    void *target,
    const QMetaType *sourceMetaType,
    void *source,
    QV4::ExecutionEngine *engine) {
  return QQmlValueTypeProvider::populateValueType(
      *targetMetaType,
      target,
      *sourceMetaType,
      source,
      engine);
}

//  QVariant QQmlValueTypeProvider::createValueType(const QJSValue &a0,
//      QMetaType a1)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN21QQmlValueTypeProvider15createValueTypeERK8QJSValue9QMetaType(
    const QJSValue *a0,
    const QMetaType *a1) {
  return new QVariant(QQmlValueTypeProvider::createValueType(*a0, *a1));
}

//  QVariant QQmlValueTypeProvider::createValueType(const QString &a0,
//      QMetaType a1)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN21QQmlValueTypeProvider15createValueTypeERK7QString9QMetaType(
    const QString *a0,
    const QMetaType *a1) {
  return new QVariant(QQmlValueTypeProvider::createValueType(*a0, *a1));
}

//  QVariant QQmlValueTypeProvider::createValueType(const QV4::Value &a0,
//      QMetaType a1, QV4::ExecutionEngine *a2)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN21QQmlValueTypeProvider15createValueTypeERKN3QV45ValueE9QMetaTypePNS0_15ExecutionEngineE(
    const QV4::Value *a0,
    const QMetaType *a1,
    QV4::ExecutionEngine *a2) {
  return new QVariant(QQmlValueTypeProvider::createValueType(*a0, *a1, a2));
}

//  QVariant QQmlValueTypeProvider::createValueType(const QVariant &a0,
//      QMetaType a1, QV4::ExecutionEngine *a2)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN21QQmlValueTypeProvider15createValueTypeERK8QVariant9QMetaTypePN3QV415ExecutionEngineE(
    const QVariant *a0,
    const QMetaType *a1,
    QV4::ExecutionEngine *a2) {
  return new QVariant(QQmlValueTypeProvider::createValueType(*a0, *a1, a2));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlValueTypeProvider, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlValueTypeProvider() {
  return new QMetaType(QMetaType::fromType<QQmlValueTypeProvider>());
}
