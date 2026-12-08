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
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtdeclarative/src/qml/compiler/qv4compilercontext.cpp, line 41, as _ZNK3QV48Compiler7Context6Member16requiresTDZCheckERKN6QQmlJS14SourceLocationEb
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS::AST;
using namespace QQmlJS;
inline bool Context::Member::requiresTDZCheck(const SourceLocation &accessLocation, bool accessAcrossContextBoundaries) const
{
    if (!isLexicallyScoped())
        return false;

    if (accessAcrossContextBoundaries)
        return true;

    if (!accessLocation.isValid() || !declarationLocation.isValid())
        return true;

    return accessLocation.begin() < declarationLocation.end();
}
}  // namespace QV4::Compiler

//  from ../qtdeclarative/src/qml/compiler/qv4compilercontext.cpp, line 55, as _ZN3QV48Compiler7Context11addLocalVarERK7QStringNS1_10MemberTypeEN6QQmlJS3AST13VariableScopeEPNS7_18FunctionExpressionERKNS6_14SourceLocationEb
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS::AST;
using namespace QQmlJS;
inline bool Context::addLocalVar(
        const QString &name, Context::MemberType type, VariableScope scope,
        FunctionExpression *function, const QQmlJS::SourceLocation &declarationLocation,
        bool isInjected)
{
    // ### can this happen?
    if (name.isEmpty())
        return true;

    if (type != FunctionDefinition) {
        if (formals && formals->containsName(name))
            return (scope == VariableScope::Var);
    }
    if (!isCatchBlock || name != caughtVariable) {
        MemberMap::iterator it = members.find(name);
        if (it != members.end()) {
            if (scope != VariableScope::Var || (*it).scope != VariableScope::Var)
                return false;
            if ((*it).type <= type) {
                (*it).type = type;
                (*it).function = function;
            }
            return true;
        }
    }

    // hoist var declarations to the function level
    if (contextType == ContextType::Block && (scope == VariableScope::Var && type != MemberType::FunctionDefinition))
        return parent->addLocalVar(name, type, scope, function, declarationLocation);

    Member m;
    m.type = type;
    m.function = function;
    m.scope = scope;
    m.declarationLocation = declarationLocation;
    m.isInjected = isInjected;
    members.insert(name, m);
    return true;
}
}  // namespace QV4::Compiler

//  from ../qtdeclarative/src/qml/compiler/qv4compilercontext.cpp, line 95, as _ZN3QV48Compiler7Context11resolveNameERK7QStringRKN6QQmlJS14SourceLocationE
namespace QV4::Compiler {
using namespace QV4;
using namespace QQmlJS::AST;
using namespace QQmlJS;
inline Context::ResolvedName Context::resolveName(const QString &name, const QQmlJS::SourceLocation &accessLocation)
{
    int scope = 0;
    Context *c = this;

    ResolvedName result;

    while (c) {
        if (c->isWithBlock)
            return result;

        Context::Member m = c->findMember(name);
        if (!c->parent && m.index < 0)
            break;

        if (m.type != Context::UndefinedMember) {
            result.type = m.canEscape ? ResolvedName::Local : ResolvedName::Stack;
            result.memberType = m.type;
            result.scope = scope;
            result.index = m.index;
            result.isConst = (m.scope == VariableScope::Const);
            result.requiresTDZCheck = m.requiresTDZCheck(accessLocation, c != this) || c->isCaseBlock();
            if (c->isStrict && (name == QLatin1String("arguments") || name == QLatin1String("eval")))
                result.isArgOrEval = true;
            result.declarationLocation = m.declarationLocation;
            result.isInjected = m.isInjected;
            return result;
        }
        const int argIdx = c->findArgument(name, &result.isInjected);
        if (argIdx != -1) {
            if (c->argumentsCanEscape) {
                result.index = argIdx + c->locals.size();
                result.scope = scope;
                result.type = ResolvedName::Local;
                result.isConst = false;
                return result;
            } else {
                result.index = argIdx + sizeof(CallData) / sizeof(StaticValue) - 1;
                result.scope = 0;
                result.type = ResolvedName::Stack;
                result.isConst = false;
                return result;
            }
        }
        if (c->hasDirectEval) {
            Q_ASSERT(!c->isStrict && c->contextType != ContextType::Block);
            return result;
        }

        if (c->requiresExecutionContext)
            ++scope;
        c = c->parent;
    }

    if (!c)
        return result;

    if (c->contextType == ContextType::ESModule) {
        for (int i = 0; i < c->importEntries.size(); ++i) {
            if (c->importEntries.at(i).localName == name) {
                result.index = i;
                result.type = ResolvedName::Import;
                result.isConst = true;
                // We don't know at compile time whether the imported value is let/const or not.
                result.requiresTDZCheck = true;
                return result;
            }
        }
    }

    // ### can we relax the restrictions here?
    if (c->contextType == ContextType::Eval)
        return result;

    if (c->contextType == ContextType::Binding || c->contextType == ContextType::ScriptImportedByQML)
        result.type = ResolvedName::QmlGlobal;
    else
        result.type = ResolvedName::Global;
    return result;
}
}  // namespace QV4::Compiler
//  -----------------------------------------------------------------------

