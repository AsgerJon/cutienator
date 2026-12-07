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

//  A QQmlJS::AST::CommaExpression that Python can take functions over in. Every QQmlJS::AST::CommaExpression
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_CommaExpressionCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_CommaExpressionCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_CommaExpressionCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_CommaExpressionCall10)(const void *, int *);
class CuteQQmlJS_AST_CommaExpression : public QQmlJS::AST::CommaExpression {
public:
  using QQmlJS::AST::CommaExpression::CommaExpression;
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

  //  void QQmlJS::AST::CommaExpression::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall0 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::CommaExpression::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::CommaExpression::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall1 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::CommaExpression::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::CommaExpression::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall2 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::CommaExpression::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall3 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall4 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall5 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall6 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall6>(taken[6]);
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
      CuteQQmlJS_AST_CommaExpressionCall7 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall8 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall9 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_CommaExpressionCall10 call = reinterpret_cast<CuteQQmlJS_AST_CommaExpressionCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::CommaExpression::CommaExpression(ExpressionNode *l,
//      ExpressionNode *r)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::CommaExpression *ritual_ZN6QQmlJS3AST15CommaExpressionC1EPNS0_14ExpressionNodeES3_(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::ExpressionNode *l,
    QQmlJS::AST::ExpressionNode *r) {
  return new (pool) CuteQQmlJS_AST_CommaExpression(l, r);
}

//  void QQmlJS::AST::CommaExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST15CommaExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::CommaExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::CommaExpression::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15CommaExpression19firstSourceLocationEv(
    const QQmlJS::AST::CommaExpression *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::CommaExpression::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15CommaExpression18lastSourceLocationEv(
    const QQmlJS::AST::CommaExpression *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_CommaExpression, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_CommaExpression(
    QQmlJS::AST::CommaExpression *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_CommaExpression *>(self)->take(key, call);
}

//  void QQmlJS::AST::CommaExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST15CommaExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::CommaExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::CommaExpression::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::CommaExpression::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15CommaExpression19firstSourceLocationEv(
    const QQmlJS::AST::CommaExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::CommaExpression::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::CommaExpression::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15CommaExpression18lastSourceLocationEv(
    const QQmlJS::AST::CommaExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::CommaExpression::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ExpressionNode * QQmlJS::AST::CommaExpression::left
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST15CommaExpression4left(
    QQmlJS::AST::CommaExpression *self) {
  return self->left;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::CommaExpression::left
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15CommaExpression4left(
    QQmlJS::AST::CommaExpression *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->left = value;
}

//  reads the data member ExpressionNode *
//      QQmlJS::AST::CommaExpression::right
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST15CommaExpression5right(
    QQmlJS::AST::CommaExpression *self) {
  return self->right;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::CommaExpression::right
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15CommaExpression5right(
    QQmlJS::AST::CommaExpression *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->right = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::CommaExpression::commaToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15CommaExpression10commaToken(
    QQmlJS::AST::CommaExpression *self) {
  return &self->commaToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::CommaExpression::commaToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15CommaExpression10commaToken(
    QQmlJS::AST::CommaExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->commaToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::CommaExpression, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_CommaExpression() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::CommaExpression>());
}
