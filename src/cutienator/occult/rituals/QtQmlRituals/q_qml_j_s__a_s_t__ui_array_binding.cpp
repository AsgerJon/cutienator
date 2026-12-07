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

//  A QQmlJS::AST::UiArrayBinding that Python can take functions over in. Every QQmlJS::AST::UiArrayBinding
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiArrayBindingCall0)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiArrayBindingCall1)(const void *, int *);
typedef void (*CuteQQmlJS_AST_UiArrayBindingCall2)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiArrayBindingCall10)(const void *, int *);
class CuteQQmlJS_AST_UiArrayBinding : public QQmlJS::AST::UiArrayBinding {
public:
  using QQmlJS::AST::UiArrayBinding::UiArrayBinding;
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv")) {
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

  //  SourceLocation QQmlJS::AST::UiArrayBinding::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall0>(taken[0]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiArrayBinding::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiArrayBinding::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiArrayBinding::lastSourceLocation();
  }

  //  void QQmlJS::AST::UiArrayBinding::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall2>(taken[2]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::UiArrayBinding::accept0(visitor);
  }

  //  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::UiObjectMember::uiObjectMemberCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::Node::leftHandSideExpressionCast()
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiArrayBindingCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiArrayBindingCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::UiArrayBinding::UiArrayBinding(UiQualifiedId *qualifiedId,
//      UiArrayMemberList *members)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiArrayBinding *ritual_ZN6QQmlJS3AST14UiArrayBindingC1EPNS0_13UiQualifiedIdEPNS0_17UiArrayMemberListE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiQualifiedId *qualifiedId,
    QQmlJS::AST::UiArrayMemberList *members) {
  return new (pool) CuteQQmlJS_AST_UiArrayBinding(qualifiedId, members);
}

//  SourceLocation QQmlJS::AST::UiArrayBinding::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiArrayBinding19firstSourceLocationEv(
    const QQmlJS::AST::UiArrayBinding *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiArrayBinding::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiArrayBinding18lastSourceLocationEv(
    const QQmlJS::AST::UiArrayBinding *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  void QQmlJS::AST::UiArrayBinding::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST14UiArrayBinding7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiArrayBinding *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  a Python function taken by a CuteQQmlJS_AST_UiArrayBinding, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiArrayBinding(
    QQmlJS::AST::UiArrayBinding *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiArrayBinding *>(self)->take(key, call);
}

//  SourceLocation QQmlJS::AST::UiArrayBinding::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST14UiArrayBinding19firstSourceLocationEv(
    const QQmlJS::AST::UiArrayBinding *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiArrayBinding::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiArrayBinding::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST14UiArrayBinding18lastSourceLocationEv(
    const QQmlJS::AST::UiArrayBinding *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiArrayBinding::lastSourceLocation());
}

//  void QQmlJS::AST::UiArrayBinding::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST14UiArrayBinding7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiArrayBinding *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::UiArrayBinding::accept0(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member UiQualifiedId *
//      QQmlJS::AST::UiArrayBinding::qualifiedId
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST14UiArrayBinding11qualifiedId(
    QQmlJS::AST::UiArrayBinding *self) {
  return self->qualifiedId;
}

//  writes the data member UiQualifiedId *
//      QQmlJS::AST::UiArrayBinding::qualifiedId
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiArrayBinding11qualifiedId(
    QQmlJS::AST::UiArrayBinding *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->qualifiedId = value;
}

//  reads the data member UiArrayMemberList *
//      QQmlJS::AST::UiArrayBinding::members
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiArrayMemberList *ritual_get_6QQmlJS3AST14UiArrayBinding7members(
    QQmlJS::AST::UiArrayBinding *self) {
  return self->members;
}

//  writes the data member UiArrayMemberList *
//      QQmlJS::AST::UiArrayBinding::members
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiArrayBinding7members(
    QQmlJS::AST::UiArrayBinding *self,
    QQmlJS::AST::UiArrayMemberList *value) {
  self->members = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiArrayBinding::colonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiArrayBinding10colonToken(
    QQmlJS::AST::UiArrayBinding *self) {
  return &self->colonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiArrayBinding::colonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiArrayBinding10colonToken(
    QQmlJS::AST::UiArrayBinding *self,
    const QQmlJS::SourceLocation *value) {
  self->colonToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiArrayBinding::lbracketToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiArrayBinding13lbracketToken(
    QQmlJS::AST::UiArrayBinding *self) {
  return &self->lbracketToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiArrayBinding::lbracketToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiArrayBinding13lbracketToken(
    QQmlJS::AST::UiArrayBinding *self,
    const QQmlJS::SourceLocation *value) {
  self->lbracketToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiArrayBinding::rbracketToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiArrayBinding13rbracketToken(
    QQmlJS::AST::UiArrayBinding *self) {
  return &self->rbracketToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiArrayBinding::rbracketToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiArrayBinding13rbracketToken(
    QQmlJS::AST::UiArrayBinding *self,
    const QQmlJS::SourceLocation *value) {
  self->rbracketToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiArrayBinding, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiArrayBinding() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiArrayBinding>());
}