//  QV4::Compiler::Context::Context(Context *parent, ContextType type)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context *ritual_ZN3QV48Compiler7ContextC1EPS1_NS0_11ContextTypeE(
    QV4::Compiler::Context *parent,
    QV4::Compiler::ContextType type) {
  return new QV4::Compiler::Context(parent, type);
}

//  bool QV4::Compiler::Context::hasArgument(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context11hasArgumentERK7QString(
    const QV4::Compiler::Context *self,
    const QString *name) {
  return self->hasArgument(*name);
}

//  int QV4::Compiler::Context::findArgument(const QString &name, bool
//      *isInjected) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV48Compiler7Context12findArgumentERK7QStringPb(
    const QV4::Compiler::Context *self,
    const QString *name,
    bool *isInjected) {
  return self->findArgument(*name, isInjected);
}

//  Member QV4::Compiler::Context::findMember(const QString &name) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::Member *ritual_ZNK3QV48Compiler7Context10findMemberERK7QString(
    const QV4::Compiler::Context *self,
    const QString *name) {
  return new QV4::Compiler::Context::Member(self->findMember(*name));
}

//  bool QV4::Compiler::Context::memberInfo(const QString &name, const Member
//      **m) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context10memberInfoERK7QStringPPKNS1_6MemberE(
    const QV4::Compiler::Context *self,
    const QString *name,
    const QV4::Compiler::Context::Member **m) {
  return self->memberInfo(*name, m);
}

//  bool QV4::Compiler::Context::requiresImplicitReturnValue() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context27requiresImplicitReturnValueEv(
    const QV4::Compiler::Context *self) {
  return self->requiresImplicitReturnValue();
}

//  void QV4::Compiler::Context::addUsedVariable(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context15addUsedVariableERK7QString(
    QV4::Compiler::Context *self,
    const QString *name) {
  self->addUsedVariable(*name);
}

//  bool QV4::Compiler::Context::addLocalVar(const QString &name, MemberType
//      contextType, QQmlJS::AST::VariableScope scope,
//      QQmlJS::AST::FunctionExpression *function, const
//      QQmlJS::SourceLocation &declarationLocation, bool isInjected)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Compiler7Context11addLocalVarERK7QStringNS1_10MemberTypeEN6QQmlJS3AST13VariableScopeEPNS7_18FunctionExpressionERKNS6_14SourceLocationEb(
    QV4::Compiler::Context *self,
    const QString *name,
    QV4::Compiler::Context::MemberType contextType,
    QQmlJS::AST::VariableScope scope,
    QQmlJS::AST::FunctionExpression *function,
    const QQmlJS::SourceLocation *declarationLocation,
    bool isInjected) {
  return self->addLocalVar(
      *name,
      contextType,
      scope,
      function,
      *declarationLocation,
      isInjected);
}

