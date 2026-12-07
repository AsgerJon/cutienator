//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#include <QtQml/private/qv4compilercontext_p.h>
#include <QtQml/private/qv4bytecodegenerator_p.h>
#include <QtQml/private/qv4calldata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/compiler/qv4compilercontext.cpp, line 18, as _ZN3QV48Compiler6Module10newContextEPN6QQmlJS3AST4NodeEPNS0_7ContextENS0_11ContextTypeE
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS::AST;
using namespace QQmlJS;
inline Context *Module::newContext(Node *node, Context *parent, ContextType contextType)
{
    Q_ASSERT(!contextMap.contains(node));

    Context *c = new Context(parent, contextType);
    if (node) {
        SourceLocation loc = node->firstSourceLocation();
        c->line = loc.startLine;
        c->column = loc.startColumn;
    }

    contextMap.insert(node, c);

    if (!parent)
        rootContext = c;
    else {
        parent->nestedContexts.append(c);
        c->isStrict = parent->isStrict;
    }

    return c;
}
}  // namespace QV4::Compiler
//  -----------------------------------------------------------------------

//  QV4::Compiler::Module::Module(const QString &fileName, const QString
//      &finalUrl, bool debugMode)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Module *ritual_ZN3QV48Compiler6ModuleC1ERK7QStringS4_b(
    const QString *fileName,
    const QString *finalUrl,
    bool debugMode) {
  return new QV4::Compiler::Module(*fileName, *finalUrl, debugMode);
}

//  QV4::Compiler::Module::~Module()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler6ModuleD1Ev(QV4::Compiler::Module *self) {
  delete self;
}

//  Context *QV4::Compiler::Module::newContext(QQmlJS::AST::Node *node,
//      Context *parent, ContextType compilationMode)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context *ritual_ZN3QV48Compiler6Module10newContextEPN6QQmlJS3AST4NodeEPNS0_7ContextENS0_11ContextTypeE(
    QV4::Compiler::Module *self,
    QQmlJS::AST::Node *node,
    QV4::Compiler::Context *parent,
    QV4::Compiler::ContextType compilationMode) {
  return self->newContext(node, parent, compilationMode);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>

//  QV4::Compiler::Module::Module(const QV4::Compiler::Module &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Module *ritual_ZN3QV48Compiler6ModuleC1ERKS1_(
    const QV4::Compiler::Module *other) {
  return new QV4::Compiler::Module(*other);
}

//  reads the data member QList<Context *> QV4::Compiler::Module::functions
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Context *> *ritual_get_3QV48Compiler6Module9functions(
    QV4::Compiler::Module *self) {
  return &self->functions;
}

//  writes the data member QList<Context *> QV4::Compiler::Module::functions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module9functions(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::Context *> *value) {
  self->functions = *value;
}

//  reads the data member QList<Context *> QV4::Compiler::Module::blocks
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Context *> *ritual_get_3QV48Compiler6Module6blocks(
    QV4::Compiler::Module *self) {
  return &self->blocks;
}

//  writes the data member QList<Context *> QV4::Compiler::Module::blocks
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module6blocks(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::Context *> *value) {
  self->blocks = *value;
}

//  reads the data member QList<Class> QV4::Compiler::Module::classes
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Class> *ritual_get_3QV48Compiler6Module7classes(
    QV4::Compiler::Module *self) {
  return &self->classes;
}

//  writes the data member QList<Class> QV4::Compiler::Module::classes
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module7classes(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::Class> *value) {
  self->classes = *value;
}

//  reads the data member QList<TemplateObject>
//      QV4::Compiler::Module::templateObjects
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::TemplateObject> *ritual_get_3QV48Compiler6Module15templateObjects(
    QV4::Compiler::Module *self) {
  return &self->templateObjects;
}

//  writes the data member QList<TemplateObject>
//      QV4::Compiler::Module::templateObjects
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module15templateObjects(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::TemplateObject> *value) {
  self->templateObjects = *value;
}

//  reads the data member Context * QV4::Compiler::Module::rootContext
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context *ritual_get_3QV48Compiler6Module11rootContext(
    QV4::Compiler::Module *self) {
  return self->rootContext;
}

