//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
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
//  -----------------------------------------------------------------------

//  bool QV4::Compiler::Context::Member::isLexicallyScoped() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context6Member17isLexicallyScopedEv(
    const QV4::Compiler::Context::Member *self) {
  return self->isLexicallyScoped();
}

//  bool QV4::Compiler::Context::Member::requiresTDZCheck(const
//      QQmlJS::SourceLocation &accessLocation, bool
//      accessAcrossContextBoundaries) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context6Member16requiresTDZCheckERKN6QQmlJS14SourceLocationEb(
    const QV4::Compiler::Context::Member *self,
    const QQmlJS::SourceLocation *accessLocation,
    bool accessAcrossContextBoundaries) {
  return self->requiresTDZCheck(
      *accessLocation,
      accessAcrossContextBoundaries);
}

//  QV4::Compiler::Context::Member::~Member()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context6MemberD1Ev(
    QV4::Compiler::Context::Member *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::Context::Member::Member()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::Member *ritual_ZN3QV48Compiler7Context6MemberC1Ev() {
  return new QV4::Compiler::Context::Member();
}

//  QV4::Compiler::Context::Member::Member(const
//      QV4::Compiler::Context::Member &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::Member *ritual_ZN3QV48Compiler7Context6MemberC1ERKS2_(
    const QV4::Compiler::Context::Member *other) {
  return new QV4::Compiler::Context::Member(*other);
}

//  reads the data member MemberType QV4::Compiler::Context::Member::type
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::MemberType ritual_get_3QV48Compiler7Context6Member4type(
    QV4::Compiler::Context::Member *self) {
  return self->type;
}

//  writes the data member MemberType QV4::Compiler::Context::Member::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member4type(
    QV4::Compiler::Context::Member *self,
    QV4::Compiler::Context::MemberType value) {
  self->type = value;
}

//  reads the data member int QV4::Compiler::Context::Member::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context6Member5index(
    QV4::Compiler::Context::Member *self) {
  return self->index;
}

//  writes the data member int QV4::Compiler::Context::Member::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member5index(
    QV4::Compiler::Context::Member *self,
    int value) {
  self->index = value;
}

//  reads the data member QQmlJS::AST::VariableScope
//      QV4::Compiler::Context::Member::scope
extern "C" Q_DECL_EXPORT
QQmlJS::AST::VariableScope ritual_get_3QV48Compiler7Context6Member5scope(
    QV4::Compiler::Context::Member *self) {
  return self->scope;
}

//  writes the data member QQmlJS::AST::VariableScope
//      QV4::Compiler::Context::Member::scope
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member5scope(
    QV4::Compiler::Context::Member *self,
    QQmlJS::AST::VariableScope value) {
  self->scope = value;
}

//  reads the data member bool QV4::Compiler::Context::Member::canEscape
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context6Member9canEscape(
    QV4::Compiler::Context::Member *self) {
  return self->canEscape;
}

//  writes the data member bool QV4::Compiler::Context::Member::canEscape
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member9canEscape(
    QV4::Compiler::Context::Member *self,
    bool value) {
  self->canEscape = value;
}

//  reads the data member bool QV4::Compiler::Context::Member::isInjected
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context6Member10isInjected(
    QV4::Compiler::Context::Member *self) {
  return self->isInjected;
}

//  writes the data member bool QV4::Compiler::Context::Member::isInjected
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member10isInjected(
    QV4::Compiler::Context::Member *self,
    bool value) {
  self->isInjected = value;
}

//  reads the data member QQmlJS::AST::FunctionExpression *
//      QV4::Compiler::Context::Member::function
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FunctionExpression *ritual_get_3QV48Compiler7Context6Member8function(
    QV4::Compiler::Context::Member *self) {
  return self->function;
}

//  writes the data member QQmlJS::AST::FunctionExpression *
//      QV4::Compiler::Context::Member::function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member8function(
    QV4::Compiler::Context::Member *self,
    QQmlJS::AST::FunctionExpression *value) {
  self->function = value;
}

//  reads the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::Member::declarationLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_3QV48Compiler7Context6Member19declarationLocation(
    QV4::Compiler::Context::Member *self) {
  return &self->declarationLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::Member::declarationLocation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context6Member19declarationLocation(
    QV4::Compiler::Context::Member *self,
    const QQmlJS::SourceLocation *value) {
  self->declarationLocation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Context::Member, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Context_Member() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Context::Member>());
}
