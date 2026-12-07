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

//  A QQmlJS::AST::ForEachStatement that Python can take functions over in. Every QQmlJS::AST::ForEachStatement
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ForEachStatementCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ForEachStatementCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ForEachStatementCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ForEachStatementCall10)(const void *, int *);
class CuteQQmlJS_AST_ForEachStatement : public QQmlJS::AST::ForEachStatement {
public:
  using QQmlJS::AST::ForEachStatement::ForEachStatement;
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node13statementCastEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node14expressionCastEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20binaryExpressionCastEv")) {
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

  //  void QQmlJS::AST::ForEachStatement::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall0 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::ForEachStatement::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::ForEachStatement::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall1 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ForEachStatement::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::ForEachStatement::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall2 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ForEachStatement::lastSourceLocation();
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall3 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall4 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall5 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall6 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall6>(taken[6]);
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
      CuteQQmlJS_AST_ForEachStatementCall7 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall8 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall9 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ForEachStatementCall10 call = reinterpret_cast<CuteQQmlJS_AST_ForEachStatementCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::ForEachStatement::ForEachStatement(ExpressionNode *i,
//      ExpressionNode *e, Statement *stmt)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ForEachStatement *ritual_ZN6QQmlJS3AST16ForEachStatementC1EPNS0_14ExpressionNodeES3_PNS0_9StatementE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExpressionNode *i,
    QQmlJS::AST::ExpressionNode *e,
    QQmlJS::AST::Statement *stmt) {
  return new (pool) CuteQQmlJS_AST_ForEachStatement(i, e, stmt);
}

//  QQmlJS::AST::ForEachStatement::ForEachStatement(PatternElement *v,
//      ExpressionNode *e, Statement *stmt)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ForEachStatement *ritual_ZN6QQmlJS3AST16ForEachStatementC1EPNS0_14PatternElementEPNS0_14ExpressionNodeEPNS0_9StatementE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::PatternElement *v,
    QQmlJS::AST::ExpressionNode *e,
    QQmlJS::AST::Statement *stmt) {
  return new (pool) CuteQQmlJS_AST_ForEachStatement(v, e, stmt);
}

//  void QQmlJS::AST::ForEachStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST16ForEachStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ForEachStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ForEachStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST16ForEachStatement19firstSourceLocationEv(
    const QQmlJS::AST::ForEachStatement *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ForEachStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST16ForEachStatement18lastSourceLocationEv(
    const QQmlJS::AST::ForEachStatement *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  PatternElement *QQmlJS::AST::ForEachStatement::declaration() const
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElement *ritual_ZNK6QQmlJS3AST16ForEachStatement11declarationEv(
    const QQmlJS::AST::ForEachStatement *self) {
  return self->declaration();
}

//  a Python function taken by a CuteQQmlJS_AST_ForEachStatement, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_ForEachStatement(
    QQmlJS::AST::ForEachStatement *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_ForEachStatement *>(self)->take(key, call);
}

//  void QQmlJS::AST::ForEachStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST16ForEachStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ForEachStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::ForEachStatement::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ForEachStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST16ForEachStatement19firstSourceLocationEv(
    const QQmlJS::AST::ForEachStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ForEachStatement::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ForEachStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST16ForEachStatement18lastSourceLocationEv(
    const QQmlJS::AST::ForEachStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ForEachStatement::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Node * QQmlJS::AST::ForEachStatement::lhs
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Node *ritual_get_6QQmlJS3AST16ForEachStatement3lhs(
    QQmlJS::AST::ForEachStatement *self) {
  return self->lhs;
}

//  writes the data member Node * QQmlJS::AST::ForEachStatement::lhs
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement3lhs(
    QQmlJS::AST::ForEachStatement *self,
    QQmlJS::AST::Node *value) {
  self->lhs = value;
}

//  reads the data member ExpressionNode *
//      QQmlJS::AST::ForEachStatement::expression
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST16ForEachStatement10expression(
    QQmlJS::AST::ForEachStatement *self) {
  return self->expression;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::ForEachStatement::expression
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement10expression(
    QQmlJS::AST::ForEachStatement *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->expression = value;
}

//  reads the data member Statement *
//      QQmlJS::AST::ForEachStatement::statement
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_get_6QQmlJS3AST16ForEachStatement9statement(
    QQmlJS::AST::ForEachStatement *self) {
  return self->statement;
}

//  writes the data member Statement *
//      QQmlJS::AST::ForEachStatement::statement
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement9statement(
    QQmlJS::AST::ForEachStatement *self,
    QQmlJS::AST::Statement *value) {
  self->statement = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::forToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16ForEachStatement8forToken(
    QQmlJS::AST::ForEachStatement *self) {
  return &self->forToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::forToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement8forToken(
    QQmlJS::AST::ForEachStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->forToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::lparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16ForEachStatement11lparenToken(
    QQmlJS::AST::ForEachStatement *self) {
  return &self->lparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::lparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement11lparenToken(
    QQmlJS::AST::ForEachStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->lparenToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::inOfToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16ForEachStatement9inOfToken(
    QQmlJS::AST::ForEachStatement *self) {
  return &self->inOfToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::inOfToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement9inOfToken(
    QQmlJS::AST::ForEachStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->inOfToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::rparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16ForEachStatement11rparenToken(
    QQmlJS::AST::ForEachStatement *self) {
  return &self->rparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ForEachStatement::rparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement11rparenToken(
    QQmlJS::AST::ForEachStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->rparenToken = *value;
}

//  reads the data member ForEachType QQmlJS::AST::ForEachStatement::type
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ForEachType ritual_get_6QQmlJS3AST16ForEachStatement4type(
    QQmlJS::AST::ForEachStatement *self) {
  return self->type;
}

//  writes the data member ForEachType QQmlJS::AST::ForEachStatement::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16ForEachStatement4type(
    QQmlJS::AST::ForEachStatement *self,
    QQmlJS::AST::ForEachType value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::ForEachStatement, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_ForEachStatement() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::ForEachStatement>());
}
