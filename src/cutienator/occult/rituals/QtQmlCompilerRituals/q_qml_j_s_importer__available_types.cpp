//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#include <QtQmlCompiler/private/qqmljscontextualtypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsdiagnosticmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlJSImporter::AvailableTypes::AvailableTypes(QQmlJS::ContextualTypes
//      builtins)
extern "C" Q_DECL_EXPORT
QQmlJSImporter::AvailableTypes *ritual_ZN14QQmlJSImporter14AvailableTypesC1EN6QQmlJS15ContextualTypesE(
    const QQmlJS::ContextualTypes *builtins) {
  return new QQmlJSImporter::AvailableTypes(*builtins);
}

//  reads the data member QQmlJS::ContextualTypes
//      QQmlJSImporter::AvailableTypes::cppNames
extern "C" Q_DECL_EXPORT
QQmlJS::ContextualTypes *ritual_get_14QQmlJSImporter14AvailableTypes8cppNames(
    QQmlJSImporter::AvailableTypes *self) {
  return &self->cppNames;
}

//  writes the data member QQmlJS::ContextualTypes
//      QQmlJSImporter::AvailableTypes::cppNames
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter14AvailableTypes8cppNames(
    QQmlJSImporter::AvailableTypes *self,
    const QQmlJS::ContextualTypes *value) {
  self->cppNames = *value;
}

//  reads the data member QQmlJS::ContextualTypes
//      QQmlJSImporter::AvailableTypes::qmlNames
extern "C" Q_DECL_EXPORT
QQmlJS::ContextualTypes *ritual_get_14QQmlJSImporter14AvailableTypes8qmlNames(
    QQmlJSImporter::AvailableTypes *self) {
  return &self->qmlNames;
}

//  writes the data member QQmlJS::ContextualTypes
//      QQmlJSImporter::AvailableTypes::qmlNames
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter14AvailableTypes8qmlNames(
    QQmlJSImporter::AvailableTypes *self,
    const QQmlJS::ContextualTypes *value) {
  self->qmlNames = *value;
}

//  reads the data member QStringList
//      QQmlJSImporter::AvailableTypes::staticModules
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QQmlJSImporter14AvailableTypes13staticModules(
    QQmlJSImporter::AvailableTypes *self) {
  return &self->staticModules;
}

//  writes the data member QStringList
//      QQmlJSImporter::AvailableTypes::staticModules
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter14AvailableTypes13staticModules(
    QQmlJSImporter::AvailableTypes *self,
    const QList<QString> *value) {
  self->staticModules = *value;
}

//  reads the data member QList<QQmlJS::DiagnosticMessage>
//      QQmlJSImporter::AvailableTypes::warnings
extern "C" Q_DECL_EXPORT
QList<QQmlJS::DiagnosticMessage> *ritual_get_14QQmlJSImporter14AvailableTypes8warnings(
    QQmlJSImporter::AvailableTypes *self) {
  return &self->warnings;
}

//  writes the data member QList<QQmlJS::DiagnosticMessage>
//      QQmlJSImporter::AvailableTypes::warnings
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter14AvailableTypes8warnings(
    QQmlJSImporter::AvailableTypes *self,
    const QList<QQmlJS::DiagnosticMessage> *value) {
  self->warnings = *value;
}

//  reads the data member bool
//      QQmlJSImporter::AvailableTypes::hasSystemModule
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQmlJSImporter14AvailableTypes15hasSystemModule(
    QQmlJSImporter::AvailableTypes *self) {
  return self->hasSystemModule;
}

//  writes the data member bool
//      QQmlJSImporter::AvailableTypes::hasSystemModule
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter14AvailableTypes15hasSystemModule(
    QQmlJSImporter::AvailableTypes *self,
    bool value) {
  self->hasSystemModule = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSImporter::AvailableTypes::~AvailableTypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSImporter14AvailableTypesD1Ev(
    QQmlJSImporter::AvailableTypes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSImporter::AvailableTypes, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSImporter_AvailableTypes() {
  return new QMetaType(QMetaType::fromType<QQmlJSImporter::AvailableTypes>());
}