//  ResolvedName QV4::Compiler::Context::resolveName(const QString &name,
//      const QQmlJS::SourceLocation &accessLocation)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::ResolvedName *ritual_ZN3QV48Compiler7Context11resolveNameERK7QStringRKN6QQmlJS14SourceLocationE(
    QV4::Compiler::Context *self,
    const QString *name,
    const QQmlJS::SourceLocation *accessLocation) {
  return new QV4::Compiler::Context::ResolvedName(
      self->resolveName(
          *name,
          *accessLocation));
}

//  bool QV4::Compiler::Context::canHaveTailCalls() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context16canHaveTailCallsEv(
    const QV4::Compiler::Context *self) {
  return self->canHaveTailCalls();
}

//  bool QV4::Compiler::Context::isCaseBlock() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context11isCaseBlockEv(
    const QV4::Compiler::Context *self) {
  return self->isCaseBlock();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmljsast_p.h>
#include <QtCore/qbytearray.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qlist.h>

//  reads the data member Context * QV4::Compiler::Context::parent
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context *ritual_get_3QV48Compiler7Context6parent(
    QV4::Compiler::Context *self) {
  return self->parent;
}

//  writes the data member Context * QV4::Compiler::Context::parent
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6parent(
    QV4::Compiler::Context *self,
    QV4::Compiler::Context *value) {
  self->parent = value;
}

//  reads the data member QString QV4::Compiler::Context::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler7Context4name(
    QV4::Compiler::Context *self) {
  return new QString(self->name);
}

//  writes the data member QString QV4::Compiler::Context::name
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context4name(
    QV4::Compiler::Context *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int QV4::Compiler::Context::line
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context4line(QV4::Compiler::Context *self) {
  return self->line;
}

//  writes the data member int QV4::Compiler::Context::line
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context4line(
    QV4::Compiler::Context *self,
    int value) {
  self->line = value;
}

//  reads the data member int QV4::Compiler::Context::column
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context6column(QV4::Compiler::Context *self) {
  return self->column;
}

//  writes the data member int QV4::Compiler::Context::column
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6column(
    QV4::Compiler::Context *self,
    int value) {
  self->column = value;
}

//  reads the data member int QV4::Compiler::Context::registerCountInFunction
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context23registerCountInFunction(
    QV4::Compiler::Context *self) {
  return self->registerCountInFunction;
}

//  writes the data member int
//      QV4::Compiler::Context::registerCountInFunction
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context23registerCountInFunction(
    QV4::Compiler::Context *self,
    int value) {
  self->registerCountInFunction = value;
}

//  reads the data member int QV4::Compiler::Context::functionIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context13functionIndex(
    QV4::Compiler::Context *self) {
  return self->functionIndex;
}

//  writes the data member int QV4::Compiler::Context::functionIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context13functionIndex(
    QV4::Compiler::Context *self,
    int value) {
  self->functionIndex = value;
}

//  reads the data member int QV4::Compiler::Context::blockIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context10blockIndex(
    QV4::Compiler::Context *self) {
  return self->blockIndex;
}

//  writes the data member int QV4::Compiler::Context::blockIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context10blockIndex(
    QV4::Compiler::Context *self,
    int value) {
  self->blockIndex = value;
}

//  reads the data member QQmlJS::AST::FormalParameterList *
//      QV4::Compiler::Context::formals
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FormalParameterList *ritual_get_3QV48Compiler7Context7formals(
    QV4::Compiler::Context *self) {
  return self->formals;
}

//  writes the data member QQmlJS::AST::FormalParameterList *
//      QV4::Compiler::Context::formals
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context7formals(
    QV4::Compiler::Context *self,
    QQmlJS::AST::FormalParameterList *value) {
  self->formals = value;
}

//  reads the data member QQmlJS::AST::BoundNames
//      QV4::Compiler::Context::arguments
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundNames *ritual_get_3QV48Compiler7Context9arguments(
    QV4::Compiler::Context *self) {
  return &self->arguments;
}

//  writes the data member QQmlJS::AST::BoundNames
//      QV4::Compiler::Context::arguments
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context9arguments(
    QV4::Compiler::Context *self,
    const QQmlJS::AST::BoundNames *value) {
  self->arguments = *value;
}

