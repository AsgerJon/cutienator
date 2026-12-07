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

//  A QQmlJS::AST::TemplateLiteral that Python can take functions over in. Every QQmlJS::AST::TemplateLiteral
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_TemplateLiteralCall0)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_TemplateLiteralCall1)(const void *, int *);
typedef void (*CuteQQmlJS_AST_TemplateLiteralCall2)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TemplateLiteralCall10)(const void *, int *);
class CuteQQmlJS_AST_TemplateLiteral : public QQmlJS::AST::TemplateLiteral {
public:
  using QQmlJS::AST::TemplateLiteral::TemplateLiteral;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node19firstSourceLocationEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node18lastSourceLocationEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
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

  //  SourceLocation QQmlJS::AST::TemplateLiteral::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall0 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall0>(taken[0]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::TemplateLiteral::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::TemplateLiteral::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall1 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::TemplateLiteral::lastSourceLocation();
  }

  //  void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall2 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall2>(taken[2]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::TemplateLiteral::accept0(visitor);
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast(
  //      )
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall3 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall4 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall5 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall6 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall7 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall8 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall9 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_TemplateLiteralCall10 call = reinterpret_cast<CuteQQmlJS_AST_TemplateLiteralCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::TemplateLiteral::TemplateLiteral(QStringView str,
//      QStringView raw, ExpressionNode *e)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::TemplateLiteral *ritual_ZN6QQmlJS3AST15TemplateLiteralC1E11QStringViewS2_PNS0_14ExpressionNodeE(
    QQmlJS::MemoryPool *pool,
    const QString *str,
    const QString *raw,
    QQmlJS::AST::ExpressionNode *e) {
  return new (pool) CuteQQmlJS_AST_TemplateLiteral(
      QStringView(*str),
      QStringView(*raw),
      e);
}

//  SourceLocation QQmlJS::AST::TemplateLiteral::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15TemplateLiteral19firstSourceLocationEv(
    const QQmlJS::AST::TemplateLiteral *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::TemplateLiteral::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15TemplateLiteral18lastSourceLocationEv(
    const QQmlJS::AST::TemplateLiteral *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST15TemplateLiteral7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::TemplateLiteral *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  a Python function taken by a CuteQQmlJS_AST_TemplateLiteral, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_TemplateLiteral(
    QQmlJS::AST::TemplateLiteral *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_TemplateLiteral *>(self)->take(key, call);
}

//  SourceLocation QQmlJS::AST::TemplateLiteral::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15TemplateLiteral19firstSourceLocationEv(
    const QQmlJS::AST::TemplateLiteral *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::TemplateLiteral::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::TemplateLiteral::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15TemplateLiteral18lastSourceLocationEv(
    const QQmlJS::AST::TemplateLiteral *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::TemplateLiteral::lastSourceLocation());
}

//  void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST15TemplateLiteral7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::TemplateLiteral *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::TemplateLiteral::accept0(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QQmlJS::AST::TemplateLiteral::hasNoSubstitution
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS3AST15TemplateLiteral17hasNoSubstitution(
    QQmlJS::AST::TemplateLiteral *self) {
  return self->hasNoSubstitution;
}

//  writes the data member bool
//      QQmlJS::AST::TemplateLiteral::hasNoSubstitution
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15TemplateLiteral17hasNoSubstitution(
    QQmlJS::AST::TemplateLiteral *self,
    bool value) {
  self->hasNoSubstitution = value;
}

//  reads the data member QStringView QQmlJS::AST::TemplateLiteral::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST15TemplateLiteral5value(
    QQmlJS::AST::TemplateLiteral *self) {
  return new QString(self->value.toString());
}

//  writes the data member QStringView QQmlJS::AST::TemplateLiteral::value
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15TemplateLiteral5value(
    QQmlJS::AST::TemplateLiteral *self,
    const QString *value) {
  self->value = QStringView(*value);
}

//  reads the data member QStringView QQmlJS::AST::TemplateLiteral::rawValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST15TemplateLiteral8rawValue(
    QQmlJS::AST::TemplateLiteral *self) {
  return new QString(self->rawValue.toString());
}

//  writes the data member QStringView QQmlJS::AST::TemplateLiteral::rawValue
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15TemplateLiteral8rawValue(
    QQmlJS::AST::TemplateLiteral *self,
    const QString *value) {
  self->rawValue = QStringView(*value);
}

//  reads the data member ExpressionNode *
//      QQmlJS::AST::TemplateLiteral::expression
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST15TemplateLiteral10expression(
    QQmlJS::AST::TemplateLiteral *self) {
  return self->expression;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::TemplateLiteral::expression
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15TemplateLiteral10expression(
    QQmlJS::AST::TemplateLiteral *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->expression = value;
}

//  reads the data member TemplateLiteral *
//      QQmlJS::AST::TemplateLiteral::next
extern "C" Q_DECL_EXPORT
QQmlJS::AST::TemplateLiteral *ritual_get_6QQmlJS3AST15TemplateLiteral4next(
    QQmlJS::AST::TemplateLiteral *self) {
  return self->next;
}

//  writes the data member TemplateLiteral *
//      QQmlJS::AST::TemplateLiteral::next
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15TemplateLiteral4next(
    QQmlJS::AST::TemplateLiteral *self,
    QQmlJS::AST::TemplateLiteral *value) {
  self->next = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::TemplateLiteral::literalToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15TemplateLiteral12literalToken(
    QQmlJS::AST::TemplateLiteral *self) {
  return &self->literalToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::TemplateLiteral::literalToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15TemplateLiteral12literalToken(
    QQmlJS::AST::TemplateLiteral *self,
    const QQmlJS::SourceLocation *value) {
  self->literalToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::TemplateLiteral, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_TemplateLiteral() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::TemplateLiteral>());
}
