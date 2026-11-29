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

//  A QQmlJS::AST::Elision that Python can take functions over in. Every QQmlJS::AST::Elision
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ElisionCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ElisionCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ElisionCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ElisionCall10)(const void *, int *);
class CuteQQmlJS_AST_Elision : public QQmlJS::AST::Elision {
public:
  using QQmlJS::AST::Elision::Elision;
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

  //  void QQmlJS::AST::Elision::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall0 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::Elision::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::Elision::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall1 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::Elision::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::Elision::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall2 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::Elision::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall3 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall4 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall5 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall6 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall6>(taken[6]);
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
      CuteQQmlJS_AST_ElisionCall7 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall8 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall9 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ElisionCall10 call = reinterpret_cast<CuteQQmlJS_AST_ElisionCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::Elision::Elision()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Elision *ritual_ZN6QQmlJS3AST7ElisionC1Ev(
    QQmlJS::MemoryPool *pool) {
  return new (pool) CuteQQmlJS_AST_Elision();
}

//  QQmlJS::AST::Elision::Elision(Elision *previous)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Elision *ritual_ZN6QQmlJS3AST7ElisionC1EPS1_(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::Elision *previous) {
  return new (pool) CuteQQmlJS_AST_Elision(previous);
}

//  void QQmlJS::AST::Elision::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST7Elision7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::Elision *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::Elision::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST7Elision19firstSourceLocationEv(
    const QQmlJS::AST::Elision *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::Elision::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST7Elision18lastSourceLocationEv(
    const QQmlJS::AST::Elision *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  Elision *QQmlJS::AST::Elision::finish()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Elision *ritual_ZN6QQmlJS3AST7Elision6finishEv(
    QQmlJS::AST::Elision *self) {
  return self->finish();
}

//  a Python function taken by a CuteQQmlJS_AST_Elision, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_Elision(
    QQmlJS::AST::Elision *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_Elision *>(self)->take(key, call);
}

//  void QQmlJS::AST::Elision::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST7Elision7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::Elision *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::Elision::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::Elision::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST7Elision19firstSourceLocationEv(
    const QQmlJS::AST::Elision *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::Elision::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::Elision::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST7Elision18lastSourceLocationEv(
    const QQmlJS::AST::Elision *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::Elision::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Elision * QQmlJS::AST::Elision::next
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Elision *ritual_get_6QQmlJS3AST7Elision4next(
    QQmlJS::AST::Elision *self) {
  return self->next;
}

//  writes the data member Elision * QQmlJS::AST::Elision::next
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST7Elision4next(
    QQmlJS::AST::Elision *self,
    QQmlJS::AST::Elision *value) {
  self->next = value;
}

//  reads the data member SourceLocation QQmlJS::AST::Elision::commaToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST7Elision10commaToken(
    QQmlJS::AST::Elision *self) {
  return &self->commaToken;
}

//  writes the data member SourceLocation QQmlJS::AST::Elision::commaToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST7Elision10commaToken(
    QQmlJS::AST::Elision *self,
    const QQmlJS::SourceLocation *value) {
  self->commaToken = *value;
}
