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

//  A QQmlJS::AST::ClassExpression that Python can take functions over in. Every QQmlJS::AST::ClassExpression
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_ClassExpressionCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ClassExpressionCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_ClassExpressionCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_ClassExpressionCall10)(const void *, int *);
class CuteQQmlJS_AST_ClassExpression : public QQmlJS::AST::ClassExpression {
public:
  using QQmlJS::AST::ClassExpression::ClassExpression;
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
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
    return false;
  }

  //  void QQmlJS::AST::ClassExpression::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall0 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::ClassExpression::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::ClassExpression::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall1 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ClassExpression::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::ClassExpression::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall2 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::ClassExpression::lastSourceLocation();
  }

  //  ClassExpression *QQmlJS::AST::ClassExpression::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall3 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::ClassExpression::asClassDefinition();
  }

  //  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall4 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::ExpressionNode::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall5 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall6 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall7 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall7>(taken[7]);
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
      CuteQQmlJS_AST_ClassExpressionCall8 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall9 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_ClassExpressionCall10 call = reinterpret_cast<CuteQQmlJS_AST_ClassExpressionCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }
};

//  QQmlJS::AST::ClassExpression::ClassExpression(QStringView n,
//      ExpressionNode *heritage, ClassElementList *elements)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ClassExpression *ritual_ZN6QQmlJS3AST15ClassExpressionC1E11QStringViewPNS0_14ExpressionNodeEPNS0_16ClassElementListE(
    QQmlJS::MemoryPool *pool,
    const QString *n,
    QQmlJS::AST::ExpressionNode *heritage,
    QQmlJS::AST::ClassElementList *elements) {
  return new (pool) CuteQQmlJS_AST_ClassExpression(
      QStringView(*n),
      heritage,
      elements);
}

//  void QQmlJS::AST::ClassExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST15ClassExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ClassExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ClassExpression::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15ClassExpression19firstSourceLocationEv(
    const QQmlJS::AST::ClassExpression *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ClassExpression::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15ClassExpression18lastSourceLocationEv(
    const QQmlJS::AST::ClassExpression *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  ClassExpression *QQmlJS::AST::ClassExpression::asClassDefinition()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ClassExpression *ritual_ZN6QQmlJS3AST15ClassExpression17asClassDefinitionEv(
    QQmlJS::AST::ClassExpression *self) {
  return self->asClassDefinition();
}

//  a Python function taken by a CuteQQmlJS_AST_ClassExpression, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_ClassExpression(
    QQmlJS::AST::ClassExpression *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_ClassExpression *>(self)->take(key, call);
}

//  void QQmlJS::AST::ClassExpression::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST15ClassExpression7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::ClassExpression *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::ClassExpression::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::ClassExpression::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15ClassExpression19firstSourceLocationEv(
    const QQmlJS::AST::ClassExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ClassExpression::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::ClassExpression::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15ClassExpression18lastSourceLocationEv(
    const QQmlJS::AST::ClassExpression *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::ClassExpression::lastSourceLocation());
}

//  ClassExpression *QQmlJS::AST::ClassExpression::asClassDefinition()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ClassExpression *ritual_own_ZN6QQmlJS3AST15ClassExpression17asClassDefinitionEv(
    QQmlJS::AST::ClassExpression *self) {
  return self->QQmlJS::AST::ClassExpression::asClassDefinition();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringView QQmlJS::AST::ClassExpression::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST15ClassExpression4name(
    QQmlJS::AST::ClassExpression *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView QQmlJS::AST::ClassExpression::name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression4name(
    QQmlJS::AST::ClassExpression *self,
    const QString *value) {
  self->name = QStringView(*value);
}

//  reads the data member ExpressionNode *
//      QQmlJS::AST::ClassExpression::heritage
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ExpressionNode *ritual_get_6QQmlJS3AST15ClassExpression8heritage(
    QQmlJS::AST::ClassExpression *self) {
  return self->heritage;
}

//  writes the data member ExpressionNode *
//      QQmlJS::AST::ClassExpression::heritage
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression8heritage(
    QQmlJS::AST::ClassExpression *self,
    QQmlJS::AST::ExpressionNode *value) {
  self->heritage = value;
}

//  reads the data member ClassElementList *
//      QQmlJS::AST::ClassExpression::elements
extern "C" Q_DECL_EXPORT
QQmlJS::AST::ClassElementList *ritual_get_6QQmlJS3AST15ClassExpression8elements(
    QQmlJS::AST::ClassExpression *self) {
  return self->elements;
}

//  writes the data member ClassElementList *
//      QQmlJS::AST::ClassExpression::elements
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression8elements(
    QQmlJS::AST::ClassExpression *self,
    QQmlJS::AST::ClassElementList *value) {
  self->elements = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ClassExpression::classToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15ClassExpression10classToken(
    QQmlJS::AST::ClassExpression *self) {
  return &self->classToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ClassExpression::classToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression10classToken(
    QQmlJS::AST::ClassExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->classToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ClassExpression::identifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15ClassExpression15identifierToken(
    QQmlJS::AST::ClassExpression *self) {
  return &self->identifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ClassExpression::identifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression15identifierToken(
    QQmlJS::AST::ClassExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->identifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ClassExpression::lbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15ClassExpression11lbraceToken(
    QQmlJS::AST::ClassExpression *self) {
  return &self->lbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ClassExpression::lbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression11lbraceToken(
    QQmlJS::AST::ClassExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->lbraceToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::ClassExpression::rbraceToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15ClassExpression11rbraceToken(
    QQmlJS::AST::ClassExpression *self) {
  return &self->rbraceToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::ClassExpression::rbraceToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15ClassExpression11rbraceToken(
    QQmlJS::AST::ClassExpression *self,
    const QQmlJS::SourceLocation *value) {
  self->rbraceToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::ClassExpression, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_ClassExpression() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::ClassExpression>());
}
