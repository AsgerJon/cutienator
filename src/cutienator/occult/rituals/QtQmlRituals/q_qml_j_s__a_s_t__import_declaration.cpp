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

//  A QQmlJS::AST::ImportDeclaration that Python can take functions over in. Every QQmlJS::AST::ImportDeclaration
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ImportDeclarationCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ImportDeclarationCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ImportDeclarationCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ImportDeclarationCall10)(const void *, int *);
class CuteQQmlJS_AST_ImportDeclaration : public QQmlJS::AST::ImportDeclaration {
public:
  using QQmlJS::AST::ImportDeclaration::ImportDeclaration;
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

  //  void QQmlJS::AST::ImportDeclaration::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall0 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::ImportDeclaration::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::ImportDeclaration::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall1 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ImportDeclaration::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::ImportDeclaration::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall2 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ImportDeclaration::lastSourceLocation();
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall3 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall4 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall5 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall6 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall6>(taken[6]);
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
      CuteQQmlJS_AST_ImportDeclarationCall7 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall8 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall9 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ImportDeclarationCall10 call = reinterpret_cast<CuteQQmlJS_AST_ImportDeclarationCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::ImportDeclaration::ImportDeclaration(ImportClause
//      *importClause, FromClause *fromClause)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ImportDeclaration *ritual_ZN6QQmlJS3AST17ImportDeclarationC1EPNS0_12ImportClauseEPNS0_10FromClauseE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ImportClause *importClause,
    QQmlJS::AST::FromClause *fromClause) {
  return new (pool) CuteQQmlJS_AST_ImportDeclaration(
      importClause,
      fromClause);
}

//  QQmlJS::AST::ImportDeclaration::ImportDeclaration(QStringView
//      moduleSpecifier)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ImportDeclaration *ritual_ZN6QQmlJS3AST17ImportDeclarationC1E11QStringView(
    QQmlJS::MemoryPool *pool,
    const QString *moduleSpecifier) {
  return new (pool) CuteQQmlJS_AST_ImportDeclaration(
      QStringView(*moduleSpecifier));
}

//  void QQmlJS::AST::ImportDeclaration::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST17ImportDeclaration7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ImportDeclaration *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ImportDeclaration::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST17ImportDeclaration19firstSourceLocationEv(
    const QQmlJS::AST::ImportDeclaration *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ImportDeclaration::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST17ImportDeclaration18lastSourceLocationEv(
    const QQmlJS::AST::ImportDeclaration *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_ImportDeclaration, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_ImportDeclaration(
    QQmlJS::AST::ImportDeclaration *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_ImportDeclaration *>(self)->take(key, call);
}

//  void QQmlJS::AST::ImportDeclaration::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST17ImportDeclaration7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ImportDeclaration *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::ImportDeclaration::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ImportDeclaration::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST17ImportDeclaration19firstSourceLocationEv(
    const QQmlJS::AST::ImportDeclaration *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ImportDeclaration::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ImportDeclaration::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST17ImportDeclaration18lastSourceLocationEv(
    const QQmlJS::AST::ImportDeclaration *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ImportDeclaration::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member SourceLocation
//      QQmlJS::AST::ImportDeclaration::importToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17ImportDeclaration11importToken(
    QQmlJS::AST::ImportDeclaration *self) {
  return &self->importToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ImportDeclaration::importToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ImportDeclaration11importToken(
    QQmlJS::AST::ImportDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->importToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ImportDeclaration::moduleSpecifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17ImportDeclaration20moduleSpecifierToken(
    QQmlJS::AST::ImportDeclaration *self) {
  return &self->moduleSpecifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ImportDeclaration::moduleSpecifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ImportDeclaration20moduleSpecifierToken(
    QQmlJS::AST::ImportDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->moduleSpecifierToken = *value;
}

//  reads the data member QStringView
//      QQmlJS::AST::ImportDeclaration::moduleSpecifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST17ImportDeclaration15moduleSpecifier(
    QQmlJS::AST::ImportDeclaration *self) {
  return new QString(self->moduleSpecifier.toString());
}

//  writes the data member QStringView
//      QQmlJS::AST::ImportDeclaration::moduleSpecifier
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ImportDeclaration15moduleSpecifier(
    QQmlJS::AST::ImportDeclaration *self,
    const QString *value) {
  self->moduleSpecifier = QStringView(*value);
}

//  reads the data member ImportClause *
//      QQmlJS::AST::ImportDeclaration::importClause
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ImportClause *ritual_get_6QQmlJS3AST17ImportDeclaration12importClause(
    QQmlJS::AST::ImportDeclaration *self) {
  return self->importClause;
}

//  writes the data member ImportClause *
//      QQmlJS::AST::ImportDeclaration::importClause
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ImportDeclaration12importClause(
    QQmlJS::AST::ImportDeclaration *self,
    QQmlJS::AST::ImportClause *value) {
  self->importClause = value;
}

//  reads the data member FromClause *
//      QQmlJS::AST::ImportDeclaration::fromClause
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FromClause *ritual_get_6QQmlJS3AST17ImportDeclaration10fromClause(
    QQmlJS::AST::ImportDeclaration *self) {
  return self->fromClause;
}

//  writes the data member FromClause *
//      QQmlJS::AST::ImportDeclaration::fromClause
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17ImportDeclaration10fromClause(
    QQmlJS::AST::ImportDeclaration *self,
    QQmlJS::AST::FromClause *value) {
  self->fromClause = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::ImportDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_ImportDeclaration() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::ImportDeclaration>());
}
