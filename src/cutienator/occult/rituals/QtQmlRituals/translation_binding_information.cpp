//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugserviceinterfaces_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#if QT_CONFIG(translation)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldebugserviceinterfaces_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldebugserviceinterfaces_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/debugger/qqmldebugserviceinterfaces.cpp, line 55, as _ZN29TranslationBindingInformation6createERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEEPKNS1_12CompiledData7BindingEP7QObjectS0_I15QQmlContextDataE
#if QT_CONFIG(translation)
inline const TranslationBindingInformation TranslationBindingInformation::create(
        const QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
        const QV4::CompiledData::Binding *binding, QObject *scopeObject,
        QQmlRefPointer<QQmlContextData> ctxt)
{
    QQmlTranslation translation;
    if (binding->type() == QV4::CompiledData::Binding::Type_TranslationById) {
        const QV4::CompiledData::TranslationData data =
                compilationUnit->unitData()->translations()[binding->value.translationDataIndex];
        const QString id = compilationUnit->stringAt(data.stringIndex);
        const int n = data.number;

        translation = QQmlTranslation(QQmlTranslation::QsTrIdData(id, n));
    } else {
        Q_ASSERT(binding->type() == QV4::CompiledData::Binding::Type_Translation);

        const QV4::CompiledData::TranslationData data =
                compilationUnit->unitData()->translations()[binding->value.translationDataIndex];
        const QString text = compilationUnit->stringAt(data.stringIndex);
        const QString comment = compilationUnit->stringAt(data.commentIndex);
        const bool hasContext
                = data.contextIndex != QV4::CompiledData::TranslationData::NoContextIndex;
        const int n = data.number;

        translation = QQmlTranslation(
                    QQmlTranslation::QsTrData(
                        hasContext
                                ? compilationUnit->stringAt(data.contextIndex)
                                : QQmlTranslation::contextFromQmlFilename(
                                        compilationUnit->fileName()),
                        text, comment, n));
    }

    return { compilationUnit,
             scopeObject,
             ctxt,

             compilationUnit->stringAt(binding->propertyNameIndex),
             translation,

             binding->location.line(),
             binding->location.column() };
}
#endif  // QT_CONFIG(translation)
//  -----------------------------------------------------------------------

#if QT_CONFIG(translation)
//  const TranslationBindingInformation
//      TranslationBindingInformation::create(const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QV4::CompiledData::Binding *binding, QObject *scopeObject,
//      QQmlRefPointer<QQmlContextData> ctxt)
extern "C" Q_DECL_EXPORT
TranslationBindingInformation *ritual_ZN29TranslationBindingInformation6createERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEEPKNS1_12CompiledData7BindingEP7QObjectS0_I15QQmlContextDataE(
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QV4::CompiledData::Binding *binding,
    QObject *scopeObject,
    const QQmlRefPointer<QQmlContextData> *ctxt) {
  return new TranslationBindingInformation(
      TranslationBindingInformation::create(
          *compilationUnit,
          binding,
          scopeObject,
          *ctxt));
}
#endif  // QT_CONFIG(translation)

//  TranslationBindingInformation::~TranslationBindingInformation()
extern "C" Q_DECL_EXPORT
void ritual_ZN29TranslationBindingInformationD1Ev(
    TranslationBindingInformation *self) {
  delete self;
}

#endif  // QT_CONFIG(translation)
#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))
#if QT_CONFIG(translation)
#include <QtCore/qstring.h>
#include <QtQml/private/qqmltranslation_p.h>

//  TranslationBindingInformation::TranslationBindingInformation()
extern "C" Q_DECL_EXPORT
TranslationBindingInformation *ritual_ZN29TranslationBindingInformationC1Ev() {
  return new TranslationBindingInformation();
}

//  TranslationBindingInformation::TranslationBindingInformation(const
//      TranslationBindingInformation &other)
extern "C" Q_DECL_EXPORT
TranslationBindingInformation *ritual_ZN29TranslationBindingInformationC1ERKS_(
    const TranslationBindingInformation *other) {
  return new TranslationBindingInformation(*other);
}

//  reads the data member QObject *
//      TranslationBindingInformation::scopeObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_29TranslationBindingInformation11scopeObject(
    TranslationBindingInformation *self) {
  return self->scopeObject;
}

//  writes the data member QObject *
//      TranslationBindingInformation::scopeObject
extern "C" Q_DECL_EXPORT
void ritual_set_29TranslationBindingInformation11scopeObject(
    TranslationBindingInformation *self,
    QObject *value) {
  self->scopeObject = value;
}

//  reads the data member QString TranslationBindingInformation::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_29TranslationBindingInformation12propertyName(
    TranslationBindingInformation *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString
//      TranslationBindingInformation::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_29TranslationBindingInformation12propertyName(
    TranslationBindingInformation *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QQmlTranslation
//      TranslationBindingInformation::translation
extern "C" Q_DECL_EXPORT
QQmlTranslation *ritual_get_29TranslationBindingInformation11translation(
    TranslationBindingInformation *self) {
  return &self->translation;
}

//  writes the data member QQmlTranslation
//      TranslationBindingInformation::translation
extern "C" Q_DECL_EXPORT
void ritual_set_29TranslationBindingInformation11translation(
    TranslationBindingInformation *self,
    const QQmlTranslation *value) {
  self->translation = *value;
}

//  reads the data member quint32 TranslationBindingInformation::line
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29TranslationBindingInformation4line(
    TranslationBindingInformation *self) {
  return self->line;
}

//  writes the data member quint32 TranslationBindingInformation::line
extern "C" Q_DECL_EXPORT
void ritual_set_29TranslationBindingInformation4line(
    TranslationBindingInformation *self,
    quint32 value) {
  self->line = value;
}

//  reads the data member quint32 TranslationBindingInformation::column
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29TranslationBindingInformation6column(
    TranslationBindingInformation *self) {
  return self->column;
}

//  writes the data member quint32 TranslationBindingInformation::column
extern "C" Q_DECL_EXPORT
void ritual_set_29TranslationBindingInformation6column(
    TranslationBindingInformation *self,
    quint32 value) {
  self->column = value;
}

#endif  // QT_CONFIG(translation)
#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))
#if QT_CONFIG(translation)

//  the QMetaType of TranslationBindingInformation, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_TranslationBindingInformation() {
  return new QMetaType(QMetaType::fromType<TranslationBindingInformation>());
}

#endif  // QT_CONFIG(translation)
#endif  // !(!QT_CONFIG(qml_debug))
