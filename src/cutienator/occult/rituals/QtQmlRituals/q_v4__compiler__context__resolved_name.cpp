//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::Compiler::Context::ResolvedName::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Context12ResolvedName7isValidEv(
    const QV4::Compiler::Context::ResolvedName *self) {
  return self->isValid();
}

//  QV4::Compiler::Context::ResolvedName::~ResolvedName()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context12ResolvedNameD1Ev(
    QV4::Compiler::Context::ResolvedName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmljssourcelocation_p.h>

//  QV4::Compiler::Context::ResolvedName::ResolvedName()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::ResolvedName *ritual_ZN3QV48Compiler7Context12ResolvedNameC1Ev() {
  return new QV4::Compiler::Context::ResolvedName();
}

//  QV4::Compiler::Context::ResolvedName::ResolvedName(const
//      QV4::Compiler::Context::ResolvedName &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::ResolvedName *ritual_ZN3QV48Compiler7Context12ResolvedNameC1ERKS2_(
    const QV4::Compiler::Context::ResolvedName *other) {
  return new QV4::Compiler::Context::ResolvedName(*other);
}

//  reads the data member Type QV4::Compiler::Context::ResolvedName::type
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::ResolvedName::Type ritual_get_3QV48Compiler7Context12ResolvedName4type(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->type;
}

//  writes the data member Type QV4::Compiler::Context::ResolvedName::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName4type(
    QV4::Compiler::Context::ResolvedName *self,
    QV4::Compiler::Context::ResolvedName::Type value) {
  self->type = value;
}

//  reads the data member Context::MemberType
//      QV4::Compiler::Context::ResolvedName::memberType
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::MemberType ritual_get_3QV48Compiler7Context12ResolvedName10memberType(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->memberType;
}

//  writes the data member Context::MemberType
//      QV4::Compiler::Context::ResolvedName::memberType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName10memberType(
    QV4::Compiler::Context::ResolvedName *self,
    QV4::Compiler::Context::MemberType value) {
  self->memberType = value;
}

//  reads the data member bool
//      QV4::Compiler::Context::ResolvedName::isArgOrEval
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context12ResolvedName11isArgOrEval(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->isArgOrEval;
}

//  writes the data member bool
//      QV4::Compiler::Context::ResolvedName::isArgOrEval
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName11isArgOrEval(
    QV4::Compiler::Context::ResolvedName *self,
    bool value) {
  self->isArgOrEval = value;
}

//  reads the data member bool QV4::Compiler::Context::ResolvedName::isConst
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context12ResolvedName7isConst(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->isConst;
}

//  writes the data member bool QV4::Compiler::Context::ResolvedName::isConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName7isConst(
    QV4::Compiler::Context::ResolvedName *self,
    bool value) {
  self->isConst = value;
}

//  reads the data member bool
//      QV4::Compiler::Context::ResolvedName::requiresTDZCheck
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context12ResolvedName16requiresTDZCheck(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->requiresTDZCheck;
}

//  writes the data member bool
//      QV4::Compiler::Context::ResolvedName::requiresTDZCheck
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName16requiresTDZCheck(
    QV4::Compiler::Context::ResolvedName *self,
    bool value) {
  self->requiresTDZCheck = value;
}

//  reads the data member bool
//      QV4::Compiler::Context::ResolvedName::isInjected
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Context12ResolvedName10isInjected(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->isInjected;
}

//  writes the data member bool
//      QV4::Compiler::Context::ResolvedName::isInjected
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName10isInjected(
    QV4::Compiler::Context::ResolvedName *self,
    bool value) {
  self->isInjected = value;
}

//  reads the data member int QV4::Compiler::Context::ResolvedName::scope
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context12ResolvedName5scope(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->scope;
}

//  writes the data member int QV4::Compiler::Context::ResolvedName::scope
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName5scope(
    QV4::Compiler::Context::ResolvedName *self,
    int value) {
  self->scope = value;
}

//  reads the data member int QV4::Compiler::Context::ResolvedName::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Context12ResolvedName5index(
    QV4::Compiler::Context::ResolvedName *self) {
  return self->index;
}

//  writes the data member int QV4::Compiler::Context::ResolvedName::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName5index(
    QV4::Compiler::Context::ResolvedName *self,
    int value) {
  self->index = value;
}

//  reads the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::ResolvedName::declarationLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_3QV48Compiler7Context12ResolvedName19declarationLocation(
    QV4::Compiler::Context::ResolvedName *self) {
  return &self->declarationLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::ResolvedName::declarationLocation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12ResolvedName19declarationLocation(
    QV4::Compiler::Context::ResolvedName *self,
    const QQmlJS::SourceLocation *value) {
  self->declarationLocation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Context::ResolvedName, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Context_ResolvedName() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Context::ResolvedName>());
}
