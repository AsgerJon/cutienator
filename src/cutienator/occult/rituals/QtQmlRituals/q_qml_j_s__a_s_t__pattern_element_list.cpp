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

//  A QQmlJS::AST::PatternElementList that Python can take functions over in. Every QQmlJS::AST::PatternElementList
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_PatternElementListCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_PatternElementListCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_PatternElementListCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_PatternElementListCall10)(const void *, int *);
class CuteQQmlJS_AST_PatternElementList : public QQmlJS::AST::PatternElementList {
public:
  using QQmlJS::AST::PatternElementList::PatternElementList;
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

  //  void QQmlJS::AST::PatternElementList::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall0 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::PatternElementList::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::PatternElementList::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall1 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::PatternElementList::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::PatternElementList::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall2 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::PatternElementList::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall3 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall4 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall5 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall6 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall6>(taken[6]);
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
      CuteQQmlJS_AST_PatternElementListCall7 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall8 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall9 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_PatternElementListCall10 call = reinterpret_cast<CuteQQmlJS_AST_PatternElementListCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::PatternElementList::PatternElementList(Elision *elision,
//      PatternElement *element)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElementList *ritual_ZN6QQmlJS3AST18PatternElementListC1EPNS0_7ElisionEPNS0_14PatternElementE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::Elision *elision,
    QQmlJS::AST::PatternElement *element) {
  return new (pool) CuteQQmlJS_AST_PatternElementList(elision, element);
}

//  PatternElementList
//      *QQmlJS::AST::PatternElementList::append(PatternElementList *n)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElementList *ritual_ZN6QQmlJS3AST18PatternElementList6appendEPS1_(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::PatternElementList *n) {
  return self->append(n);
}

//  PatternElementList *QQmlJS::AST::PatternElementList::finish()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElementList *ritual_ZN6QQmlJS3AST18PatternElementList6finishEv(
    QQmlJS::AST::PatternElementList *self) {
  return self->finish();
}

//  void QQmlJS::AST::PatternElementList::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST18PatternElementList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  void QQmlJS::AST::PatternElementList::boundNames(BoundNames *names)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST18PatternElementList10boundNamesEPNS0_10BoundNamesE(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::BoundNames *names) {
  self->boundNames(names);
}

//  SourceLocation QQmlJS::AST::PatternElementList::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST18PatternElementList19firstSourceLocationEv(
    const QQmlJS::AST::PatternElementList *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::PatternElementList::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST18PatternElementList18lastSourceLocationEv(
    const QQmlJS::AST::PatternElementList *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_PatternElementList, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_PatternElementList(
    QQmlJS::AST::PatternElementList *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_PatternElementList *>(self)->take(key, call);
}

//  void QQmlJS::AST::PatternElementList::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST18PatternElementList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::PatternElementList::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::PatternElementList::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST18PatternElementList19firstSourceLocationEv(
    const QQmlJS::AST::PatternElementList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::PatternElementList::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::PatternElementList::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST18PatternElementList18lastSourceLocationEv(
    const QQmlJS::AST::PatternElementList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::PatternElementList::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Elision * QQmlJS::AST::PatternElementList::elision
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Elision *ritual_get_6QQmlJS3AST18PatternElementList7elision(
    QQmlJS::AST::PatternElementList *self) {
  return self->elision;
}

//  writes the data member Elision * QQmlJS::AST::PatternElementList::elision
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18PatternElementList7elision(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::Elision *value) {
  self->elision = value;
}

//  reads the data member PatternElement *
//      QQmlJS::AST::PatternElementList::element
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElement *ritual_get_6QQmlJS3AST18PatternElementList7element(
    QQmlJS::AST::PatternElementList *self) {
  return self->element;
}

//  writes the data member PatternElement *
//      QQmlJS::AST::PatternElementList::element
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18PatternElementList7element(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::PatternElement *value) {
  self->element = value;
}

//  reads the data member PatternElementList *
//      QQmlJS::AST::PatternElementList::next
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElementList *ritual_get_6QQmlJS3AST18PatternElementList4next(
    QQmlJS::AST::PatternElementList *self) {
  return self->next;
}

//  writes the data member PatternElementList *
//      QQmlJS::AST::PatternElementList::next
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18PatternElementList4next(
    QQmlJS::AST::PatternElementList *self,
    QQmlJS::AST::PatternElementList *value) {
  self->next = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::PatternElementList::commaToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST18PatternElementList10commaToken(
    QQmlJS::AST::PatternElementList *self) {
  return &self->commaToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::PatternElementList::commaToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST18PatternElementList10commaToken(
    QQmlJS::AST::PatternElementList *self,
    const QQmlJS::SourceLocation *value) {
  self->commaToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::PatternElementList, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_PatternElementList() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::PatternElementList>());
}
