//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0, from Qt's
//  source. Kept as it is when the generator runs again.
//  Not written: the constructor, as a node is made in a
//  QQmlJS::MemoryPool (the 'operator new' of Managed takes only that).
//  The class is still abstract, as 'accept0' and the two source
//  locations stay pure, so its Cute class holds only the function
//  the class itself declares.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/private/qqmljsast_p.h>
#include <cstring>

//  A QQmlJS::AST::Statement that Python can take functions over in.
//  Every QQmlJS::AST::Statement Python makes is one. Each function
//  below asks the Python function handed over for it, and runs Qt's own
//  without one.
//  Edited by hand on 2026-11-30: the class below is the generator's
//  of today, which takes over every virtual function the class has,
//  its pure ones included, under the keys the cute class hands over;
//  the one written here before took only the functions the class
//  itself declares and stayed abstract, so no constructor could make
//  one.
typedef void * (*CuteQQmlJS_AST_StatementCall0)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall1)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StatementCall7)(const void *, int *);
typedef void (*CuteQQmlJS_AST_StatementCall8)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_StatementCall9)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_StatementCall10)(const void *, int *);
class CuteQQmlJS_AST_Statement : public QQmlJS::AST::Statement {
public:
  using QQmlJS::AST::Statement::Statement;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node13statementCastEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node14expressionCastEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20binaryExpressionCastEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node19firstSourceLocationEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node18lastSourceLocationEv")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  Statement *QQmlJS::AST::Statement::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall0 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Statement::statementCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall1 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall2 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall3 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::Node::leftHandSideExpressionCast()
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall4 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall5 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall6 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall7 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }

  //  void QQmlJS::AST::Node::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall8 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall8>(taken[8]);
      call(this, visitor, &handled);
      if (handled) return;
    }
  }

  //  SourceLocation QQmlJS::AST::Node::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall9 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall9>(taken[9]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::SourceLocation();
  }

  //  SourceLocation QQmlJS::AST::Node::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_StatementCall10 call = reinterpret_cast<CuteQQmlJS_AST_StatementCall10>(taken[10]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::SourceLocation();
  }
};

//  Statement *QQmlJS::AST::Statement::statementCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_ZN6QQmlJS3AST9Statement13statementCastEv(
    QQmlJS::AST::Statement *self) {
  return self->statementCast();
}

//  a Python function taken by a CuteQQmlJS_AST_Statement, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_Statement(
    QQmlJS::AST::Statement *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_Statement *>(self)->take(key, call);
}

//  Statement *QQmlJS::AST::Statement::statementCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_own_ZN6QQmlJS3AST9Statement13statementCastEv(
    QQmlJS::AST::Statement *self) {
  return self->QQmlJS::AST::Statement::statementCast();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  QQmlJS::AST::Statement::Statement()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_ZN6QQmlJS3AST9StatementC1Ev(
    QQmlJS::MemoryPool *pool) {
  return new (pool) CuteQQmlJS_AST_Statement();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::Statement, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_Statement() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::Statement>());
}
