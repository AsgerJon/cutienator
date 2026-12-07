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

//  A QQmlJS::AST::StringLiteralPropertyName that Python can take functions over in. Every QQmlJS::AST::StringLiteralPropertyName
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_StringLiteralPropertyNameCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef QString * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall2)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall10)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_StringLiteralPropertyNameCall11)(const void *, int *);
class CuteQQmlJS_AST_StringLiteralPropertyName : public QQmlJS::AST::StringLiteralPropertyName {
public:
  using QQmlJS::AST::StringLiteralPropertyName::StringLiteralPropertyName;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST12PropertyName8asStringEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node19firstSourceLocationEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QQmlJS3AST4Node18lastSourceLocationEv")) {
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[11] = call;
      return true;
    }
    return false;
  }

  //  void QQmlJS::AST::StringLiteralPropertyName::accept0(BaseVisitor
  //      *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall0 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::StringLiteralPropertyName::accept0(visitor);
  }

  //  QString QQmlJS::AST::StringLiteralPropertyName::asString() const
  QString asString() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall1 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall1>(taken[1]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QQmlJS::AST::StringLiteralPropertyName::asString();
  }

  //  SourceLocation QQmlJS::AST::PropertyName::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall2 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::PropertyName::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::PropertyName::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall3 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall3>(taken[3]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::PropertyName::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall4 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall5 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall6 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall7 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::Node::uiObjectMemberCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::Node::leftHandSideExpressionCast()
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall8 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall9 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall10 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[11]) {
      int handled = 0;
      CuteQQmlJS_AST_StringLiteralPropertyNameCall11 call = reinterpret_cast<CuteQQmlJS_AST_StringLiteralPropertyNameCall11>(taken[11]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::StringLiteralPropertyName::StringLiteralPropertyName(QString
//      View n)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::StringLiteralPropertyName *ritual_ZN6QQmlJS3AST25StringLiteralPropertyNameC1E11QStringView(
    QQmlJS::MemoryPool *pool,
    const QString *n) {
  return new (pool) CuteQQmlJS_AST_StringLiteralPropertyName(
      QStringView(*n));
}

//  void QQmlJS::AST::StringLiteralPropertyName::accept0(BaseVisitor
//      *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST25StringLiteralPropertyName7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::StringLiteralPropertyName *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  QString QQmlJS::AST::StringLiteralPropertyName::asString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS3AST25StringLiteralPropertyName8asStringEv(
    const QQmlJS::AST::StringLiteralPropertyName *self) {
  return new QString(self->asString());
}

//  a Python function taken by a CuteQQmlJS_AST_StringLiteralPropertyName,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_StringLiteralPropertyName(
    QQmlJS::AST::StringLiteralPropertyName *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_StringLiteralPropertyName *>(self)->take(key, call);
}

//  void QQmlJS::AST::StringLiteralPropertyName::accept0(BaseVisitor
//      *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST25StringLiteralPropertyName7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::StringLiteralPropertyName *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::StringLiteralPropertyName::accept0(visitor);
}

//  QString QQmlJS::AST::StringLiteralPropertyName::asString() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK6QQmlJS3AST25StringLiteralPropertyName8asStringEv(
    const QQmlJS::AST::StringLiteralPropertyName *self) {
  return new QString(
      self->QQmlJS::AST::StringLiteralPropertyName::asString());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringView
//      QQmlJS::AST::StringLiteralPropertyName::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST25StringLiteralPropertyName2id(
    QQmlJS::AST::StringLiteralPropertyName *self) {
  return new QString(self->id.toString());
}

//  writes the data member QStringView
//      QQmlJS::AST::StringLiteralPropertyName::id
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST25StringLiteralPropertyName2id(
    QQmlJS::AST::StringLiteralPropertyName *self,
    const QString *value) {
  self->id = QStringView(*value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::StringLiteralPropertyName, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_StringLiteralPropertyName() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::StringLiteralPropertyName>());
}
