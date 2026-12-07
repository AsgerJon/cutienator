//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdesignercustomobjectdata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignercustomobjectdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlanybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignersupportmetainfo_p.h>
#include <QtQuick/private/qquickdesignersupportproperties_p.h>
#include <QtQuick/private/qquickdesignercustomobjectdata_p.h>
#include <QtCore/QGlobalStatic>
#include <QtQml/QQmlContext>
#include <QtQml/QQmlEngine>
#include <QtQml/private/qqmlanybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 112, as _ZN30QQuickDesignerCustomObjectData19populateResetHashesEv
inline void QQuickDesignerCustomObjectData::populateResetHashes()
{
    const QQuickDesignerSupport::PropertyNameList propertyNameList =
            QQuickDesignerSupportProperties::propertyNameListForWritableProperties(object());

    const QMetaObject *mo = object()->metaObject();
    QByteArrayList deferredPropertyNames;
    const int namesIndex = mo->indexOfClassInfo("DeferredPropertyNames");
    if (namesIndex != -1) {
        QMetaClassInfo classInfo = mo->classInfo(namesIndex);
        deferredPropertyNames = QByteArray(classInfo.value()).split(',');
    }

    for (const QQuickDesignerSupport::PropertyName &propertyName : propertyNameList) {

        if (deferredPropertyNames.contains(propertyName))
            continue;

        QQmlProperty property(object(), QString::fromUtf8(propertyName), QQmlEngine::contextForObject(object()));

        auto binding = QQmlAnyBinding::ofProperty(property);

        if (binding) {
            m_resetBindingHash.insert(propertyName, binding);
        } else if (property.isWritable()) {
            m_resetValueHash.insert(propertyName, property.read());
        }
    }
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 142, as _ZNK30QQuickDesignerCustomObjectData6objectEv
inline QObject *QQuickDesignerCustomObjectData::object() const
{
    return m_object;
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 147, as _ZNK30QQuickDesignerCustomObjectData13getResetValueERK10QByteArray
inline QVariant QQuickDesignerCustomObjectData::getResetValue(const QQuickDesignerSupport::PropertyName &propertyName) const
{
    return m_resetValueHash.value(propertyName);
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 152, as _ZN30QQuickDesignerCustomObjectData15doResetPropertyEP11QQmlContextRK10QByteArray
inline void QQuickDesignerCustomObjectData::doResetProperty(QQmlContext *context, const QQuickDesignerSupport::PropertyName &propertyName)
{
    QQmlProperty property(object(), QString::fromUtf8(propertyName), context);

    if (!property.isValid())
        return;

    // remove existing binding
    QQmlAnyBinding::takeFrom(property);


    if (hasValidResetBinding(propertyName)) {
        QQmlAnyBinding binding = getResetBinding(propertyName);
        binding.installOn(property);

        if (binding.isAbstractPropertyBinding()) {
            // for new style properties, we will evaluate during setBinding anyway
            static_cast<QQmlBinding *>(binding.asAbstractBinding())->update();
        }

    } else if (property.isResettable()) {
        property.reset();
    } else if (property.propertyTypeCategory() == QQmlProperty::List) {
        QQmlListReference list = qvariant_cast<QQmlListReference>(property.read());

        if (!QQuickDesignerSupportProperties::hasFullImplementedListInterface(list)) {
            qWarning() << "Property list interface not fully implemented for Class " << property.property().typeName() << " in property " << property.name() << "!";
            return;
        }

        list.clear();
    } else if (property.isWritable()) {
        if (property.read() == getResetValue(propertyName))
            return;

        property.write(getResetValue(propertyName));
    }
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 191, as _ZNK30QQuickDesignerCustomObjectData20hasValidResetBindingERK10QByteArray
inline bool QQuickDesignerCustomObjectData::hasValidResetBinding(const QQuickDesignerSupport::PropertyName &propertyName) const
{
    return m_resetBindingHash.contains(propertyName) &&  m_resetBindingHash.value(propertyName);
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 196, as _ZNK30QQuickDesignerCustomObjectData15getResetBindingERK10QByteArray
inline QQmlAnyBinding QQuickDesignerCustomObjectData::getResetBinding(const QQuickDesignerSupport::PropertyName &propertyName) const
{
    return m_resetBindingHash.value(propertyName);
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 201, as _ZNK30QQuickDesignerCustomObjectData21hasBindingForPropertyEP11QQmlContextRK10QByteArrayPb
inline bool QQuickDesignerCustomObjectData::hasBindingForProperty(QQmlContext *context,
                                                     const QQuickDesignerSupport::PropertyName &propertyName,
                                                     bool *hasChanged) const
{
    if (QQuickDesignerSupportProperties::isPropertyBlackListed(propertyName))
        return false;

    QQmlProperty property(object(), QString::fromUtf8(propertyName), context);

    bool hasBinding = QQmlAnyBinding::ofProperty(property);

    if (hasChanged) {
        *hasChanged = hasBinding != m_hasBindingHash.value(propertyName, false);
        if (*hasChanged)
            m_hasBindingHash.insert(propertyName, hasBinding);
    }

    return hasBinding;
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 221, as _ZN30QQuickDesignerCustomObjectData18setPropertyBindingEP11QQmlContextRK10QByteArrayRK7QString
inline void QQuickDesignerCustomObjectData::setPropertyBinding(QQmlContext *context,
                                                  const QQuickDesignerSupport::PropertyName &propertyName,
                                                  const QString &expression)
{
    QQmlProperty property(object(), QString::fromUtf8(propertyName), context);

    if (!property.isValid())
        return;

    if (property.isProperty()) {
        QString url = u"@designer"_s;
        int lineNumber = 0;
        QQmlAnyBinding binding = QQmlAnyBinding::createFromCodeString(property,
                                                                      expression, object(), QQmlContextData::get(context), url, lineNumber);

        binding.installOn(property);
        if (binding.isAbstractPropertyBinding()) {
            // for new style properties, we will evaluate during setBinding anyway
            static_cast<QQmlBinding *>(binding.asAbstractBinding())->update();
        }

        if (binding.hasError()) {
            if (property.property().userType() == QMetaType::QString)
                property.write(QVariant(QLatin1Char('#') + expression + QLatin1Char('#')));
        }

    } else {
        qWarning() << Q_FUNC_INFO << ": Cannot set binding for property" << propertyName << ": property is unknown for type";
    }
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomobjectdata.cpp, line 252, as _ZN30QQuickDesignerCustomObjectData29keepBindingFromGettingDeletedEP11QQmlContextRK10QByteArray
inline void QQuickDesignerCustomObjectData::keepBindingFromGettingDeleted(QQmlContext *context,
                                                             const QQuickDesignerSupport::PropertyName &propertyName)
{
    //Refcounting is taking care
    Q_UNUSED(context);
    Q_UNUSED(propertyName);
}
//  -----------------------------------------------------------------------

//  void QQuickDesignerCustomObjectData::populateResetHashes()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickDesignerCustomObjectData19populateResetHashesEv(
    QQuickDesignerCustomObjectData *self) {
  self->populateResetHashes();
}

//  QObject *QQuickDesignerCustomObjectData::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK30QQuickDesignerCustomObjectData6objectEv(
    const QQuickDesignerCustomObjectData *self) {
  return self->object();
}

//  QVariant QQuickDesignerCustomObjectData::getResetValue(const
//      QQuickDesignerSupport::PropertyName &propertyName) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK30QQuickDesignerCustomObjectData13getResetValueERK10QByteArray(
    const QQuickDesignerCustomObjectData *self,
    const QByteArray *propertyName) {
  return new QVariant(self->getResetValue(*propertyName));
}

//  void QQuickDesignerCustomObjectData::doResetProperty(QQmlContext
//      *context, const QQuickDesignerSupport::PropertyName &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickDesignerCustomObjectData15doResetPropertyEP11QQmlContextRK10QByteArray(
    QQuickDesignerCustomObjectData *self,
    QQmlContext *context,
    const QByteArray *propertyName) {
  self->doResetProperty(context, *propertyName);
}

//  bool QQuickDesignerCustomObjectData::hasValidResetBinding(const
//      QQuickDesignerSupport::PropertyName &propertyName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QQuickDesignerCustomObjectData20hasValidResetBindingERK10QByteArray(
    const QQuickDesignerCustomObjectData *self,
    const QByteArray *propertyName) {
  return self->hasValidResetBinding(*propertyName);
}

//  QQmlAnyBinding QQuickDesignerCustomObjectData::getResetBinding(const
//      QQuickDesignerSupport::PropertyName &propertyName) const
extern "C" Q_DECL_EXPORT
QQmlAnyBinding *ritual_ZNK30QQuickDesignerCustomObjectData15getResetBindingERK10QByteArray(
    const QQuickDesignerCustomObjectData *self,
    const QByteArray *propertyName) {
  return new QQmlAnyBinding(self->getResetBinding(*propertyName));
}

//  bool QQuickDesignerCustomObjectData::hasBindingForProperty(QQmlContext
//      *context, const QQuickDesignerSupport::PropertyName &propertyName,
//      bool *hasChanged) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QQuickDesignerCustomObjectData21hasBindingForPropertyEP11QQmlContextRK10QByteArrayPb(
    const QQuickDesignerCustomObjectData *self,
    QQmlContext *context,
    const QByteArray *propertyName,
    bool *hasChanged) {
  return self->hasBindingForProperty(context, *propertyName, hasChanged);
}

//  void QQuickDesignerCustomObjectData::setPropertyBinding(QQmlContext
//      *context, const QQuickDesignerSupport::PropertyName &propertyName,
//      const QString &expression)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickDesignerCustomObjectData18setPropertyBindingEP11QQmlContextRK10QByteArrayRK7QString(
    QQuickDesignerCustomObjectData *self,
    QQmlContext *context,
    const QByteArray *propertyName,
    const QString *expression) {
  self->setPropertyBinding(context, *propertyName, *expression);
}

//  void
//      QQuickDesignerCustomObjectData::keepBindingFromGettingDeleted(QQmlCon
//      text *context, const QQuickDesignerSupport::PropertyName
//      &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickDesignerCustomObjectData29keepBindingFromGettingDeletedEP11QQmlContextRK10QByteArray(
    QQuickDesignerCustomObjectData *self,
    QQmlContext *context,
    const QByteArray *propertyName) {
  self->keepBindingFromGettingDeleted(context, *propertyName);
}

