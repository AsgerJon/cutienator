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

//  A QQmlJS::AST::UiEnumDeclaration that Python can take functions over in. Every QQmlJS::AST::UiEnumDeclaration
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiEnumDeclarationCall0)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiEnumDeclarationCall1)(const void *, int *);
typedef void (*CuteQQmlJS_AST_UiEnumDeclarationCall2)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumDeclarationCall10)(const void *, int *);
class CuteQQmlJS_AST_UiEnumDeclaration : public QQmlJS::AST::UiEnumDeclaration {
public:
  using QQmlJS::AST::UiEnumDeclaration::UiEnumDeclaration;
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

  //  SourceLocation QQmlJS::AST::UiEnumDeclaration::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall0>(taken[0]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiEnumDeclaration::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiEnumDeclaration::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiEnumDeclaration::lastSourceLocation();
  }

  //  void QQmlJS::AST::UiEnumDeclaration::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall2>(taken[2]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::UiEnumDeclaration::accept0(visitor);
  }

  //  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::UiObjectMember::uiObjectMemberCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall6>(taken[6]);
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
      CuteQQmlJS_AST_UiEnumDeclarationCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumDeclarationCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumDeclarationCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::UiEnumDeclaration::UiEnumDeclaration(QStringView name,
//      UiEnumMemberList *members)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumDeclaration *ritual_ZN6QQmlJS3AST17UiEnumDeclarationC1E11QStringViewPNS0_16UiEnumMemberListE(
    QQmlJS::MemoryPool *pool,
    const QString *name,
    QQmlJS::AST::UiEnumMemberList *members) {
  return new (pool) CuteQQmlJS_AST_UiEnumDeclaration(
      QStringView(*name),
      members);
}

//  SourceLocation QQmlJS::AST::UiEnumDeclaration::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST17UiEnumDeclaration19firstSourceLocationEv(
    const QQmlJS::AST::UiEnumDeclaration *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiEnumDeclaration::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST17UiEnumDeclaration18lastSourceLocationEv(
    const QQmlJS::AST::UiEnumDeclaration *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  void QQmlJS::AST::UiEnumDeclaration::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST17UiEnumDeclaration7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiEnumDeclaration *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  a Python function taken by a CuteQQmlJS_AST_UiEnumDeclaration, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiEnumDeclaration(
    QQmlJS::AST::UiEnumDeclaration *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiEnumDeclaration *>(self)->take(key, call);
}

//  SourceLocation QQmlJS::AST::UiEnumDeclaration::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST17UiEnumDeclaration19firstSourceLocationEv(
    const QQmlJS::AST::UiEnumDeclaration *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiEnumDeclaration::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiEnumDeclaration::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST17UiEnumDeclaration18lastSourceLocationEv(
    const QQmlJS::AST::UiEnumDeclaration *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiEnumDeclaration::lastSourceLocation());
}

//  void QQmlJS::AST::UiEnumDeclaration::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST17UiEnumDeclaration7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiEnumDeclaration *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::UiEnumDeclaration::accept0(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::enumToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17UiEnumDeclaration9enumToken(
    QQmlJS::AST::UiEnumDeclaration *self) {
  return &self->enumToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::enumToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17UiEnumDeclaration9enumToken(
    QQmlJS::AST::UiEnumDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->enumToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::identifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17UiEnumDeclaration15identifierToken(
    QQmlJS::AST::UiEnumDeclaration *self) {
  return &self->identifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::identifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17UiEnumDeclaration15identifierToken(
    QQmlJS::AST::UiEnumDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->identifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::lbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17UiEnumDeclaration11lbraceToken(
    QQmlJS::AST::UiEnumDeclaration *self) {
  return &self->lbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::lbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17UiEnumDeclaration11lbraceToken(
    QQmlJS::AST::UiEnumDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->lbraceToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::rbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST17UiEnumDeclaration11rbraceToken(
    QQmlJS::AST::UiEnumDeclaration *self) {
  return &self->rbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumDeclaration::rbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17UiEnumDeclaration11rbraceToken(
    QQmlJS::AST::UiEnumDeclaration *self,
    const QQmlJS::SourceLocation *value) {
  self->rbraceToken = *value;
}

//  reads the data member QStringView QQmlJS::AST::UiEnumDeclaration::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST17UiEnumDeclaration4name(
    QQmlJS::AST::UiEnumDeclaration *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView QQmlJS::AST::UiEnumDeclaration::name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17UiEnumDeclaration4name(
    QQmlJS::AST::UiEnumDeclaration *self,
    const QString *value) {
  self->name = QStringView(*value);
}

//  reads the data member UiEnumMemberList *
//      QQmlJS::AST::UiEnumDeclaration::members
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumMemberList *ritual_get_6QQmlJS3AST17UiEnumDeclaration7members(
    QQmlJS::AST::UiEnumDeclaration *self) {
  return self->members;
}

//  writes the data member UiEnumMemberList *
//      QQmlJS::AST::UiEnumDeclaration::members
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST17UiEnumDeclaration7members(
    QQmlJS::AST::UiEnumDeclaration *self,
    QQmlJS::AST::UiEnumMemberList *value) {
  self->members = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiEnumDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiEnumDeclaration() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiEnumDeclaration>());
}
