//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQmlJS::AST::Program that Python can take functions over in. Every QQmlJS::AST::Program
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ProgramCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ProgramCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ProgramCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ProgramCall10)(const void *, int *);
class CuteQQmlJS_AST_Program : public QQmlJS::AST::Program {
public:
  using QQmlJS::AST::Program::Program;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node19firstSourceLocationEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node18lastSourceLocationEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node14expressionCastEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20binaryExpressionCastEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node13statementCastEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  void QQmlJS::AST::Program::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall0 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::Program::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::Program::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall1 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::Program::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::Program::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall2 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::Program::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall3 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall4 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall5 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall6 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::Node::leftHandSideExpressionCast()
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall7 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall8 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall9 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ProgramCall10 call = reinterpret_cast<CuteQQmlJS_AST_ProgramCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::Program::Program(StatementList *statements)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Program *ritual_ZN6QQmlJS3AST7ProgramC1EPNS0_13StatementListE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::StatementList *statements) {
  return new (pool) CuteQQmlJS_AST_Program(statements);
}

//  void QQmlJS::AST::Program::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST7Program7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::Program *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::Program::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST7Program19firstSourceLocationEv(
    const QQmlJS::AST::Program *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::Program::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST7Program18lastSourceLocationEv(
    const QQmlJS::AST::Program *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_Program, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_Program(
    QQmlJS::AST::Program *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_Program *>(self)->take(key, call);
}

//  void QQmlJS::AST::Program::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST7Program7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::Program *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::Program::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::Program::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST7Program19firstSourceLocationEv(
    const QQmlJS::AST::Program *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::Program::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::Program::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST7Program18lastSourceLocationEv(
    const QQmlJS::AST::Program *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::Program::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member StatementList * QQmlJS::AST::Program::statements
extern "C" Q_DECL_EXPORT
QQmlJS::AST::StatementList *ritual_get_6QQmlJS3AST7Program10statements(
    QQmlJS::AST::Program *self) {
  return self->statements;
}

//  writes the data member StatementList * QQmlJS::AST::Program::statements
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST7Program10statements(
    QQmlJS::AST::Program *self,
    QQmlJS::AST::StatementList *value) {
  self->statements = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::Program, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_Program() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::Program>());
}