//  writes the data member Context * QV4::Compiler::Module::rootContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module11rootContext(
    QV4::Compiler::Module *self,
    QV4::Compiler::Context *value) {
  self->rootContext = value;
}

//  reads the data member QString QV4::Compiler::Module::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler6Module8fileName(
    QV4::Compiler::Module *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QV4::Compiler::Module::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module8fileName(
    QV4::Compiler::Module *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QString QV4::Compiler::Module::finalUrl
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler6Module8finalUrl(
    QV4::Compiler::Module *self) {
  return new QString(self->finalUrl);
}

//  writes the data member QString QV4::Compiler::Module::finalUrl
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module8finalUrl(
    QV4::Compiler::Module *self,
    const QString *value) {
  self->finalUrl = *value;
}

//  reads the data member QDateTime QV4::Compiler::Module::sourceTimeStamp
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_3QV48Compiler6Module15sourceTimeStamp(
    QV4::Compiler::Module *self) {
  return &self->sourceTimeStamp;
}

//  writes the data member QDateTime QV4::Compiler::Module::sourceTimeStamp
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module15sourceTimeStamp(
    QV4::Compiler::Module *self,
    const QDateTime *value) {
  self->sourceTimeStamp = *value;
}

//  reads the data member uint QV4::Compiler::Module::unitFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler6Module9unitFlags(QV4::Compiler::Module *self) {
  return self->unitFlags;
}

//  writes the data member uint QV4::Compiler::Module::unitFlags
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module9unitFlags(
    QV4::Compiler::Module *self,
    uint value) {
  self->unitFlags = value;
}

//  reads the data member bool QV4::Compiler::Module::debugMode
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler6Module9debugMode(QV4::Compiler::Module *self) {
  return self->debugMode;
}

//  writes the data member bool QV4::Compiler::Module::debugMode
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module9debugMode(
    QV4::Compiler::Module *self,
    bool value) {
  self->debugMode = value;
}

//  reads the data member QList<ExportEntry>
//      QV4::Compiler::Module::localExportEntries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ExportEntry> *ritual_get_3QV48Compiler6Module18localExportEntries(
    QV4::Compiler::Module *self) {
  return &self->localExportEntries;
}

//  writes the data member QList<ExportEntry>
//      QV4::Compiler::Module::localExportEntries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module18localExportEntries(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::ExportEntry> *value) {
  self->localExportEntries = *value;
}

//  reads the data member QList<ExportEntry>
//      QV4::Compiler::Module::indirectExportEntries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ExportEntry> *ritual_get_3QV48Compiler6Module21indirectExportEntries(
    QV4::Compiler::Module *self) {
  return &self->indirectExportEntries;
}

//  writes the data member QList<ExportEntry>
//      QV4::Compiler::Module::indirectExportEntries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module21indirectExportEntries(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::ExportEntry> *value) {
  self->indirectExportEntries = *value;
}

//  reads the data member QList<ExportEntry>
//      QV4::Compiler::Module::starExportEntries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ExportEntry> *ritual_get_3QV48Compiler6Module17starExportEntries(
    QV4::Compiler::Module *self) {
  return &self->starExportEntries;
}

//  writes the data member QList<ExportEntry>
//      QV4::Compiler::Module::starExportEntries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module17starExportEntries(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::ExportEntry> *value) {
  self->starExportEntries = *value;
}

//  reads the data member QList<ImportEntry>
//      QV4::Compiler::Module::importEntries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ImportEntry> *ritual_get_3QV48Compiler6Module13importEntries(
    QV4::Compiler::Module *self) {
  return &self->importEntries;
}

//  writes the data member QList<ImportEntry>
//      QV4::Compiler::Module::importEntries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module13importEntries(
    QV4::Compiler::Module *self,
    const QList<QV4::Compiler::ImportEntry> *value) {
  self->importEntries = *value;
}

//  reads the data member QStringList QV4::Compiler::Module::moduleRequests
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_3QV48Compiler6Module14moduleRequests(
    QV4::Compiler::Module *self) {
  return &self->moduleRequests;
}

//  writes the data member QStringList QV4::Compiler::Module::moduleRequests
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler6Module14moduleRequests(
    QV4::Compiler::Module *self,
    const QList<QString> *value) {
  self->moduleRequests = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Module, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Module() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Module>());
}
