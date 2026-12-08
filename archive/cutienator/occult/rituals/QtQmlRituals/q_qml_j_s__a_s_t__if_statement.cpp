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

//  A QQmlJS::AST::IfStatement that Python can take functions over in. Every QQmlJS::AST::IfStatement
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_IfStatementCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_IfStatementCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_IfStatementCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_IfStatementCall10)(const void *, int *);
class CuteQQmlJS_AST_IfStatement : public QQmlJS::AST::IfStatement {
public:
  using QQmlJS::AST::IfStatement::IfStatement;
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

  //  void QQmlJS::AST::IfStatement::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall0 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::IfStatement::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::IfStatement::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall1 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::IfStatement::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::IfStatement::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall2 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::IfStatement::lastSourceLocation();
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall3 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall4 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall5 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall6 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall6>(taken[6]);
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
      CuteQQmlJS_AST_IfStatementCall7 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall8 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall9 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_IfStatementCall10 call = reinterpret_cast<CuteQQmlJS_AST_IfStatementCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::IfStatement::IfStatement(ExpressionNode *e, Statement *t,
//      Statement *f)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::IfStatement *ritual_ZN6QQmlJS3AST11IfStatementC1EPNS0_14ExpressionNodeEPNS0_9StatementES5_(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExpressionNode *e,
    QQmlJS::AST::Statement *t,
    QQmlJS::AST::Statement *f) {
  return new (pool) CuteQQmlJS_AST_IfStatement(e, t, f);
}

//  void QQmlJS::AST::IfStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST11IfStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::IfStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::IfStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST11IfStatement19firstSourceLocationEv(
    const QQmlJS::AST::IfStatement *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::IfStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST11IfStatement18lastSourceLocationEv(
    const QQmlJS::AST::IfStatement *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_IfStatement, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_IfStatement(
    QQmlJS::AST::IfStatement *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_IfStatement *>(self)->take(key, call);
}

//  void QQmlJS::AST::IfStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST11IfStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::IfStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::IfStatement::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::IfStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST11IfStatement19firstSourceLocationEv(
    const QQmlJS::AST::IfStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::IfStatement::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::IfStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST11IfStatement18lastSourceLocationEv(
    const QQmlJS::AST::IfStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::IfStatement::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ExpressionNode *
//      QQmlJS::AST::IfStatement::expression
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST11IfStatement10expression(
    QQmlJS::AST::IfStatement *self) {
  return self->expression;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::IfStatement::expression
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement10expression(
    QQmlJS::AST::IfStatement *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->expression = value;
}

//  reads the data member Statement * QQmlJS::AST::IfStatement::ok
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_get_6QQmlJS3AST11IfStatement2ok(
    QQmlJS::AST::IfStatement *self) {
  return self->ok;
}

//  writes the data member Statement * QQmlJS::AST::IfStatement::ok
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement2ok(
    QQmlJS::AST::IfStatement *self,
    QQmlJS::AST::Statement *value) {
  self->ok = value;
}

//  reads the data member Statement * QQmlJS::AST::IfStatement::ko
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_get_6QQmlJS3AST11IfStatement2ko(
    QQmlJS::AST::IfStatement *self) {
  return self->ko;
}

//  writes the data member Statement * QQmlJS::AST::IfStatement::ko
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement2ko(
    QQmlJS::AST::IfStatement *self,
    QQmlJS::AST::Statement *value) {
  self->ko = value;
}

//  reads the data member SourceLocation QQmlJS::AST::IfStatement::ifToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST11IfStatement7ifToken(
    QQmlJS::AST::IfStatement *self) {
  return &self->ifToken;
}

//  writes the data member SourceLocation QQmlJS::AST::IfStatement::ifToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement7ifToken(
    QQmlJS::AST::IfStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->ifToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::IfStatement::lparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST11IfStatement11lparenToken(
    QQmlJS::AST::IfStatement *self) {
  return &self->lparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::IfStatement::lparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement11lparenToken(
    QQmlJS::AST::IfStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->lparenToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::IfStatement::rparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST11IfStatement11rparenToken(
    QQmlJS::AST::IfStatement *self) {
  return &self->rparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::IfStatement::rparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement11rparenToken(
    QQmlJS::AST::IfStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->rparenToken = *value;
}

//  reads the data member SourceLocation QQmlJS::AST::IfStatement::elseToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST11IfStatement9elseToken(
    QQmlJS::AST::IfStatement *self) {
  return &self->elseToken;
}

//  writes the data member SourceLocation QQmlJS::AST::IfStatement::elseToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST11IfStatement9elseToken(
    QQmlJS::AST::IfStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->elseToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::IfStatement, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_IfStatement() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::IfStatement>());
}
