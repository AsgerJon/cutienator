//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQmlJS::AST::BreakStatement that Python can take functions over in. Every QQmlJS::AST::BreakStatement
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_BreakStatementCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_BreakStatementCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_BreakStatementCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_BreakStatementCall10)(const void *, int *);
class CuteQQmlJS_AST_BreakStatement : public QQmlJS::AST::BreakStatement {
public:
  using QQmlJS::AST::BreakStatement::BreakStatement;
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

  //  void QQmlJS::AST::BreakStatement::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall0 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::BreakStatement::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::BreakStatement::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall1 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::BreakStatement::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::BreakStatement::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall2 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::BreakStatement::lastSourceLocation();
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall3 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall4 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall5 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall6 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall6>(taken[6]);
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
      CuteQQmlJS_AST_BreakStatementCall7 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall8 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall9 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_BreakStatementCall10 call = reinterpret_cast<CuteQQmlJS_AST_BreakStatementCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::BreakStatement::BreakStatement(QStringView l)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BreakStatement *ritual_ZN6QQmlJS3AST14BreakStatementC1E11QStringView(
    QQmlJS::MemoryPool *pool,
    const QString *l) {
  return new (pool) CuteQQmlJS_AST_BreakStatement(QStringView(*l));
}

//  void QQmlJS::AST::BreakStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST14BreakStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::BreakStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::BreakStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14BreakStatement19firstSourceLocationEv(
    const QQmlJS::AST::BreakStatement *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::BreakStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14BreakStatement18lastSourceLocationEv(
    const QQmlJS::AST::BreakStatement *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_BreakStatement, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_BreakStatement(
    QQmlJS::AST::BreakStatement *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_BreakStatement *>(self)->take(key, call);
}

//  void QQmlJS::AST::BreakStatement::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST14BreakStatement7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::BreakStatement *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::BreakStatement::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::BreakStatement::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST14BreakStatement19firstSourceLocationEv(
    const QQmlJS::AST::BreakStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::BreakStatement::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::BreakStatement::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST14BreakStatement18lastSourceLocationEv(
    const QQmlJS::AST::BreakStatement *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::BreakStatement::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringView QQmlJS::AST::BreakStatement::label
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST14BreakStatement5label(
    QQmlJS::AST::BreakStatement *self) {
  return new QString(self->label.toString());
}

//  writes the data member QStringView QQmlJS::AST::BreakStatement::label
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14BreakStatement5label(
    QQmlJS::AST::BreakStatement *self,
    const QString *value) {
  self->label = QStringView(*value);
}

//  reads the data member SourceLocation
//      QQmlJS::AST::BreakStatement::breakToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14BreakStatement10breakToken(
    QQmlJS::AST::BreakStatement *self) {
  return &self->breakToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::BreakStatement::breakToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14BreakStatement10breakToken(
    QQmlJS::AST::BreakStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->breakToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::BreakStatement::identifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14BreakStatement15identifierToken(
    QQmlJS::AST::BreakStatement *self) {
  return &self->identifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::BreakStatement::identifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14BreakStatement15identifierToken(
    QQmlJS::AST::BreakStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->identifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::BreakStatement::semicolonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14BreakStatement14semicolonToken(
    QQmlJS::AST::BreakStatement *self) {
  return &self->semicolonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::BreakStatement::semicolonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14BreakStatement14semicolonToken(
    QQmlJS::AST::BreakStatement *self,
    const QQmlJS::SourceLocation *value) {
  self->semicolonToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::BreakStatement, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_BreakStatement() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::BreakStatement>());
}
