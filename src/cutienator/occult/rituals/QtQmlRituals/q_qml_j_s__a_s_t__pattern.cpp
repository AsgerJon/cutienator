//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0, from Qt's
//  source. Kept as it is when the generator runs again.
//  Not written: the constructor, as a node is made in a
//  QQmlJS::MemoryPool (the 'operator new' of Managed takes only that).
//  'convertLiteralToAssignmentPattern' is pure here, so it has no 'own'
//  ritual, and its Cute function answers false when Python has taken
//  nothing over for it.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QQmlJS::AST::Pattern that Python can take functions over in. Every
//  QQmlJS::AST::Pattern Python makes is one. Each function below asks
//  the Python function handed over for it, and runs Qt's own without
//  one.
//  Edited by hand on 2026-11-30: the class below is the generator's
//  of today, which takes over every virtual function the class has,
//  its pure ones included, under the keys the cute class hands over;
//  the one written here before took only the functions the class
//  itself declares and stayed abstract, so no constructor could make
//  one.
typedef void * (*CuteQQmlJS_AST_PatternCall0)(const void *, int *);
typedef bool (*CuteQQmlJS_AST_PatternCall1)(const void *, QQmlJS::SourceLocation *, QString *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternCall8)(const void *, int *);
typedef void (*CuteQQmlJS_AST_PatternCall9)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_PatternCall10)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_PatternCall11)(const void *, int *);
class CuteQQmlJS_AST_Pattern : public QQmlJS::AST::Pattern {
public:
  using QQmlJS::AST::Pattern::Pattern;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST7Pattern33convertLiteralToAssignmentPatternEPNS_14SourceLocationEP7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node19firstSourceLocationEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node18lastSourceLocationEv")) {
      taken[11] = call;
      return true;
    }
    return false;
  }

  //  Pattern *QQmlJS::AST::Pattern::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall0 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Pattern::patternCast();
  }

  //  bool QQmlJS::AST::Pattern::convertLiteralToAssignmentPattern(SourceLo
  //      cation *errorLocation, QString *errorMessage)
  bool convertLiteralToAssignmentPattern(
      QQmlJS::SourceLocation *errorLocation,
      QString *errorMessage) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall1 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall1>(taken[1]);
      bool given = call(this, errorLocation, errorMessage, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast(
  //      )
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall2 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall3 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall4 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall5 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall6 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall7 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall8 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }

  //  void QQmlJS::AST::Node::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall9 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall9>(taken[9]);
      call(this, visitor, &handled);
      if (handled) return;
    }
  }

  //  SourceLocation QQmlJS::AST::Node::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall10 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall10>(taken[10]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::SourceLocation();
  }

  //  SourceLocation QQmlJS::AST::Node::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternCall11 call = reinterpret_cast<CuteQQmlJS_AST_PatternCall11>(taken[11]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::SourceLocation();
  }
};

//  Pattern *QQmlJS::AST::Pattern::patternCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Pattern *ritual_ZN6QQmlJS3AST7Pattern11patternCastEv(
    QQmlJS::AST::Pattern *self) {
  return self->patternCast();
}

//  bool QQmlJS::AST::Pattern::convertLiteralToAssignmentPattern(
//      SourceLocation *errorLocation, QString *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJS3AST7Pattern33convertLiteralToAssignmentPatternEPNS_14SourceLocationEP7QString(
    QQmlJS::AST::Pattern *self,
    QQmlJS::SourceLocation *errorLocation,
    QString *errorMessage) {
  return self->convertLiteralToAssignmentPattern(
      errorLocation,
      errorMessage);
}

//  a Python function taken by a CuteQQmlJS_AST_Pattern, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_Pattern(
    QQmlJS::AST::Pattern *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_Pattern *>(self)->take(key, call);
}

//  Pattern *QQmlJS::AST::Pattern::patternCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Pattern *ritual_own_ZN6QQmlJS3AST7Pattern11patternCastEv(
    QQmlJS::AST::Pattern *self) {
  return self->QQmlJS::AST::Pattern::patternCast();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  QQmlJS::AST::Pattern::Pattern()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Pattern *ritual_ZN6QQmlJS3AST7PatternC1Ev(
    QQmlJS::MemoryPool *pool) {
  return new (pool) CuteQQmlJS_AST_Pattern();
}

//  reads the data member ParseMode QQmlJS::AST::Pattern::parseMode
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Pattern::ParseMode ritual_get_6QQmlJS3AST7Pattern9parseMode(
    QQmlJS::AST::Pattern *self) {
  return self->parseMode;
}

//  writes the data member ParseMode QQmlJS::AST::Pattern::parseMode
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST7Pattern9parseMode(
    QQmlJS::AST::Pattern *self,
    QQmlJS::AST::Pattern::ParseMode value) {
  self->parseMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::Pattern, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_Pattern() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::Pattern>());
}
