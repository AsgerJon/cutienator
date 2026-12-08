//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirparser_p.h>
#include <QtQml/private/qqmljsdiagnosticmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlJSImporter::Import::Import()
extern "C" Q_DECL_EXPORT
QQmlJSImporter::Import *ritual_ZN14QQmlJSImporter6ImportC1Ev() {
  return new QQmlJSImporter::Import();
}

//  reads the data member QString QQmlJSImporter::Import::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlJSImporter6Import4name(
    QQmlJSImporter::Import *self) {
  return new QString(self->name);
}

//  writes the data member QString QQmlJSImporter::Import::name
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import4name(
    QQmlJSImporter::Import *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member bool QQmlJSImporter::Import::isStaticModule
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQmlJSImporter6Import14isStaticModule(
    QQmlJSImporter::Import *self) {
  return self->isStaticModule;
}

//  writes the data member bool QQmlJSImporter::Import::isStaticModule
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import14isStaticModule(
    QQmlJSImporter::Import *self,
    bool value) {
  self->isStaticModule = value;
}

//  reads the data member bool QQmlJSImporter::Import::isSystemModule
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQmlJSImporter6Import14isSystemModule(
    QQmlJSImporter::Import *self) {
  return self->isSystemModule;
}

//  writes the data member bool QQmlJSImporter::Import::isSystemModule
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import14isSystemModule(
    QQmlJSImporter::Import *self,
    bool value) {
  self->isSystemModule = value;
}

//  reads the data member Type QQmlJSImporter::Import::type
extern "C" Q_DECL_EXPORT
QQmlJSImporter::Import::Type ritual_get_14QQmlJSImporter6Import4type(
    QQmlJSImporter::Import *self) {
  return self->type;
}

//  writes the data member Type QQmlJSImporter::Import::type
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import4type(
    QQmlJSImporter::Import *self,
    QQmlJSImporter::Import::Type value) {
  self->type = value;
}

//  reads the data member QList<QQmlDirParser::Import>
//      QQmlJSImporter::Import::imports
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_get_14QQmlJSImporter6Import7imports(
    QQmlJSImporter::Import *self) {
  return &self->imports;
}

//  writes the data member QList<QQmlDirParser::Import>
//      QQmlJSImporter::Import::imports
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import7imports(
    QQmlJSImporter::Import *self,
    const QList<QQmlDirParser::Import> *value) {
  self->imports = *value;
}

//  reads the data member QList<QQmlDirParser::Import>
//      QQmlJSImporter::Import::dependencies
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_get_14QQmlJSImporter6Import12dependencies(
    QQmlJSImporter::Import *self) {
  return &self->dependencies;
}

//  writes the data member QList<QQmlDirParser::Import>
//      QQmlJSImporter::Import::dependencies
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import12dependencies(
    QQmlJSImporter::Import *self,
    const QList<QQmlDirParser::Import> *value) {
  self->dependencies = *value;
}

//  reads the data member QList<QQmlJS::DiagnosticMessage>
//      QQmlJSImporter::Import::warnings
extern "C" Q_DECL_EXPORT
QList<QQmlJS::DiagnosticMessage> *ritual_get_14QQmlJSImporter6Import8warnings(
    QQmlJSImporter::Import *self) {
  return &self->warnings;
}

//  writes the data member QList<QQmlJS::DiagnosticMessage>
//      QQmlJSImporter::Import::warnings
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter6Import8warnings(
    QQmlJSImporter::Import *self,
    const QList<QQmlJS::DiagnosticMessage> *value) {
  self->warnings = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSImporter::Import::~Import()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSImporter6ImportD1Ev(QQmlJSImporter::Import *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSImporter::Import, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSImporter_Import() {
  return new QMetaType(QMetaType::fromType<QQmlJSImporter::Import>());
}
