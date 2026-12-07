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

//  A QQmlJS::AST::UiObjectBinding that Python can take functions over in. Every QQmlJS::AST::UiObjectBinding
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiObjectBindingCall0)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiObjectBindingCall1)(const void *, int *);
typedef void (*CuteQQmlJS_AST_UiObjectBindingCall2)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectBindingCall10)(const void *, int *);
class CuteQQmlJS_AST_UiObjectBinding : public QQmlJS::AST::UiObjectBinding {
public:
  using QQmlJS::AST::UiObjectBinding::UiObjectBinding;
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

  //  SourceLocation QQmlJS::AST::UiObjectBinding::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall0>(taken[0]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiObjectBinding::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiObjectBinding::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiObjectBinding::lastSourceLocation();
  }

  //  void QQmlJS::AST::UiObjectBinding::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall2>(taken[2]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::UiObjectBinding::accept0(visitor);
  }

  //  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::UiObjectMember::uiObjectMemberCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall6>(taken[6]);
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
      CuteQQmlJS_AST_UiObjectBindingCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectBindingCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectBindingCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::UiObjectBinding::UiObjectBinding(UiQualifiedId *qualifiedId,
//      UiQualifiedId *qualifiedTypeNameId, UiObjectInitializer *initializer)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiObjectBinding *ritual_ZN6QQmlJS3AST15UiObjectBindingC1EPNS0_13UiQualifiedIdES3_PNS0_19UiObjectInitializerE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiQualifiedId *qualifiedId,
    QQmlJS::AST::UiQualifiedId *qualifiedTypeNameId,
    QQmlJS::AST::UiObjectInitializer *initializer) {
  return new (pool) CuteQQmlJS_AST_UiObjectBinding(
      qualifiedId,
      qualifiedTypeNameId,
      initializer);
}

//  SourceLocation QQmlJS::AST::UiObjectBinding::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15UiObjectBinding19firstSourceLocationEv(
    const QQmlJS::AST::UiObjectBinding *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiObjectBinding::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15UiObjectBinding18lastSourceLocationEv(
    const QQmlJS::AST::UiObjectBinding *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  void QQmlJS::AST::UiObjectBinding::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST15UiObjectBinding7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiObjectBinding *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  a Python function taken by a CuteQQmlJS_AST_UiObjectBinding, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiObjectBinding(
    QQmlJS::AST::UiObjectBinding *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiObjectBinding *>(self)->take(key, call);
}

//  SourceLocation QQmlJS::AST::UiObjectBinding::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15UiObjectBinding19firstSourceLocationEv(
    const QQmlJS::AST::UiObjectBinding *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiObjectBinding::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiObjectBinding::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15UiObjectBinding18lastSourceLocationEv(
    const QQmlJS::AST::UiObjectBinding *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiObjectBinding::lastSourceLocation());
}

//  void QQmlJS::AST::UiObjectBinding::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST15UiObjectBinding7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiObjectBinding *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::UiObjectBinding::accept0(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member UiQualifiedId *
//      QQmlJS::AST::UiObjectBinding::qualifiedId
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST15UiObjectBinding11qualifiedId(
    QQmlJS::AST::UiObjectBinding *self) {
  return self->qualifiedId;
}

//  writes the data member UiQualifiedId *
//      QQmlJS::AST::UiObjectBinding::qualifiedId
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiObjectBinding11qualifiedId(
    QQmlJS::AST::UiObjectBinding *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->qualifiedId = value;
}

//  reads the data member UiQualifiedId *
//      QQmlJS::AST::UiObjectBinding::qualifiedTypeNameId
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST15UiObjectBinding19qualifiedTypeNameId(
    QQmlJS::AST::UiObjectBinding *self) {
  return self->qualifiedTypeNameId;
}

//  writes the data member UiQualifiedId *
//      QQmlJS::AST::UiObjectBinding::qualifiedTypeNameId
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiObjectBinding19qualifiedTypeNameId(
    QQmlJS::AST::UiObjectBinding *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->qualifiedTypeNameId = value;
}

//  reads the data member UiObjectInitializer *
//      QQmlJS::AST::UiObjectBinding::initializer
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiObjectInitializer *ritual_get_6QQmlJS3AST15UiObjectBinding11initializer(
    QQmlJS::AST::UiObjectBinding *self) {
  return self->initializer;
}

//  writes the data member UiObjectInitializer *
//      QQmlJS::AST::UiObjectBinding::initializer
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiObjectBinding11initializer(
    QQmlJS::AST::UiObjectBinding *self,
    QQmlJS::AST::UiObjectInitializer *value) {
  self->initializer = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiObjectBinding::colonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15UiObjectBinding10colonToken(
    QQmlJS::AST::UiObjectBinding *self) {
  return &self->colonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiObjectBinding::colonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiObjectBinding10colonToken(
    QQmlJS::AST::UiObjectBinding *self,
    const QQmlJS::SourceLocation *value) {
  self->colonToken = *value;
}

//  reads the data member bool QQmlJS::AST::UiObjectBinding::hasOnToken
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS3AST15UiObjectBinding10hasOnToken(
    QQmlJS::AST::UiObjectBinding *self) {
  return self->hasOnToken;
}

//  writes the data member bool QQmlJS::AST::UiObjectBinding::hasOnToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiObjectBinding10hasOnToken(
    QQmlJS::AST::UiObjectBinding *self,
    bool value) {
  self->hasOnToken = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiObjectBinding, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiObjectBinding() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiObjectBinding>());
}