//  reads the data member QQmlJS::AST::Type *
//      QV4::Compiler::Context::returnType
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Type *ritual_get_3QV48Compiler7Context10returnType(
    QV4::Compiler::Context *self) {
  return self->returnType;
}

//  writes the data member QQmlJS::AST::Type *
//      QV4::Compiler::Context::returnType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context10returnType(
    QV4::Compiler::Context *self,
    QQmlJS::AST::Type *value) {
  self->returnType = value;
}

//  reads the data member QStringList QV4::Compiler::Context::locals
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_3QV48Compiler7Context6locals(
    QV4::Compiler::Context *self) {
  return &self->locals;
}

//  writes the data member QStringList QV4::Compiler::Context::locals
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6locals(
    QV4::Compiler::Context *self,
    const QList<QString> *value) {
  self->locals = *value;
}

//  reads the data member QStringList QV4::Compiler::Context::moduleRequests
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_3QV48Compiler7Context14moduleRequests(
    QV4::Compiler::Context *self) {
  return &self->moduleRequests;
}

//  writes the data member QStringList QV4::Compiler::Context::moduleRequests
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context14moduleRequests(
    QV4::Compiler::Context *self,
    const QList<QString> *value) {
  self->moduleRequests = *value;
}

//  reads the data member QList<ImportEntry>
//      QV4::Compiler::Context::importEntries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ImportEntry> *ritual_get_3QV48Compiler7Context13importEntries(
    QV4::Compiler::Context *self) {
  return &self->importEntries;
}

//  writes the data member QList<ImportEntry>
//      QV4::Compiler::Context::importEntries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context13importEntries(
    QV4::Compiler::Context *self,
    const QList<QV4::Compiler::ImportEntry> *value) {
  self->importEntries = *value;
}

//  reads the data member QList<ExportEntry>
//      QV4::Compiler::Context::exportEntries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ExportEntry> *ritual_get_3QV48Compiler7Context13exportEntries(
    QV4::Compiler::Context *self) {
  return &self->exportEntries;
}

//  writes the data member QList<ExportEntry>
//      QV4::Compiler::Context::exportEntries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context13exportEntries(
    QV4::Compiler::Context *self,
    const QList<QV4::Compiler::ExportEntry> *value) {
  self->exportEntries = *value;
}

//  reads the data member QString
//      QV4::Compiler::Context::localNameForDefaultExport
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler7Context25localNameForDefaultExport(
    QV4::Compiler::Context *self) {
  return new QString(self->localNameForDefaultExport);
}

//  writes the data member QString
//      QV4::Compiler::Context::localNameForDefaultExport
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context25localNameForDefaultExport(
    QV4::Compiler::Context *self,
    const QString *value) {
  self->localNameForDefaultExport = *value;
}

//  reads the data member QList<Context *>
//      QV4::Compiler::Context::nestedContexts
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Context *> *ritual_get_3QV48Compiler7Context14nestedContexts(
    QV4::Compiler::Context *self) {
  return &self->nestedContexts;
}

//  writes the data member QList<Context *>
//      QV4::Compiler::Context::nestedContexts
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context14nestedContexts(
    QV4::Compiler::Context *self,
    const QList<QV4::Compiler::Context *> *value) {
  self->nestedContexts = *value;
}

//  reads the data member ControlFlow * QV4::Compiler::Context::controlFlow
extern "C" Q_DECL_EXPORT
QV4::Compiler::ControlFlow *ritual_get_3QV48Compiler7Context11controlFlow(
    QV4::Compiler::Context *self) {
  return self->controlFlow;
}

//  writes the data member ControlFlow * QV4::Compiler::Context::controlFlow
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context11controlFlow(
    QV4::Compiler::Context *self,
    QV4::Compiler::ControlFlow *value) {
  self->controlFlow = value;
}

//  reads the data member QByteArray QV4::Compiler::Context::code
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_3QV48Compiler7Context4code(
    QV4::Compiler::Context *self) {
  return &self->code;
}

