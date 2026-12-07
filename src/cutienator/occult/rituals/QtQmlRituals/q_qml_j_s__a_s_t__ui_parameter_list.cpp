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

//  A QQmlJS::AST::UiParameterList that Python can take functions over in. Every QQmlJS::AST::UiParameterList
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_UiParameterListCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiParameterListCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiParameterListCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiParameterListCall10)(const void *, int *);
class CuteQQmlJS_AST_UiParameterList : public QQmlJS::AST::UiParameterList {
public:
  using QQmlJS::AST::UiParameterList::UiParameterList;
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

  //  void QQmlJS::AST::UiParameterList::accept0(BaseVisitor *a0)
  void accept0(QQmlJS::AST::BaseVisitor *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQmlJS::AST::UiParameterList::accept0(a0);
  }

  //  SourceLocation QQmlJS::AST::UiParameterList::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiParameterList::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiParameterList::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiParameterList::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall6>(taken[6]);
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
      CuteQQmlJS_AST_UiParameterListCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiParameterListCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiParameterListCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::UiParameterList::UiParameterList(Type *t, QStringView n)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiParameterList *ritual_ZN6QQmlJS3AST15UiParameterListC1EPNS0_4TypeE11QStringView(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::Type *t,
    const QString *n) {
  return new (pool) CuteQQmlJS_AST_UiParameterList(t, QStringView(*n));
}

//  QQmlJS::AST::UiParameterList::UiParameterList(UiParameterList *previous,
//      Type *t, QStringView n)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiParameterList *ritual_ZN6QQmlJS3AST15UiParameterListC1EPS1_PNS0_4TypeE11QStringView(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiParameterList *previous,
    QQmlJS::AST::Type *t,
    const QString *n) {
  return new (pool) CuteQQmlJS_AST_UiParameterList(
      previous,
      t,
      QStringView(*n));
}

//  void QQmlJS::AST::UiParameterList::accept0(BaseVisitor *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST15UiParameterList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiParameterList *self,
    QQmlJS::AST::BaseVisitor *a0) {
  self->accept0(a0);
}

//  SourceLocation QQmlJS::AST::UiParameterList::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15UiParameterList19firstSourceLocationEv(
    const QQmlJS::AST::UiParameterList *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiParameterList::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15UiParameterList18lastSourceLocationEv(
    const QQmlJS::AST::UiParameterList *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiParameterList::lastOwnSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST15UiParameterList21lastOwnSourceLocationEv(
    const QQmlJS::AST::UiParameterList *self) {
  return new QQmlJS::SourceLocation(self->lastOwnSourceLocation());
}

//  UiParameterList *QQmlJS::AST::UiParameterList::finish()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiParameterList *ritual_ZN6QQmlJS3AST15UiParameterList6finishEv(
    QQmlJS::AST::UiParameterList *self) {
  return self->finish();
}

//  a Python function taken by a CuteQQmlJS_AST_UiParameterList, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiParameterList(
    QQmlJS::AST::UiParameterList *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiParameterList *>(self)->take(key, call);
}

//  void QQmlJS::AST::UiParameterList::accept0(BaseVisitor *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST15UiParameterList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiParameterList *self,
    QQmlJS::AST::BaseVisitor *a0) {
  self->QQmlJS::AST::UiParameterList::accept0(a0);
}

//  SourceLocation QQmlJS::AST::UiParameterList::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15UiParameterList19firstSourceLocationEv(
    const QQmlJS::AST::UiParameterList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiParameterList::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiParameterList::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST15UiParameterList18lastSourceLocationEv(
    const QQmlJS::AST::UiParameterList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiParameterList::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Type * QQmlJS::AST::UiParameterList::type
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Type *ritual_get_6QQmlJS3AST15UiParameterList4type(
    QQmlJS::AST::UiParameterList *self) {
  return self->type;
}

//  writes the data member Type * QQmlJS::AST::UiParameterList::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList4type(
    QQmlJS::AST::UiParameterList *self,
    QQmlJS::AST::Type *value) {
  self->type = value;
}

//  reads the data member QStringView QQmlJS::AST::UiParameterList::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST15UiParameterList4name(
    QQmlJS::AST::UiParameterList *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView QQmlJS::AST::UiParameterList::name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList4name(
    QQmlJS::AST::UiParameterList *self,
    const QString *value) {
  self->name = QStringView(*value);
}

//  reads the data member UiParameterList *
//      QQmlJS::AST::UiParameterList::next
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiParameterList *ritual_get_6QQmlJS3AST15UiParameterList4next(
    QQmlJS::AST::UiParameterList *self) {
  return self->next;
}

//  writes the data member UiParameterList *
//      QQmlJS::AST::UiParameterList::next
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList4next(
    QQmlJS::AST::UiParameterList *self,
    QQmlJS::AST::UiParameterList *value) {
  self->next = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiParameterList::commaToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15UiParameterList10commaToken(
    QQmlJS::AST::UiParameterList *self) {
  return &self->commaToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiParameterList::commaToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList10commaToken(
    QQmlJS::AST::UiParameterList *self,
    const QQmlJS::SourceLocation *value) {
  self->commaToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiParameterList::propertyTypeToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15UiParameterList17propertyTypeToken(
    QQmlJS::AST::UiParameterList *self) {
  return &self->propertyTypeToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiParameterList::propertyTypeToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList17propertyTypeToken(
    QQmlJS::AST::UiParameterList *self,
    const QQmlJS::SourceLocation *value) {
  self->propertyTypeToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiParameterList::identifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15UiParameterList15identifierToken(
    QQmlJS::AST::UiParameterList *self) {
  return &self->identifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiParameterList::identifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList15identifierToken(
    QQmlJS::AST::UiParameterList *self,
    const QQmlJS::SourceLocation *value) {
  self->identifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiParameterList::colonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST15UiParameterList10colonToken(
    QQmlJS::AST::UiParameterList *self) {
  return &self->colonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiParameterList::colonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST15UiParameterList10colonToken(
    QQmlJS::AST::UiParameterList *self,
    const QQmlJS::SourceLocation *value) {
  self->colonToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiParameterList, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiParameterList() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiParameterList>());
}
