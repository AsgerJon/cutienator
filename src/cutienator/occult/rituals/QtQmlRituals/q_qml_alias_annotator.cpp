//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypecompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypecompiler_p.h>
#include <QtQml/private/qqmlobjectcreator_p.h>
#include <QtQml/private/qqmlcustomparser_p.h>
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/private/qqmlpropertyresolver_p.h>
#include <QtQml/private/qqmlcomponentandaliasresolver_p.h>
#include <QtQml/private/qqmlsignalnames_p.h>
#include <QtCore/qtyperevision.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 280, as _ZN15QQmlCompilePassC2EP16QQmlTypeCompiler
inline QQmlCompilePass::QQmlCompilePass(QQmlTypeCompiler *typeCompiler)
    : compiler(typeCompiler)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 224, as _ZN16QQmlTypeCompiler14propertyCachesEv
inline QQmlPropertyCacheVector *QQmlTypeCompiler::propertyCaches()
{
    return &m_propertyCaches;
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 219, as _ZNK16QQmlTypeCompiler10qmlObjectsEv
inline QList<QmlIR::Object *> *QQmlTypeCompiler::qmlObjects() const
{
    return &document->objects;
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 174, as _ZNK16QQmlTypeCompiler8stringAtEi
inline QString QQmlTypeCompiler::stringAt(int idx) const
{
    return document->stringAt(idx);
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 691, as _ZN18QQmlAliasAnnotatorC1EP16QQmlTypeCompiler
inline QQmlAliasAnnotator::QQmlAliasAnnotator(QQmlTypeCompiler *typeCompiler)
    : QQmlCompilePass(typeCompiler)
    , qmlObjects(*typeCompiler->qmlObjects())
    , propertyCaches(typeCompiler->propertyCaches())
{
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 698, as _ZN18QQmlAliasAnnotator25annotateBindingsToAliasesEv
inline void QQmlAliasAnnotator::annotateBindingsToAliases()
{
    for (int i = 0; i < qmlObjects.size(); ++i) {
        QQmlPropertyCache::ConstPtr propertyCache = propertyCaches->at(i);
        if (!propertyCache)
            continue;

        const QmlIR::Object *obj = qmlObjects.at(i);

        QQmlPropertyResolver resolver(propertyCache);
        const QQmlPropertyData *defaultProperty = obj->indexOfDefaultPropertyOrAlias != -1 ? propertyCache->parent()->defaultProperty() : propertyCache->defaultProperty();

        for (QmlIR::Binding *binding = obj->firstBinding(); binding; binding = binding->next) {
            if (!binding->isValueBinding())
                continue;
            bool notInRevision = false;
            const QQmlPropertyData *pd = binding->propertyNameIndex != quint32(0) ? resolver.property(stringAt(binding->propertyNameIndex), &notInRevision) : defaultProperty;
            if (pd && pd->isAlias())
                binding->setFlag(QV4::CompiledData::Binding::IsBindingToAlias);
        }
    }
}
//  -----------------------------------------------------------------------

//  QQmlAliasAnnotator::QQmlAliasAnnotator(QQmlTypeCompiler *typeCompiler)
extern "C" Q_DECL_EXPORT
QQmlAliasAnnotator *ritual_ZN18QQmlAliasAnnotatorC1EP16QQmlTypeCompiler(
    QQmlTypeCompiler *typeCompiler) {
  return new QQmlAliasAnnotator(typeCompiler);
}

//  void QQmlAliasAnnotator::annotateBindingsToAliases()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlAliasAnnotator25annotateBindingsToAliasesEv(
    QQmlAliasAnnotator *self) {
  self->annotateBindingsToAliases();
}

//  QQmlAliasAnnotator::~QQmlAliasAnnotator()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlAliasAnnotatorD1Ev(QQmlAliasAnnotator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlirbuilder_p.h>
#include <QtCore/qlist.h>

//  QQmlAliasAnnotator::QQmlAliasAnnotator(const QQmlAliasAnnotator &other)
extern "C" Q_DECL_EXPORT
QQmlAliasAnnotator *ritual_ZN18QQmlAliasAnnotatorC1ERKS_(
    const QQmlAliasAnnotator *other) {
  return new QQmlAliasAnnotator(*other);
}

//  reads the data member const QList<QmlIR::Object *> &
//      QQmlAliasAnnotator::qmlObjects
extern "C" Q_DECL_EXPORT
QList<QmlIR::Object *> *ritual_get_18QQmlAliasAnnotator10qmlObjects(
    QQmlAliasAnnotator *self) {
  return new QList<QmlIR::Object *>(self->qmlObjects);
}

//  reads the data member const QQmlPropertyCacheVector *const
//      QQmlAliasAnnotator::propertyCaches
extern "C" Q_DECL_EXPORT
const QQmlPropertyCacheVector *ritual_get_18QQmlAliasAnnotator14propertyCaches(
    QQmlAliasAnnotator *self) {
  return self->propertyCaches;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlAliasAnnotator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAliasAnnotator() {
  return new QMetaType(QMetaType::fromType<QQmlAliasAnnotator>());
}