//  QQuickDesignerCustomObjectData::~QQuickDesignerCustomObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickDesignerCustomObjectDataD1Ev(
    QQuickDesignerCustomObjectData *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_designer)

//  QQuickDesignerCustomObjectData::QQuickDesignerCustomObjectData(const
//      QQuickDesignerCustomObjectData &other)
extern "C" Q_DECL_EXPORT
QQuickDesignerCustomObjectData *ritual_ZN30QQuickDesignerCustomObjectDataC1ERKS_(
    const QQuickDesignerCustomObjectData *other) {
  return new QQuickDesignerCustomObjectData(*other);
}

//  reads the data member QObject * QQuickDesignerCustomObjectData::m_object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_30QQuickDesignerCustomObjectData8m_object(
    QQuickDesignerCustomObjectData *self) {
  return self->m_object;
}

//  writes the data member QObject * QQuickDesignerCustomObjectData::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickDesignerCustomObjectData8m_object(
    QQuickDesignerCustomObjectData *self,
    QObject *value) {
  self->m_object = value;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(quick_designer)

//  reads the data member QHash<QQuickDesignerSupport::PropertyName,
//      QVariant> QQuickDesignerCustomObjectData::m_resetValueHash
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QVariant> *ritual_get_30QQuickDesignerCustomObjectData16m_resetValueHash(
    QQuickDesignerCustomObjectData *self) {
  return &self->m_resetValueHash;
}

//  writes the data member QHash<QQuickDesignerSupport::PropertyName,
//      QVariant> QQuickDesignerCustomObjectData::m_resetValueHash
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickDesignerCustomObjectData16m_resetValueHash(
    QQuickDesignerCustomObjectData *self,
    const QHash<QByteArray, QVariant> *value) {
  self->m_resetValueHash = *value;
}

//  reads the data member QHash<QQuickDesignerSupport::PropertyName,
//      QQmlAnyBinding> QQuickDesignerCustomObjectData::m_resetBindingHash
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QQmlAnyBinding> *ritual_get_30QQuickDesignerCustomObjectData18m_resetBindingHash(
    QQuickDesignerCustomObjectData *self) {
  return &self->m_resetBindingHash;
}

//  writes the data member QHash<QQuickDesignerSupport::PropertyName,
//      QQmlAnyBinding> QQuickDesignerCustomObjectData::m_resetBindingHash
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickDesignerCustomObjectData18m_resetBindingHash(
    QQuickDesignerCustomObjectData *self,
    const QHash<QByteArray, QQmlAnyBinding> *value) {
  self->m_resetBindingHash = *value;
}

//  reads the data member QHash<QQuickDesignerSupport::PropertyName, bool>
//      QQuickDesignerCustomObjectData::m_hasBindingHash
extern "C" Q_DECL_EXPORT
QHash<QByteArray, bool> *ritual_get_30QQuickDesignerCustomObjectData16m_hasBindingHash(
    QQuickDesignerCustomObjectData *self) {
  return &self->m_hasBindingHash;
}

//  writes the data member QHash<QQuickDesignerSupport::PropertyName, bool>
//      QQuickDesignerCustomObjectData::m_hasBindingHash
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickDesignerCustomObjectData16m_hasBindingHash(
    QQuickDesignerCustomObjectData *self,
    const QHash<QByteArray, bool> *value) {
  self->m_hasBindingHash = *value;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  the QMetaType of QQuickDesignerCustomObjectData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDesignerCustomObjectData() {
  return new QMetaType(QMetaType::fromType<QQuickDesignerCustomObjectData>());
}

#endif  // QT_CONFIG(quick_designer)
