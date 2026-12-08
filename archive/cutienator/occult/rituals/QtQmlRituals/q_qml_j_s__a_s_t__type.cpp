//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QQmlJS::AST::Type that Python can take functions over in. Every QQmlJS::AST::Type
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_TypeCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_TypeCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_TypeCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_TypeCall10)(const void *, int *);
class CuteQQmlJS_AST_Type : public QQmlJS::AST::Type {
public:
  using QQmlJS::AST::Type::Type;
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

  //  void QQmlJS::AST::Type::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall0 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::Type::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::Type::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall1 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::Type::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::Type::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall2 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::Type::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall3 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall4 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall5 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall6 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall6>(taken[6]);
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
      CuteQQmlJS_AST_TypeCall7 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall8 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall9 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_TypeCall10 call = reinterpret_cast<CuteQQmlJS_AST_TypeCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::Type::Type(UiQualifiedId *typeId, Type *typeArgument)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Type *ritual_ZN6QQmlJS3AST4TypeC1EPNS0_13UiQualifiedIdEPS1_(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiQualifiedId *typeId,
    QQmlJS::AST::Type *typeArgument) {
  return new (pool) CuteQQmlJS_AST_Type(typeId, typeArgument);
}

//  void QQmlJS::AST::Type::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST4Type7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::Type *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::Type::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST4Type19firstSourceLocationEv(
    const QQmlJS::AST::Type *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::Type::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST4Type18lastSourceLocationEv(
    const QQmlJS::AST::Type *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  QString QQmlJS::AST::Type::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS3AST4Type8toStringEv(
    const QQmlJS::AST::Type *self) {
  return new QString(self->toString());
}

//  void QQmlJS::AST::Type::toString(QString *out) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK6QQmlJS3AST4Type8toStringEP7QString(
    const QQmlJS::AST::Type *self,
    QString *out) {
  self->toString(out);
}

//  a Python function taken by a CuteQQmlJS_AST_Type, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_Type(
    QQmlJS::AST::Type *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_Type *>(self)->take(key, call);
}

//  void QQmlJS::AST::Type::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST4Type7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::Type *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::Type::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::Type::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST4Type19firstSourceLocationEv(
    const QQmlJS::AST::Type *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::Type::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::Type::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST4Type18lastSourceLocationEv(
    const QQmlJS::AST::Type *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::Type::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member UiQualifiedId * QQmlJS::AST::Type::typeId
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST4Type6typeId(
    QQmlJS::AST::Type *self) {
  return self->typeId;
}

//  writes the data member UiQualifiedId * QQmlJS::AST::Type::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST4Type6typeId(
    QQmlJS::AST::Type *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->typeId = value;
}

//  reads the data member UiQualifiedId * QQmlJS::AST::Type::typeArgument
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST4Type12typeArgument(
    QQmlJS::AST::Type *self) {
  return self->typeArgument;
}

//  writes the data member UiQualifiedId * QQmlJS::AST::Type::typeArgument
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST4Type12typeArgument(
    QQmlJS::AST::Type *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->typeArgument = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::Type::lAngleBracketToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST4Type18lAngleBracketToken(
    QQmlJS::AST::Type *self) {
  return &self->lAngleBracketToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::Type::lAngleBracketToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST4Type18lAngleBracketToken(
    QQmlJS::AST::Type *self,
    const QQmlJS::SourceLocation *value) {
  self->lAngleBracketToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::Type::rAngleBracketToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST4Type18rAngleBracketToken(
    QQmlJS::AST::Type *self) {
  return &self->rAngleBracketToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::Type::rAngleBracketToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST4Type18rAngleBracketToken(
    QQmlJS::AST::Type *self,
    const QQmlJS::SourceLocation *value) {
  self->rAngleBracketToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::Type, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_Type() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::Type>());
}
