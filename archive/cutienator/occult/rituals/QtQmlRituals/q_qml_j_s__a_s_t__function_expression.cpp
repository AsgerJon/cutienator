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

//  A QQmlJS::AST::FunctionExpression that Python can take functions over in. Every QQmlJS::AST::FunctionExpression
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_FunctionExpressionCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_FunctionExpressionCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_FunctionExpressionCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FunctionExpressionCall10)(const void *, int *);
class CuteQQmlJS_AST_FunctionExpression : public QQmlJS::AST::FunctionExpression {
public:
  using QQmlJS::AST::FunctionExpression::FunctionExpression;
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node13statementCastEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  void QQmlJS::AST::FunctionExpression::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall0 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::FunctionExpression::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::FunctionExpression::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall1 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::FunctionExpression::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::FunctionExpression::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall2 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::FunctionExpression::lastSourceLocation();
  }

  //  FunctionExpression
  //      *QQmlJS::AST::FunctionExpression::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall3 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::FunctionExpression::asFunctionDefinition();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall4 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall5 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall6 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall7 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::Node::leftHandSideExpressionCast()
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall8 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall9 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_FunctionExpressionCall10 call = reinterpret_cast<CuteQQmlJS_AST_FunctionExpressionCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::FunctionExpression::FunctionExpression(QStringView n,
//      FormalParameterList *f, StatementList *b, TypeAnnotation
//      *typeAnnotation)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FunctionExpression *ritual_ZN6QQmlJS3AST18FunctionExpressionC1E11QStringViewPNS0_19FormalParameterListEPNS0_13StatementListEPNS0_14TypeAnnotationE(
    QQmlJS::MemoryPool *pool,
    const QString *n,
    QQmlJS::AST::FormalParameterList *f,
    QQmlJS::AST::StatementList *b,
    QQmlJS::AST::TypeAnnotation *typeAnnotation) {
  return new (pool) CuteQQmlJS_AST_FunctionExpression(
      QStringView(*n),
      f,
      b,
      typeAnnotation);
}

//  void QQmlJS::AST::FunctionExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST18FunctionExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::FunctionExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::FunctionExpression::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST18FunctionExpression19firstSourceLocationEv(
    const QQmlJS::AST::FunctionExpression *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::FunctionExpression::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST18FunctionExpression18lastSourceLocationEv(
    const QQmlJS::AST::FunctionExpression *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  FunctionExpression
//      *QQmlJS::AST::FunctionExpression::asFunctionDefinition()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FunctionExpression *ritual_ZN6QQmlJS3AST18FunctionExpression20asFunctionDefinitionEv(
    QQmlJS::AST::FunctionExpression *self) {
  return self->asFunctionDefinition();
}

//  a Python function taken by a CuteQQmlJS_AST_FunctionExpression, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_FunctionExpression(
    QQmlJS::AST::FunctionExpression *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_FunctionExpression *>(self)->take(key, call);
}

//  void QQmlJS::AST::FunctionExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST18FunctionExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::FunctionExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::FunctionExpression::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::FunctionExpression::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST18FunctionExpression19firstSourceLocationEv(
    const QQmlJS::AST::FunctionExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::FunctionExpression::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::FunctionExpression::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST18FunctionExpression18lastSourceLocationEv(
    const QQmlJS::AST::FunctionExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::FunctionExpression::lastSourceLocation());
}

//  FunctionExpression
//      *QQmlJS::AST::FunctionExpression::asFunctionDefinition()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FunctionExpression *ritual_own_ZN6QQmlJS3AST18FunctionExpression20asFunctionDefinitionEv(
    QQmlJS::AST::FunctionExpression *self) {
  return self->QQmlJS::AST::FunctionExpression::asFunctionDefinition();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringView QQmlJS::AST::FunctionExpression::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST18FunctionExpression4name(
    QQmlJS::AST::FunctionExpression *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView QQmlJS::AST::FunctionExpression::name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression4name(
    QQmlJS::AST::FunctionExpression *self,
    const QString *value) {
  self->name = QStringView(*value);
}

//  reads the data member bool
//      QQmlJS::AST::FunctionExpression::isArrowFunction
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS3AST18FunctionExpression15isArrowFunction(
    QQmlJS::AST::FunctionExpression *self) {
  return self->isArrowFunction;
}

//  writes the data member bool
//      QQmlJS::AST::FunctionExpression::isArrowFunction
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression15isArrowFunction(
    QQmlJS::AST::FunctionExpression *self,
    bool value) {
  self->isArrowFunction = value;
}

//  reads the data member bool QQmlJS::AST::FunctionExpression::isGenerator
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS3AST18FunctionExpression11isGenerator(
    QQmlJS::AST::FunctionExpression *self) {
  return self->isGenerator;
}

//  writes the data member bool QQmlJS::AST::FunctionExpression::isGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression11isGenerator(
    QQmlJS::AST::FunctionExpression *self,
    bool value) {
  self->isGenerator = value;
}

//  reads the data member FormalParameterList *
//      QQmlJS::AST::FunctionExpression::formals
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FormalParameterList *ritual_get_6QQmlJS3AST18FunctionExpression7formals(
    QQmlJS::AST::FunctionExpression *self) {
  return self->formals;
}

//  writes the data member FormalParameterList *
//      QQmlJS::AST::FunctionExpression::formals
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression7formals(
    QQmlJS::AST::FunctionExpression *self,
    QQmlJS::AST::FormalParameterList *value) {
  self->formals = value;
}

//  reads the data member StatementList *
//      QQmlJS::AST::FunctionExpression::body
extern "C" Q_DECL_EXPORT
QQmlJS::AST::StatementList *ritual_get_6QQmlJS3AST18FunctionExpression4body(
    QQmlJS::AST::FunctionExpression *self) {
  return self->body;
}

//  writes the data member StatementList *
//      QQmlJS::AST::FunctionExpression::body
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression4body(
    QQmlJS::AST::FunctionExpression *self,
    QQmlJS::AST::StatementList *value) {
  self->body = value;
}

//  reads the data member TypeAnnotation *
//      QQmlJS::AST::FunctionExpression::typeAnnotation
extern "C" Q_DECL_EXPORT
QQmlJS::AST::TypeAnnotation *ritual_get_6QQmlJS3AST18FunctionExpression14typeAnnotation(
    QQmlJS::AST::FunctionExpression *self) {
  return self->typeAnnotation;
}

//  writes the data member TypeAnnotation *
//      QQmlJS::AST::FunctionExpression::typeAnnotation
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression14typeAnnotation(
    QQmlJS::AST::FunctionExpression *self,
    QQmlJS::AST::TypeAnnotation *value) {
  self->typeAnnotation = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::functionToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression13functionToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->functionToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::functionToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression13functionToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->functionToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::starToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression9starToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->starToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::starToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression9starToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->starToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::identifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression15identifierToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->identifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::identifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression15identifierToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->identifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::lparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression11lparenToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->lparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::lparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression11lparenToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->lparenToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::rparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression11rparenToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->rparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::rparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression11rparenToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->rparenToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::lbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression11lbraceToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->lbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::lbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression11lbraceToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->lbraceToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::rbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18FunctionExpression11rbraceToken(
    QQmlJS::AST::FunctionExpression *self) {
  return &self->rbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FunctionExpression::rbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18FunctionExpression11rbraceToken(
    QQmlJS::AST::FunctionExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->rbraceToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::FunctionExpression, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_FunctionExpression() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::FunctionExpression>());
}
