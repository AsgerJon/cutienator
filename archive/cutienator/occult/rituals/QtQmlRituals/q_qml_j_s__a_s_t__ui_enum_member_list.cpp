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

//  A QQmlJS::AST::UiEnumMemberList that Python can take functions over in. Every QQmlJS::AST::UiEnumMemberList
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiEnumMemberListCall0)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiEnumMemberListCall1)(const void *, int *);
typedef void (*CuteQQmlJS_AST_UiEnumMemberListCall2)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiEnumMemberListCall10)(const void *, int *);
class CuteQQmlJS_AST_UiEnumMemberList : public QQmlJS::AST::UiEnumMemberList {
public:
  using QQmlJS::AST::UiEnumMemberList::UiEnumMemberList;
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

  //  SourceLocation QQmlJS::AST::UiEnumMemberList::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall0>(taken[0]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiEnumMemberList::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiEnumMemberList::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiEnumMemberList::lastSourceLocation();
  }

  //  void QQmlJS::AST::UiEnumMemberList::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall2>(taken[2]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::UiEnumMemberList::accept0(visitor);
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall6>(taken[6]);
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
      CuteQQmlJS_AST_UiEnumMemberListCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiEnumMemberListCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiEnumMemberListCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(QStringView member,
//      double v)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumMemberList *ritual_ZN6QQmlJS3AST16UiEnumMemberListC1E11QStringViewd(
    QQmlJS::MemoryPool *pool,
    const QString *member,
    double v) {
  return new (pool) CuteQQmlJS_AST_UiEnumMemberList(QStringView(*member), v);
}

//  QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(UiEnumMemberList
//      *previous, QStringView member)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumMemberList *ritual_ZN6QQmlJS3AST16UiEnumMemberListC1EPS1_11QStringView(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiEnumMemberList *previous,
    const QString *member) {
  return new (pool) CuteQQmlJS_AST_UiEnumMemberList(
      previous,
      QStringView(*member));
}

//  QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(UiEnumMemberList
//      *previous, QStringView member, double v)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumMemberList *ritual_ZN6QQmlJS3AST16UiEnumMemberListC1EPS1_11QStringViewd(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiEnumMemberList *previous,
    const QString *member,
    double v) {
  return new (pool) CuteQQmlJS_AST_UiEnumMemberList(
      previous,
      QStringView(*member),
      v);
}

//  SourceLocation QQmlJS::AST::UiEnumMemberList::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST16UiEnumMemberList19firstSourceLocationEv(
    const QQmlJS::AST::UiEnumMemberList *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiEnumMemberList::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST16UiEnumMemberList18lastSourceLocationEv(
    const QQmlJS::AST::UiEnumMemberList *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  void QQmlJS::AST::UiEnumMemberList::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST16UiEnumMemberList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiEnumMemberList *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  UiEnumMemberList *QQmlJS::AST::UiEnumMemberList::finish()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumMemberList *ritual_ZN6QQmlJS3AST16UiEnumMemberList6finishEv(
    QQmlJS::AST::UiEnumMemberList *self) {
  return self->finish();
}

//  a Python function taken by a CuteQQmlJS_AST_UiEnumMemberList, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiEnumMemberList(
    QQmlJS::AST::UiEnumMemberList *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiEnumMemberList *>(self)->take(key, call);
}

//  SourceLocation QQmlJS::AST::UiEnumMemberList::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST16UiEnumMemberList19firstSourceLocationEv(
    const QQmlJS::AST::UiEnumMemberList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiEnumMemberList::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiEnumMemberList::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST16UiEnumMemberList18lastSourceLocationEv(
    const QQmlJS::AST::UiEnumMemberList *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiEnumMemberList::lastSourceLocation());
}

//  void QQmlJS::AST::UiEnumMemberList::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST16UiEnumMemberList7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiEnumMemberList *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::UiEnumMemberList::accept0(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member UiEnumMemberList *
//      QQmlJS::AST::UiEnumMemberList::next
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiEnumMemberList *ritual_get_6QQmlJS3AST16UiEnumMemberList4next(
    QQmlJS::AST::UiEnumMemberList *self) {
  return self->next;
}

//  writes the data member UiEnumMemberList *
//      QQmlJS::AST::UiEnumMemberList::next
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList4next(
    QQmlJS::AST::UiEnumMemberList *self,
    QQmlJS::AST::UiEnumMemberList *value) {
  self->next = value;
}

//  reads the data member QStringView QQmlJS::AST::UiEnumMemberList::member
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST16UiEnumMemberList6member(
    QQmlJS::AST::UiEnumMemberList *self) {
  return new QString(self->member.toString());
}

//  writes the data member QStringView QQmlJS::AST::UiEnumMemberList::member
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList6member(
    QQmlJS::AST::UiEnumMemberList *self,
    const QString *value) {
  self->member = QStringView(*value);
}

//  reads the data member double QQmlJS::AST::UiEnumMemberList::value
extern "C" Q_DECL_EXPORT
double ritual_get_6QQmlJS3AST16UiEnumMemberList5value(
    QQmlJS::AST::UiEnumMemberList *self) {
  return self->value;
}

//  writes the data member double QQmlJS::AST::UiEnumMemberList::value
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList5value(
    QQmlJS::AST::UiEnumMemberList *self,
    double value) {
  self->value = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::commaToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16UiEnumMemberList10commaToken(
    QQmlJS::AST::UiEnumMemberList *self) {
  return &self->commaToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::commaToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList10commaToken(
    QQmlJS::AST::UiEnumMemberList *self,
    const QQmlJS::SourceLocation *value) {
  self->commaToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::memberToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16UiEnumMemberList11memberToken(
    QQmlJS::AST::UiEnumMemberList *self) {
  return &self->memberToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::memberToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList11memberToken(
    QQmlJS::AST::UiEnumMemberList *self,
    const QQmlJS::SourceLocation *value) {
  self->memberToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::equalToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16UiEnumMemberList10equalToken(
    QQmlJS::AST::UiEnumMemberList *self) {
  return &self->equalToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::equalToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList10equalToken(
    QQmlJS::AST::UiEnumMemberList *self,
    const QQmlJS::SourceLocation *value) {
  self->equalToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::valueToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST16UiEnumMemberList10valueToken(
    QQmlJS::AST::UiEnumMemberList *self) {
  return &self->valueToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiEnumMemberList::valueToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST16UiEnumMemberList10valueToken(
    QQmlJS::AST::UiEnumMemberList *self,
    const QQmlJS::SourceLocation *value) {
  self->valueToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiEnumMemberList, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiEnumMemberList() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiEnumMemberList>());
}
