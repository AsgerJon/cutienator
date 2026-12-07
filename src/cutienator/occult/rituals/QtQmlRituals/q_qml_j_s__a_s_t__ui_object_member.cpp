//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0, from Qt's
//  source. Kept as it is when the generator runs again.
//  Not written: the constructor, as a node is made in a
//  QQmlJS::MemoryPool (the 'operator new' of Managed takes only that).
//  'firstSourceLocation' and 'lastSourceLocation' are pure here, so
//  they have no 'own' ritual, and their Cute functions give an empty
//  SourceLocation when Python has taken nothing over for them.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <cstring>

//  A QQmlJS::AST::UiObjectMember that Python can take functions over
//  in. Every QQmlJS::AST::UiObjectMember Python makes is one. Each
//  function below asks the Python function handed over for it, and runs
//  Qt's own without one.
//  Edited by hand on 2026-11-30: the class below is the generator's
//  of today, which takes over every virtual function the class has,
//  its pure ones included, under the keys the cute class hands over;
//  the one written here before took only the functions the class
//  itself declares and stayed abstract, so no constructor could make
//  one.
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiObjectMemberCall0)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiObjectMemberCall1)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiObjectMemberCall9)(const void *, int *);
typedef void (*CuteQQmlJS_AST_UiObjectMemberCall10)(const void *, QQmlJS::AST::BaseVisitor *, int *);
class CuteQQmlJS_AST_UiObjectMember : public QQmlJS::AST::UiObjectMember {
public:
  using QQmlJS::AST::UiObjectMember::UiObjectMember;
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv")) {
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
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node11patternCastEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node17asClassDefinitionEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  SourceLocation QQmlJS::AST::UiObjectMember::firstSourceLocation()
  //      const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall0>(taken[0]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::SourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiObjectMember::lastSourceLocation()
  //      const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::SourceLocation();
  }

  //  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::UiObjectMember *>(given);
    }
    return QQmlJS::AST::UiObjectMember::uiObjectMemberCast();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  LeftHandSideExpression
  //      *QQmlJS::AST::Node::leftHandSideExpressionCast()
  QQmlJS::AST::LeftHandSideExpression *leftHandSideExpressionCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }

  //  void QQmlJS::AST::Node::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiObjectMemberCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiObjectMemberCall10>(taken[10]);
      call(this, visitor, &handled);
      if (handled) return;
    }
  }
};

//  SourceLocation QQmlJS::AST::UiObjectMember::firstSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiObjectMember19firstSourceLocationEv(
    const QQmlJS::AST::UiObjectMember *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiObjectMember::lastSourceLocation()
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiObjectMember18lastSourceLocationEv(
    const QQmlJS::AST::UiObjectMember *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiObjectMember *ritual_ZN6QQmlJS3AST14UiObjectMember18uiObjectMemberCastEv(
    QQmlJS::AST::UiObjectMember *self) {
  return self->uiObjectMemberCast();
}

//  a Python function taken by a CuteQQmlJS_AST_UiObjectMember, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiObjectMember(
    QQmlJS::AST::UiObjectMember *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiObjectMember *>(self)->take(key, call);
}

//  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiObjectMember *ritual_own_ZN6QQmlJS3AST14UiObjectMember18uiObjectMemberCastEv(
    QQmlJS::AST::UiObjectMember *self) {
  return self->QQmlJS::AST::UiObjectMember::uiObjectMemberCast();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  QQmlJS::AST::UiObjectMember::UiObjectMember()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiObjectMember *ritual_ZN6QQmlJS3AST14UiObjectMemberC1Ev(
    QQmlJS::MemoryPool *pool) {
  return new (pool) CuteQQmlJS_AST_UiObjectMember();
}

//  reads the data member UiAnnotationList *
//      QQmlJS::AST::UiObjectMember::annotations
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiAnnotationList *ritual_get_6QQmlJS3AST14UiObjectMember11annotations(
    QQmlJS::AST::UiObjectMember *self) {
  return self->annotations;
}

//  writes the data member UiAnnotationList *
//      QQmlJS::AST::UiObjectMember::annotations
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiObjectMember11annotations(
    QQmlJS::AST::UiObjectMember *self,
    QQmlJS::AST::UiAnnotationList *value) {
  self->annotations = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiObjectMember, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiObjectMember() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiObjectMember>());
}