//  writes the data member QByteArray QV4::Compiler::Context::code
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context4code(
    QV4::Compiler::Context *self,
    const QByteArray *value) {
  self->code = *value;
}

//  reads the data member QList<CompiledData::CodeOffsetToLineAndStatement>
//      QV4::Compiler::Context::lineAndStatementNumberMapping
extern "C" Q_DECL_EXPORT
QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *ritual_get_3QV48Compiler7Context29lineAndStatementNumberMapping(
    QV4::Compiler::Context *self) {
  return &self->lineAndStatementNumberMapping;
}

//  writes the data member QList<CompiledData::CodeOffsetToLineAndStatement>
//      QV4::Compiler::Context::lineAndStatementNumberMapping
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context29lineAndStatementNumberMapping(
    QV4::Compiler::Context *self,
    const QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *value) {
  self->lineAndStatementNumberMapping = *value;
}

//  reads the data member int QV4::Compiler::Context::nRegisters
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context10nRegisters(
    QV4::Compiler::Context *self) {
  return self->nRegisters;
}

//  writes the data member int QV4::Compiler::Context::nRegisters
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context10nRegisters(
    QV4::Compiler::Context *self,
    int value) {
  self->nRegisters = value;
}

//  reads the data member int QV4::Compiler::Context::registerOffset
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context14registerOffset(
    QV4::Compiler::Context *self) {
  return self->registerOffset;
}

//  writes the data member int QV4::Compiler::Context::registerOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context14registerOffset(
    QV4::Compiler::Context *self,
    int value) {
  self->registerOffset = value;
}

//  reads the data member int
//      QV4::Compiler::Context::sizeOfLocalTemporalDeadZone
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context27sizeOfLocalTemporalDeadZone(
    QV4::Compiler::Context *self) {
  return self->sizeOfLocalTemporalDeadZone;
}

//  writes the data member int
//      QV4::Compiler::Context::sizeOfLocalTemporalDeadZone
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context27sizeOfLocalTemporalDeadZone(
    QV4::Compiler::Context *self,
    int value) {
  self->sizeOfLocalTemporalDeadZone = value;
}

//  reads the data member int
//      QV4::Compiler::Context::firstTemporalDeadZoneRegister
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context29firstTemporalDeadZoneRegister(
    QV4::Compiler::Context *self) {
  return self->firstTemporalDeadZoneRegister;
}

//  writes the data member int
//      QV4::Compiler::Context::firstTemporalDeadZoneRegister
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context29firstTemporalDeadZoneRegister(
    QV4::Compiler::Context *self,
    int value) {
  self->firstTemporalDeadZoneRegister = value;
}

//  reads the data member int
//      QV4::Compiler::Context::sizeOfRegisterTemporalDeadZone
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context30sizeOfRegisterTemporalDeadZone(
    QV4::Compiler::Context *self) {
  return self->sizeOfRegisterTemporalDeadZone;
}

//  writes the data member int
//      QV4::Compiler::Context::sizeOfRegisterTemporalDeadZone
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context30sizeOfRegisterTemporalDeadZone(
    QV4::Compiler::Context *self,
    int value) {
  self->sizeOfRegisterTemporalDeadZone = value;
}

//  reads the data member bool QV4::Compiler::Context::hasDirectEval
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context13hasDirectEval(
    QV4::Compiler::Context *self) {
  return self->hasDirectEval;
}

//  writes the data member bool QV4::Compiler::Context::hasDirectEval
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context13hasDirectEval(
    QV4::Compiler::Context *self,
    bool value) {
  self->hasDirectEval = value;
}

//  reads the data member bool QV4::Compiler::Context::allVarsEscape
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context13allVarsEscape(
    QV4::Compiler::Context *self) {
  return self->allVarsEscape;
}

//  writes the data member bool QV4::Compiler::Context::allVarsEscape
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context13allVarsEscape(
    QV4::Compiler::Context *self,
    bool value) {
  self->allVarsEscape = value;
}

