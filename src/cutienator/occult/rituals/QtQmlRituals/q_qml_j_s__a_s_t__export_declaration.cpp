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

//  A QQmlJS::AST::ExportDeclaration that Python can take functions over in. Every QQmlJS::AST::ExportDeclaration
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ExportDeclarationCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ExportDeclarationCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ExportDeclarationCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ExportDeclarationCall10)(const void *, int *);
class CuteQQmlJS_AST_ExportDeclaration : public QQmlJS::AST::ExportDeclaration {
public:
  using QQmlJS::AST::ExportDeclaration::ExportDeclaration;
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

  //  void QQmlJS::AST::ExportDeclaration::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall0 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::ExportDeclaration::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::ExportDeclaration::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall1 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ExportDeclaration::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::ExportDeclaration::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall2 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ExportDeclaration::lastSourceLocation();
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall3 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall4 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall5 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall6 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall6>(taken[6]);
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
      CuteQQmlJS_AST_ExportDeclarationCall7 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall8 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall9 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ExportDeclarationCall10 call = reinterpret_cast<CuteQQmlJS_AST_ExportDeclarationCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::ExportDeclaration::ExportDeclaration(FromClause *fromClause)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExportDeclaration *ritual_ZN6QQmlJS3AST17ExportDeclarationC1EPNS0_10FromClauseE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::FromClause *fromClause) {
  return new (pool) CuteQQmlJS_AST_ExportDeclaration(fromClause);
}

//  QQmlJS::AST::ExportDeclaration::ExportDeclaration(ExportClause
//      *exportClause, FromClause *fromClause)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExportDeclaration *ritual_ZN6QQmlJS3AST17ExportDeclarationC1EPNS0_12ExportClauseEPNS0_10FromClauseE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExportClause *exportClause,
    QQmlJS::AST::FromClause *fromClause) {
  return new (pool) CuteQQmlJS_AST_ExportDeclaration(
      exportClause,
      fromClause);
}

//  QQmlJS::AST::ExportDeclaration::ExportDeclaration(ExportClause
//      *exportClause)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExportDeclaration *ritual_ZN6QQmlJS3AST17ExportDeclarationC1EPNS0_12ExportClauseE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExportClause *exportClause) {
  return new (pool) CuteQQmlJS_AST_ExportDeclaration(exportClause);
}

//  QQmlJS::AST::ExportDeclaration::ExportDeclaration(bool exportDefault,
//      Node *variableStatementOrDeclaration)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExportDeclaration *ritual_ZN6QQmlJS3AST17ExportDeclarationC1EbPNS0_4NodeE(
    QQmlJS::MemoryPool *pool,
    bool exportDefault,
    QQmlJS::AST::Node *variableStatementOrDeclaration) {
  return new (pool) CuteQQmlJS_AST_ExportDeclaration(
      exportDefault,
      variableStatementOrDeclaration);
}

//  bool QQmlJS::AST::ExportDeclaration::exportsAll() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST17ExportDeclaration10exportsAllEv(
    const QQmlJS::AST::ExportDeclaration *self) {
  return self->exportsAll();
}

//  void QQmlJS::AST::ExportDeclaration::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST17ExportDeclaration7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ExportDeclaration *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ExportDeclaration::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST17ExportDeclaration19firstSourceLocationEv(
    const QQmlJS::AST::ExportDeclaration *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ExportDeclaration::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST17ExportDeclaration18lastSourceLocationEv(
    const QQmlJS::AST::ExportDeclaration *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_ExportDeclaration, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_ExportDeclaration(
    QQmlJS::AST::ExportDeclaration *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_ExportDeclaration *>(self)->take(key, call);
}

//  void QQmlJS::AST::ExportDeclaration::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST17ExportDeclaration7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ExportDeclaration *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::ExportDeclaration::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ExportDeclaration::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST17ExportDeclaration19firstSourceLocationEv(
    const QQmlJS::AST::ExportDeclaration *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ExportDeclaration::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ExportDeclaration::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST17ExportDeclaration18lastSourceLocationEv(
    const QQmlJS::AST::ExportDeclaration *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ExportDeclaration::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member SourceLocation
//      QQmlJS::AST::ExportDeclaration::exportToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17ExportDeclaration11exportToken(
    QQmlJS::AST::ExportDeclaration *self) {
  return &self->exportToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ExportDeclaration::exportToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ExportDeclaration11exportToken(
    QQmlJS::AST::ExportDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->exportToken = *value;
}

//  reads the data member ExportClause *
//      QQmlJS::AST::ExportDeclaration::exportClause
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExportClause *ritual_get_6QQmlJS3AST17ExportDeclaration12exportClause(
    QQmlJS::AST::ExportDeclaration *self) {
  return self->exportClause;
}

//  writes the data member ExportClause *
//      QQmlJS::AST::ExportDeclaration::exportClause
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ExportDeclaration12exportClause(
    QQmlJS::AST::ExportDeclaration *self,
    QQmlJS::AST::ExportClause *value) {
  self->exportClause = value;
}

//  reads the data member FromClause *
//      QQmlJS::AST::ExportDeclaration::fromClause
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FromClause *ritual_get_6QQmlJS3AST17ExportDeclaration10fromClause(
    QQmlJS::AST::ExportDeclaration *self) {
  return self->fromClause;
}

//  writes the data member FromClause *
//      QQmlJS::AST::ExportDeclaration::fromClause
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ExportDeclaration10fromClause(
    QQmlJS::AST::ExportDeclaration *self,
    QQmlJS::AST::FromClause *value) {
  self->fromClause = value;
}

//  reads the data member Node *
//      QQmlJS::AST::ExportDeclaration::variableStatementOrDeclaration
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Node *ritual_get_6QQmlJS3AST17ExportDeclaration30variableStatementOrDeclaration(
    QQmlJS::AST::ExportDeclaration *self) {
  return self->variableStatementOrDeclaration;
}

//  writes the data member Node *
//      QQmlJS::AST::ExportDeclaration::variableStatementOrDeclaration
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ExportDeclaration30variableStatementOrDeclaration(
    QQmlJS::AST::ExportDeclaration *self,
    QQmlJS::AST::Node *value) {
  self->variableStatementOrDeclaration = value;
}

//  reads the data member bool QQmlJS::AST::ExportDeclaration::exportDefault
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS3AST17ExportDeclaration13exportDefault(
    QQmlJS::AST::ExportDeclaration *self) {
  return self->exportDefault;
}

//  writes the data member bool QQmlJS::AST::ExportDeclaration::exportDefault
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ExportDeclaration13exportDefault(
    QQmlJS::AST::ExportDeclaration *self,
    bool value) {
  self->exportDefault = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::ExportDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_ExportDeclaration() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::ExportDeclaration>());
}
