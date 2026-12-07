//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQmlJS::AST::FormalParameterList that Python can take functions over in. Every QQmlJS::AST::FormalParameterList
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_FormalParameterListCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_FormalParameterListCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_FormalParameterListCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_FormalParameterListCall10)(const void *, int *);
class CuteQQmlJS_AST_FormalParameterList : public QQmlJS::AST::FormalParameterList {
public:
  using QQmlJS::AST::FormalParameterList::FormalParameterList;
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

  //  void QQmlJS::AST::FormalParameterList::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall0 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::FormalParameterList::accept0(visitor);
  }

  //  SourceLocation
  //      QQmlJS::AST::FormalParameterList::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall1 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::FormalParameterList::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::FormalParameterList::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall2 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::FormalParameterList::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall3 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall4 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall5 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall6 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall6>(taken[6]);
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
      CuteQQmlJS_AST_FormalParameterListCall7 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall8 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall9 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_FormalParameterListCall10 call = reinterpret_cast<CuteQQmlJS_AST_FormalParameterListCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::FormalParameterList::FormalParameterList(FormalParameterList
//      *previous, PatternElement *e)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FormalParameterList *ritual_ZN6QQmlJS3AST19FormalParameterListC1EPS1_PNS0_14PatternElementE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::FormalParameterList *previous,
    QQmlJS::AST::PatternElement *e) {
  return new (pool) CuteQQmlJS_AST_FormalParameterList(previous, e);
}

//  FormalParameterList
//      *QQmlJS::AST::FormalParameterList::append(FormalParameterList *n)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FormalParameterList *ritual_ZN6QQmlJS3AST19FormalParameterList6appendEPS1_(
    QQmlJS::AST::FormalParameterList *self,
    QQmlJS::AST::FormalParameterList *n) {
  return self->append(n);
}

//  bool QQmlJS::AST::FormalParameterList::isSimpleParameterList()
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJS3AST19FormalParameterList21isSimpleParameterListEv(
    QQmlJS::AST::FormalParameterList *self) {
  return self->isSimpleParameterList();
}

//  int QQmlJS::AST::FormalParameterList::length()
extern "C" Q_DECL_EXPORT
int ritual_ZN6QQmlJS3AST19FormalParameterList6lengthEv(
    QQmlJS::AST::FormalParameterList *self) {
  return self->length();
}

//  bool QQmlJS::AST::FormalParameterList::containsName(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST19FormalParameterList12containsNameERK7QString(
    const QQmlJS::AST::FormalParameterList *self,
    const QString *name) {
  return self->containsName(*name);
}

//  BoundNames QQmlJS::AST::FormalParameterList::formals() const
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundNames *ritual_ZNK6QQmlJS3AST19FormalParameterList7formalsEv(
    const QQmlJS::AST::FormalParameterList *self) {
  return new QQmlJS::AST::BoundNames(self->formals());
}

//  BoundNames QQmlJS::AST::FormalParameterList::boundNames() const
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundNames *ritual_ZNK6QQmlJS3AST19FormalParameterList10boundNamesEv(
    const QQmlJS::AST::FormalParameterList *self) {
  return new QQmlJS::AST::BoundNames(self->boundNames());
}

//  void QQmlJS::AST::FormalParameterList::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST19FormalParameterList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::FormalParameterList *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::FormalParameterList::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST19FormalParameterList19firstSourceLocationEv(
    const QQmlJS::AST::FormalParameterList *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::FormalParameterList::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST19FormalParameterList18lastSourceLocationEv(
    const QQmlJS::AST::FormalParameterList *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  FormalParameterList *QQmlJS::AST::FormalParameterList::finish(MemoryPool
//      *pool)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FormalParameterList *ritual_ZN6QQmlJS3AST19FormalParameterList6finishEPNS_10MemoryPoolE(
    QQmlJS::AST::FormalParameterList *self,
    QQmlJS::MemoryPool *pool) {
  return self->finish(pool);
}

//  a Python function taken by a CuteQQmlJS_AST_FormalParameterList, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_FormalParameterList(
    QQmlJS::AST::FormalParameterList *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_FormalParameterList *>(self)->take(key, call);
}

//  void QQmlJS::AST::FormalParameterList::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST19FormalParameterList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::FormalParameterList *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::FormalParameterList::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::FormalParameterList::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST19FormalParameterList19firstSourceLocationEv(
    const QQmlJS::AST::FormalParameterList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::FormalParameterList::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::FormalParameterList::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST19FormalParameterList18lastSourceLocationEv(
    const QQmlJS::AST::FormalParameterList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::FormalParameterList::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member PatternElement *
//      QQmlJS::AST::FormalParameterList::element
extern "C" Q_DECL_EXPORT
QQmlJS::AST::PatternElement *ritual_get_6QQmlJS3AST19FormalParameterList7element(
    QQmlJS::AST::FormalParameterList *self) {
  return self->element;
}

//  writes the data member PatternElement *
//      QQmlJS::AST::FormalParameterList::element
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST19FormalParameterList7element(
    QQmlJS::AST::FormalParameterList *self,
    QQmlJS::AST::PatternElement *value) {
  self->element = value;
}

//  reads the data member FormalParameterList *
//      QQmlJS::AST::FormalParameterList::next
extern "C" Q_DECL_EXPORT
QQmlJS::AST::FormalParameterList *ritual_get_6QQmlJS3AST19FormalParameterList4next(
    QQmlJS::AST::FormalParameterList *self) {
  return self->next;
}

//  writes the data member FormalParameterList *
//      QQmlJS::AST::FormalParameterList::next
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST19FormalParameterList4next(
    QQmlJS::AST::FormalParameterList *self,
    QQmlJS::AST::FormalParameterList *value) {
  self->next = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::FormalParameterList::commaToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST19FormalParameterList10commaToken(
    QQmlJS::AST::FormalParameterList *self) {
  return &self->commaToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::FormalParameterList::commaToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST19FormalParameterList10commaToken(
    QQmlJS::AST::FormalParameterList *self,
    const QQmlJS::SourceLocation *value) {
  self->commaToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::FormalParameterList, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_FormalParameterList() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::FormalParameterList>());
}
