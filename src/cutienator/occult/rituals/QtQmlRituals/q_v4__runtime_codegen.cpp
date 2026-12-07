//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimecodegen_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimecodegen_p.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4engine_p.h>
#include <QtQml/private/qv4runtimecodegen_p.h>
#include <QtQml/private/qv4compilerscanfunctions_p.h>
#include <QtQml/private/qv4compilerscanfunctions_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QStringList>
#include <QtCore/QSet>
#include <QtCore/QBuffer>
#include <QtCore/QBitArray>
#include <QtCore/QStack>
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qv4compilercontext_p.h>
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4runtimecodegen.cpp, line 31, as _ZN3QV414RuntimeCodegen16throwSyntaxErrorERKN6QQmlJS14SourceLocationERK7QString
namespace QV4 {
using namespace QQmlJS;
inline void RuntimeCodegen::throwSyntaxError(const SourceLocation &loc, const QString &detail)
{
    if (hasError())
        return;

    Codegen::throwSyntaxError(loc, detail);
    engine->throwSyntaxError(detail, _module->fileName, loc.startLine, loc.startColumn);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4runtimecodegen.cpp, line 40, as _ZN3QV414RuntimeCodegen19throwReferenceErrorERKN6QQmlJS14SourceLocationERK7QString
namespace QV4 {
using namespace QQmlJS;
inline void RuntimeCodegen::throwReferenceError(const SourceLocation &loc, const QString &detail)
{
    if (hasError())
        return;

    Codegen::throwReferenceError(loc, detail);
    engine->throwReferenceError(detail, _module->fileName, loc.startLine, loc.startColumn);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/compiler/qv4compilerscanfunctions.cpp, line 52, as _ZN3QV48Compiler13ScanFunctions16enterEnvironmentEPN6QQmlJS3AST4NodeENS0_11ContextTypeERK7QString
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS;
using namespace QQmlJS::AST;
inline void ScanFunctions::enterEnvironment(Node *node, ContextType compilationMode, const QString &name)
{
    Context *c = _cg->_module->contextMap.value(node);
    if (!c)
        c = _cg->_module->newContext(node, _context, compilationMode);
    if (!c->isStrict)
        c->isStrict = _cg->_strictMode;
    c->name = name;
    _contextStack.append(c);
    _context = c;
}
}  // namespace QV4::Compiler

//  from ../qtdeclarative/src/qml/compiler/qv4compilerscanfunctions.cpp, line 64, as _ZN3QV48Compiler13ScanFunctions16leaveEnvironmentEv
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS;
using namespace QQmlJS::AST;
inline void ScanFunctions::leaveEnvironment()
{
    _contextStack.pop();
    _context = _contextStack.isEmpty() ? nullptr : _contextStack.top();
}
}  // namespace QV4::Compiler

//  from ../qtdeclarative/src/qml/compiler/qv4compilerscanfunctions.cpp, line 29, as _ZN3QV48Compiler13ScanFunctionsC1EPNS0_7CodegenERK7QStringNS0_11ContextTypeE
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS;
using namespace QQmlJS::AST;
inline ScanFunctions::ScanFunctions(Codegen *cg, const QString &sourceCode, ContextType defaultProgramType)
    : QQmlJS::AST::Visitor(cg->recursionDepth())
    , _cg(cg)
    , _sourceCode(sourceCode)
    , _context(nullptr)
    , _allowFuncDecls(true)
    , defaultProgramType(defaultProgramType)
{
}
}  // namespace QV4::Compiler
//  -----------------------------------------------------------------------

//  QV4::RuntimeCodegen::RuntimeCodegen(ExecutionEngine *engine,
//      Compiler::JSUnitGenerator *jsUnitGenerator, bool strict)
extern "C" Q_DECL_EXPORT
QV4::RuntimeCodegen *ritual_ZN3QV414RuntimeCodegenC1EPNS_15ExecutionEngineEPNS_8Compiler15JSUnitGeneratorEb(
    QV4::ExecutionEngine *engine,
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator,
    bool strict) {
  return new QV4::RuntimeCodegen(engine, jsUnitGenerator, strict);
}

//  void QV4::RuntimeCodegen::throwSyntaxError(const QQmlJS::SourceLocation
//      &loc, const QString &detail)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414RuntimeCodegen16throwSyntaxErrorERKN6QQmlJS14SourceLocationERK7QString(
    QV4::RuntimeCodegen *self,
    const QQmlJS::SourceLocation *loc,
    const QString *detail) {
  self->throwSyntaxError(*loc, *detail);
}

//  void QV4::RuntimeCodegen::throwReferenceError(const
//      QQmlJS::SourceLocation &loc, const QString &detail)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414RuntimeCodegen19throwReferenceErrorERKN6QQmlJS14SourceLocationERK7QString(
    QV4::RuntimeCodegen *self,
    const QQmlJS::SourceLocation *loc,
    const QString *detail) {
  self->throwReferenceError(*loc, *detail);
}

//  void QV4::RuntimeCodegen::throwSyntaxError(const QQmlJS::SourceLocation
//      &loc, const QString &detail)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN3QV414RuntimeCodegen16throwSyntaxErrorERKN6QQmlJS14SourceLocationERK7QString(
    QV4::RuntimeCodegen *self,
    const QQmlJS::SourceLocation *loc,
    const QString *detail) {
  self->QV4::RuntimeCodegen::throwSyntaxError(*loc, *detail);
}

//  void QV4::RuntimeCodegen::throwReferenceError(const
//      QQmlJS::SourceLocation &loc, const QString &detail)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN3QV414RuntimeCodegen19throwReferenceErrorERKN6QQmlJS14SourceLocationERK7QString(
    QV4::RuntimeCodegen *self,
    const QQmlJS::SourceLocation *loc,
    const QString *detail) {
  self->QV4::RuntimeCodegen::throwReferenceError(*loc, *detail);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ExecutionEngine * QV4::RuntimeCodegen::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV414RuntimeCodegen6engine(
    QV4::RuntimeCodegen *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::RuntimeCodegen::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414RuntimeCodegen6engine(
    QV4::RuntimeCodegen *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::RuntimeCodegen, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_RuntimeCodegen() {
  return new QMetaType(QMetaType::fromType<QV4::RuntimeCodegen>());
}