//  reads the data member bool QV4::Compiler::Context::hasNestedFunctions
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context18hasNestedFunctions(
    QV4::Compiler::Context *self) {
  return self->hasNestedFunctions;
}

//  writes the data member bool QV4::Compiler::Context::hasNestedFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context18hasNestedFunctions(
    QV4::Compiler::Context *self,
    bool value) {
  self->hasNestedFunctions = value;
}

//  reads the data member bool QV4::Compiler::Context::isStrict
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context8isStrict(
    QV4::Compiler::Context *self) {
  return self->isStrict;
}

//  writes the data member bool QV4::Compiler::Context::isStrict
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context8isStrict(
    QV4::Compiler::Context *self,
    bool value) {
  self->isStrict = value;
}

//  reads the data member bool QV4::Compiler::Context::isArrowFunction
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context15isArrowFunction(
    QV4::Compiler::Context *self) {
  return self->isArrowFunction;
}

//  writes the data member bool QV4::Compiler::Context::isArrowFunction
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context15isArrowFunction(
    QV4::Compiler::Context *self,
    bool value) {
  self->isArrowFunction = value;
}

//  reads the data member bool QV4::Compiler::Context::isGenerator
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context11isGenerator(
    QV4::Compiler::Context *self) {
  return self->isGenerator;
}

//  writes the data member bool QV4::Compiler::Context::isGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context11isGenerator(
    QV4::Compiler::Context *self,
    bool value) {
  self->isGenerator = value;
}

//  reads the data member bool QV4::Compiler::Context::usesThis
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context8usesThis(
    QV4::Compiler::Context *self) {
  return self->usesThis;
}

//  writes the data member bool QV4::Compiler::Context::usesThis
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context8usesThis(
    QV4::Compiler::Context *self,
    bool value) {
  self->usesThis = value;
}

//  reads the data member bool
//      QV4::Compiler::Context::innerFunctionAccessesThis
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context25innerFunctionAccessesThis(
    QV4::Compiler::Context *self) {
  return self->innerFunctionAccessesThis;
}

//  writes the data member bool
//      QV4::Compiler::Context::innerFunctionAccessesThis
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context25innerFunctionAccessesThis(
    QV4::Compiler::Context *self,
    bool value) {
  self->innerFunctionAccessesThis = value;
}

//  reads the data member bool
//      QV4::Compiler::Context::innerFunctionAccessesNewTarget
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context30innerFunctionAccessesNewTarget(
    QV4::Compiler::Context *self) {
  return self->innerFunctionAccessesNewTarget;
}

//  writes the data member bool
//      QV4::Compiler::Context::innerFunctionAccessesNewTarget
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context30innerFunctionAccessesNewTarget(
    QV4::Compiler::Context *self,
    bool value) {
  self->innerFunctionAccessesNewTarget = value;
}

//  reads the data member bool QV4::Compiler::Context::returnsClosure
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context14returnsClosure(
    QV4::Compiler::Context *self) {
  return self->returnsClosure;
}

//  writes the data member bool QV4::Compiler::Context::returnsClosure
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context14returnsClosure(
    QV4::Compiler::Context *self,
    bool value) {
  self->returnsClosure = value;
}

//  reads the data member bool QV4::Compiler::Context::argumentsCanEscape
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context18argumentsCanEscape(
    QV4::Compiler::Context *self) {
  return self->argumentsCanEscape;
}

//  writes the data member bool QV4::Compiler::Context::argumentsCanEscape
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context18argumentsCanEscape(
    QV4::Compiler::Context *self,
    bool value) {
  self->argumentsCanEscape = value;
}

//  reads the data member bool
//      QV4::Compiler::Context::requiresExecutionContext
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context24requiresExecutionContext(
    QV4::Compiler::Context *self) {
  return self->requiresExecutionContext;
}

//  writes the data member bool
//      QV4::Compiler::Context::requiresExecutionContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context24requiresExecutionContext(
    QV4::Compiler::Context *self,
    bool value) {
  self->requiresExecutionContext = value;
}

//  reads the data member bool QV4::Compiler::Context::isWithBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context11isWithBlock(
    QV4::Compiler::Context *self) {
  return self->isWithBlock;
}

