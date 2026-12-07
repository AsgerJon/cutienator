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

//  A QQmlJS::AST::SwitchStatement that Python can take functions over in. Every QQmlJS::AST::SwitchStatement
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_SwitchStatementCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_SwitchStatementCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_SwitchStatementCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_SwitchStatementCall10)(const void *, int *);
class CuteQQmlJS_AST_SwitchStatement : public QQmlJS::AST::SwitchStatement {
public:
  using QQmlJS::AST::SwitchStatement::SwitchStatement;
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

  //  void QQmlJS::AST::SwitchStatement::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall0 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::SwitchStatement::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::SwitchStatement::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall1 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::SwitchStatement::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::SwitchStatement::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall2 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::SwitchStatement::lastSourceLocation();
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall3 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall4 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall5 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall6 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall6>(taken[6]);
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
      CuteQQmlJS_AST_SwitchStatementCall7 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall8 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall9 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_SwitchStatementCall10 call = reinterpret_cast<CuteQQmlJS_AST_SwitchStatementCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::SwitchStatement::SwitchStatement(ExpressionNode *e,
//      CaseBlock *b)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::SwitchStatement *ritual_ZN6QQmlJS3AST15SwitchStatementC1EPNS0_14ExpressionNodeEPNS0_9CaseBlockE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExpressionNode *e,
    QQmlJS::AST::CaseBlock *b) {
  return new (pool) CuteQQmlJS_AST_SwitchStatement(e, b);
}

//  void QQmlJS::AST::SwitchStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST15SwitchStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::SwitchStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::SwitchStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15SwitchStatement19firstSourceLocationEv(
    const QQmlJS::AST::SwitchStatement *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::SwitchStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15SwitchStatement18lastSourceLocationEv(
    const QQmlJS::AST::SwitchStatement *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_SwitchStatement, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_SwitchStatement(
    QQmlJS::AST::SwitchStatement *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_SwitchStatement *>(self)->take(key, call);
}

//  void QQmlJS::AST::SwitchStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST15SwitchStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::SwitchStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::SwitchStatement::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::SwitchStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15SwitchStatement19firstSourceLocationEv(
    const QQmlJS::AST::SwitchStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::SwitchStatement::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::SwitchStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15SwitchStatement18lastSourceLocationEv(
    const QQmlJS::AST::SwitchStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::SwitchStatement::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ExpressionNode *
//      QQmlJS::AST::SwitchStatement::expression
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST15SwitchStatement10expression(
    QQmlJS::AST::SwitchStatement *self) {
  return self->expression;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::SwitchStatement::expression
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15SwitchStatement10expression(
    QQmlJS::AST::SwitchStatement *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->expression = value;
}

//  reads the data member CaseBlock * QQmlJS::AST::SwitchStatement::block
extern "C" Q_DECL_EXPORT
QQmlJS::AST::CaseBlock *ritual_get_6QQmlJS3AST15SwitchStatement5block(
    QQmlJS::AST::SwitchStatement *self) {
  return self->block;
}

//  writes the data member CaseBlock * QQmlJS::AST::SwitchStatement::block
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15SwitchStatement5block(
    QQmlJS::AST::SwitchStatement *self,
    QQmlJS::AST::CaseBlock *value) {
  self->block = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::SwitchStatement::switchToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15SwitchStatement11switchToken(
    QQmlJS::AST::SwitchStatement *self) {
  return &self->switchToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::SwitchStatement::switchToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15SwitchStatement11switchToken(
    QQmlJS::AST::SwitchStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->switchToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::SwitchStatement::lparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15SwitchStatement11lparenToken(
    QQmlJS::AST::SwitchStatement *self) {
  return &self->lparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::SwitchStatement::lparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15SwitchStatement11lparenToken(
    QQmlJS::AST::SwitchStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->lparenToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::SwitchStatement::rparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15SwitchStatement11rparenToken(
    QQmlJS::AST::SwitchStatement *self) {
  return &self->rparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::SwitchStatement::rparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15SwitchStatement11rparenToken(
    QQmlJS::AST::SwitchStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->rparenToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::SwitchStatement, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_SwitchStatement() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::SwitchStatement>());
}
