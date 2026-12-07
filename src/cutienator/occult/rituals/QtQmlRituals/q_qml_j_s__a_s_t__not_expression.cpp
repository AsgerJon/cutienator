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

//  A QQmlJS::AST::NotExpression that Python can take functions over in. Every QQmlJS::AST::NotExpression
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_NotExpressionCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_NotExpressionCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_NotExpressionCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_NotExpressionCall10)(const void *, int *);
class CuteQQmlJS_AST_NotExpression : public QQmlJS::AST::NotExpression {
public:
  using QQmlJS::AST::NotExpression::NotExpression;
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

  //  void QQmlJS::AST::NotExpression::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall0 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::NotExpression::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::NotExpression::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall1 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::NotExpression::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::NotExpression::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall2 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::NotExpression::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall3 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall4 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall5 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall6 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall6>(taken[6]);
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
      CuteQQmlJS_AST_NotExpressionCall7 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall8 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall9 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_NotExpressionCall10 call = reinterpret_cast<CuteQQmlJS_AST_NotExpressionCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::NotExpression::NotExpression(ExpressionNode *e)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::NotExpression *ritual_ZN6QQmlJS3AST13NotExpressionC1EPNS0_14ExpressionNodeE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExpressionNode *e) {
  return new (pool) CuteQQmlJS_AST_NotExpression(e);
}

//  void QQmlJS::AST::NotExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST13NotExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::NotExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::NotExpression::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST13NotExpression19firstSourceLocationEv(
    const QQmlJS::AST::NotExpression *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::NotExpression::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST13NotExpression18lastSourceLocationEv(
    const QQmlJS::AST::NotExpression *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_NotExpression, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_NotExpression(
    QQmlJS::AST::NotExpression *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_NotExpression *>(self)->take(key, call);
}

//  void QQmlJS::AST::NotExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST13NotExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::NotExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::NotExpression::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::NotExpression::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST13NotExpression19firstSourceLocationEv(
    const QQmlJS::AST::NotExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::NotExpression::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::NotExpression::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST13NotExpression18lastSourceLocationEv(
    const QQmlJS::AST::NotExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::NotExpression::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ExpressionNode *
//      QQmlJS::AST::NotExpression::expression
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST13NotExpression10expression(
    QQmlJS::AST::NotExpression *self) {
  return self->expression;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::NotExpression::expression
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST13NotExpression10expression(
    QQmlJS::AST::NotExpression *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->expression = value;
}

//  reads the data member SourceLocation QQmlJS::AST::NotExpression::notToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST13NotExpression8notToken(
    QQmlJS::AST::NotExpression *self) {
  return &self->notToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::NotExpression::notToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST13NotExpression8notToken(
    QQmlJS::AST::NotExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->notToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::NotExpression, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_NotExpression() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::NotExpression>());
}
