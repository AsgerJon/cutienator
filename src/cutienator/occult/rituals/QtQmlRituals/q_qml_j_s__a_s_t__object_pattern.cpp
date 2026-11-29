//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmljsast_p.h>
#include <QtQml/6.12.0/QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQmlJS::AST::ObjectPattern that Python can take functions over in. Every QQmlJS::AST::ObjectPattern
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ObjectPatternCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ObjectPatternCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ObjectPatternCall2)(const void *, int *);
typedef bool (*CuteQQmlJS_AST_ObjectPatternCall3)(const void *, QQmlJS::SourceLocation *, QString *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall10)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ObjectPatternCall11)(const void *, int *);
class CuteQQmlJS_AST_ObjectPattern : public QQmlJS::AST::ObjectPattern {
public:
  using QQmlJS::AST::ObjectPattern::ObjectPattern;
  void *taken[12] = {};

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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST7Pattern33convertLiteralToAssignmentPatternEPNS_14SourceLocationEP7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node14expressionCastEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20binaryExpressionCastEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node13statementCastEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[11] = call;
      return true;
    }
    return false;
  }

  //  void QQmlJS::AST::ObjectPattern::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall0 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::ObjectPattern::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::ObjectPattern::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall1 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ObjectPattern::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::ObjectPattern::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall2 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ObjectPattern::lastSourceLocation();
  }

  //  bool QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(So
  //      urceLocation *errorLocation, QString *errorMessage)
  bool convertLiteralToAssignmentPattern(
      QQmlJS::SourceLocation *errorLocation,
      QString *errorMessage) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall3 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall3>(taken[3]);
      bool given = call(this, errorLocation, errorMessage, &handled);
      if (handled) return given;
    }
    return QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(errorLocation, errorMessage);
  }

  //  Pattern *QQmlJS::AST::Pattern::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall4 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Pattern::patternCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast(
  //      )
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall5 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall6 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall7 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall8 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall9 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall10 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[11]) {
      int handled = 0;
      CuteQQmlJS_AST_ObjectPatternCall11 call = reinterpret_cast<CuteQQmlJS_AST_ObjectPatternCall11>(taken[11]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::ObjectPattern::ObjectPattern()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ObjectPattern *ritual_ZN6QQmlJS3AST13ObjectPatternC1Ev(
    QQmlJS::MemoryPool *pool) {
  return new (pool) CuteQQmlJS_AST_ObjectPattern();
}

//  QQmlJS::AST::ObjectPattern::ObjectPattern(PatternPropertyList *plist)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ObjectPattern *ritual_ZN6QQmlJS3AST13ObjectPatternC1EPNS0_19PatternPropertyListE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::PatternPropertyList *plist) {
  return new (pool) CuteQQmlJS_AST_ObjectPattern(plist);
}

//  void QQmlJS::AST::ObjectPattern::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST13ObjectPattern7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ObjectPattern *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ObjectPattern::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST13ObjectPattern19firstSourceLocationEv(
    const QQmlJS::AST::ObjectPattern *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ObjectPattern::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST13ObjectPattern18lastSourceLocationEv(
    const QQmlJS::AST::ObjectPattern *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  bool QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(Source
//      Location *errorLocation, QString *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJS3AST13ObjectPattern33convertLiteralToAssignmentPatternEPNS_14SourceLocationEP7QString(
    QQmlJS::AST::ObjectPattern *self,
    QQmlJS::SourceLocation *errorLocation,
    QString *errorMessage) {
  return self->convertLiteralToAssignmentPattern(
      errorLocation,
      errorMessage);
}

//  a Python function taken by a CuteQQmlJS_AST_ObjectPattern, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_ObjectPattern(
    QQmlJS::AST::ObjectPattern *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_ObjectPattern *>(self)->take(key, call);
}

//  void QQmlJS::AST::ObjectPattern::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST13ObjectPattern7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ObjectPattern *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::ObjectPattern::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ObjectPattern::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST13ObjectPattern19firstSourceLocationEv(
    const QQmlJS::AST::ObjectPattern *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ObjectPattern::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ObjectPattern::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST13ObjectPattern18lastSourceLocationEv(
    const QQmlJS::AST::ObjectPattern *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ObjectPattern::lastSourceLocation());
}

//  bool QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(Source
//      Location *errorLocation, QString *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN6QQmlJS3AST13ObjectPattern33convertLiteralToAssignmentPatternEPNS_14SourceLocationEP7QString(
    QQmlJS::AST::ObjectPattern *self,
    QQmlJS::SourceLocation *errorLocation,
    QString *errorMessage) {
  return self->QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(
      errorLocation,
      errorMessage);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member PatternPropertyList *
//      QQmlJS::AST::ObjectPattern::properties
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternPropertyList *ritual_get_6QQmlJS3AST13ObjectPattern10properties(
    QQmlJS::AST::ObjectPattern *self) {
  return self->properties;
}

//  writes the data member PatternPropertyList *
//      QQmlJS::AST::ObjectPattern::properties
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST13ObjectPattern10properties(
    QQmlJS::AST::ObjectPattern *self,
    QQmlJS::AST::PatternPropertyList *value) {
  self->properties = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ObjectPattern::lbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST13ObjectPattern11lbraceToken(
    QQmlJS::AST::ObjectPattern *self) {
  return &self->lbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ObjectPattern::lbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST13ObjectPattern11lbraceToken(
    QQmlJS::AST::ObjectPattern *self,
    const QQmlJS::SourceLocation *value) {
  self->lbraceToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ObjectPattern::rbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST13ObjectPattern11rbraceToken(
    QQmlJS::AST::ObjectPattern *self) {
  return &self->rbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ObjectPattern::rbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST13ObjectPattern11rbraceToken(
    QQmlJS::AST::ObjectPattern *self,
    const QQmlJS::SourceLocation *value) {
  self->rbraceToken = *value;
}