//  writes the data member bool QV4::Compiler::Context::isWithBlock
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context11isWithBlock(
    QV4::Compiler::Context *self,
    bool value) {
  self->isWithBlock = value;
}

//  reads the data member bool QV4::Compiler::Context::isCatchBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context12isCatchBlock(
    QV4::Compiler::Context *self) {
  return self->isCatchBlock;
}

//  writes the data member bool QV4::Compiler::Context::isCatchBlock
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12isCatchBlock(
    QV4::Compiler::Context *self,
    bool value) {
  self->isCatchBlock = value;
}

//  reads the data member QString QV4::Compiler::Context::caughtVariable
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler7Context14caughtVariable(
    QV4::Compiler::Context *self) {
  return new QString(self->caughtVariable);
}

//  writes the data member QString QV4::Compiler::Context::caughtVariable
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context14caughtVariable(
    QV4::Compiler::Context *self,
    const QString *value) {
  self->caughtVariable = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::lastBlockInitializerLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_3QV48Compiler7Context28lastBlockInitializerLocation(
    QV4::Compiler::Context *self) {
  return &self->lastBlockInitializerLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::lastBlockInitializerLocation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context28lastBlockInitializerLocation(
    QV4::Compiler::Context *self,
    const QQmlJS::SourceLocation *value) {
  self->lastBlockInitializerLocation = *value;
}

//  reads the data member UsesArgumentsObject
//      QV4::Compiler::Context::usesArgumentsObject
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::UsesArgumentsObject ritual_get_3QV48Compiler7Context19usesArgumentsObject(
    QV4::Compiler::Context *self) {
  return self->usesArgumentsObject;
}

//  writes the data member UsesArgumentsObject
//      QV4::Compiler::Context::usesArgumentsObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context19usesArgumentsObject(
    QV4::Compiler::Context *self,
    QV4::Compiler::Context::UsesArgumentsObject value) {
  self->usesArgumentsObject = value;
}

//  reads the data member ContextType QV4::Compiler::Context::contextType
extern "C" Q_DECL_EXPORT
QV4::Compiler::ContextType ritual_get_3QV48Compiler7Context11contextType(
    QV4::Compiler::Context *self) {
  return self->contextType;
}

//  writes the data member ContextType QV4::Compiler::Context::contextType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context11contextType(
    QV4::Compiler::Context *self,
    QV4::Compiler::ContextType value) {
  self->contextType = value;
}

//  QList<QV4::Compiler::Context *>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Context *> *ritual_list_make_QV4__Compiler__Context_ptr() {
  return new QList<QV4::Compiler::Context *>();
}

//  void QList<QV4::Compiler::Context *>::append(const QV4::Compiler::Context
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__Context_ptr(
    QList<QV4::Compiler::Context *> *self,
    QV4::Compiler::Context *element) {
  self->append(element);
}

//  qsizetype QList<QV4::Compiler::Context *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__Context_ptr(
    const QList<QV4::Compiler::Context *> *self) {
  return self->size();
}

//  const QV4::Compiler::Context * &QList<QV4::Compiler::Context
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context *ritual_list_at_QV4__Compiler__Context_ptr(
    const QList<QV4::Compiler::Context *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QV4::Compiler::Context *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__Context_ptr(
    QList<QV4::Compiler::Context *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QString> QV4::Compiler::Context::usedVariables
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_get_3QV48Compiler7Context13usedVariables(
    QV4::Compiler::Context *self) {
  return &self->usedVariables;
}

//  writes the data member QSet<QString>
//      QV4::Compiler::Context::usedVariables
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context13usedVariables(
    QV4::Compiler::Context *self,
    const QSet<QString> *value) {
  self->usedVariables = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Context, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Context() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Context>());
}

//  the QMetaType of QList<QV4::Compiler::Context *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Compiler__Context_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Compiler::Context *>>());
}

//  the QMetaSequence of QList<QV4::Compiler::Context *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Compiler__Context_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Compiler::Context *>>());
}
