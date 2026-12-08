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

//  A QQmlJS::AST::UiImport that Python can take functions over in. Every QQmlJS::AST::UiImport
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJS_AST_UiImportCall0)(const void *, QQmlJS::AST::BaseVisitor *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiImportCall1)(const void *, int *);
typedef const QQmlJS::SourceLocation * (*CuteQQmlJS_AST_UiImportCall2)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall3)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall4)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall5)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall6)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall7)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall8)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall9)(const void *, int *);
typedef void * (*CuteQQmlJS_AST_UiImportCall10)(const void *, int *);
class CuteQQmlJS_AST_UiImport : public QQmlJS::AST::UiImport {
public:
  using QQmlJS::AST::UiImport::UiImport;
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

  //  void QQmlJS::AST::UiImport::accept0(BaseVisitor *visitor)
  void accept0(QQmlJS::AST::BaseVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall0 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    QQmlJS::AST::UiImport::accept0(visitor);
  }

  //  SourceLocation QQmlJS::AST::UiImport::firstSourceLocation() const
  QQmlJS::SourceLocation firstSourceLocation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall1 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall1>(taken[1]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiImport::firstSourceLocation();
  }

  //  SourceLocation QQmlJS::AST::UiImport::lastSourceLocation() const
  QQmlJS::SourceLocation lastSourceLocation() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall2 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall2>(taken[2]);
      const QQmlJS::SourceLocation * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJS::AST::UiImport::lastSourceLocation();
  }

  //  ExpressionNode *QQmlJS::AST::Node::expressionCast()
  QQmlJS::AST::ExpressionNode *expressionCast() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall3 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ExpressionNode *>(given);
    }
    return QQmlJS::AST::Node::expressionCast();
  }

  //  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
  QQmlJS::AST::BinaryExpression *binaryExpressionCast() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall4 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::BinaryExpression *>(given);
    }
    return QQmlJS::AST::Node::binaryExpressionCast();
  }

  //  Statement *QQmlJS::AST::Node::statementCast()
  QQmlJS::AST::Statement *statementCast() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall5 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Statement *>(given);
    }
    return QQmlJS::AST::Node::statementCast();
  }

  //  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
  QQmlJS::AST::UiObjectMember *uiObjectMemberCast() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall6 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall6>(taken[6]);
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
      CuteQQmlJS_AST_UiImportCall7 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::LeftHandSideExpression *>(given);
    }
    return QQmlJS::AST::Node::leftHandSideExpressionCast();
  }

  //  Pattern *QQmlJS::AST::Node::patternCast()
  QQmlJS::AST::Pattern *patternCast() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall8 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::Pattern *>(given);
    }
    return QQmlJS::AST::Node::patternCast();
  }

  //  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
  QQmlJS::AST::FunctionExpression *asFunctionDefinition() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall9 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::FunctionExpression *>(given);
    }
    return QQmlJS::AST::Node::asFunctionDefinition();
  }

  //  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
  QQmlJS::AST::ClassExpression *asClassDefinition() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlJS_AST_UiImportCall10 call = reinterpret_cast<CuteQQmlJS_AST_UiImportCall10>(taken[10]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQmlJS::AST::ClassExpression *>(given);
    }
    return QQmlJS::AST::Node::asClassDefinition();
  }
};

//  QQmlJS::AST::UiImport::UiImport(QStringView fileName)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiImport *ritual_ZN6QQmlJS3AST8UiImportC1E11QStringView(
    QQmlJS::MemoryPool *pool,
    const QString *fileName) {
  return new (pool) CuteQQmlJS_AST_UiImport(QStringView(*fileName));
}

//  QQmlJS::AST::UiImport::UiImport(UiQualifiedId *uri)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiImport *ritual_ZN6QQmlJS3AST8UiImportC1EPNS0_13UiQualifiedIdE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiQualifiedId *uri) {
  return new (pool) CuteQQmlJS_AST_UiImport(uri);
}

//  void QQmlJS::AST::UiImport::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST8UiImport7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiImport *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::UiImport::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST8UiImport19firstSourceLocationEv(
    const QQmlJS::AST::UiImport *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiImport::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST8UiImport18lastSourceLocationEv(
    const QQmlJS::AST::UiImport *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  a Python function taken by a CuteQQmlJS_AST_UiImport, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJS_AST_UiImport(
    QQmlJS::AST::UiImport *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJS_AST_UiImport *>(self)->take(key, call);
}

//  void QQmlJS::AST::UiImport::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST8UiImport7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiImport *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::UiImport::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::UiImport::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST8UiImport19firstSourceLocationEv(
    const QQmlJS::AST::UiImport *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiImport::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiImport::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST8UiImport18lastSourceLocationEv(
    const QQmlJS::AST::UiImport *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiImport::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringView QQmlJS::AST::UiImport::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST8UiImport8fileName(
    QQmlJS::AST::UiImport *self) {
  return new QString(self->fileName.toString());
}

//  writes the data member QStringView QQmlJS::AST::UiImport::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport8fileName(
    QQmlJS::AST::UiImport *self,
    const QString *value) {
  self->fileName = QStringView(*value);
}

//  reads the data member UiQualifiedId * QQmlJS::AST::UiImport::importUri
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST8UiImport9importUri(
    QQmlJS::AST::UiImport *self) {
  return self->importUri;
}

//  writes the data member UiQualifiedId * QQmlJS::AST::UiImport::importUri
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport9importUri(
    QQmlJS::AST::UiImport *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->importUri = value;
}

//  reads the data member QStringView QQmlJS::AST::UiImport::importId
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST8UiImport8importId(
    QQmlJS::AST::UiImport *self) {
  return new QString(self->importId.toString());
}

//  writes the data member QStringView QQmlJS::AST::UiImport::importId
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport8importId(
    QQmlJS::AST::UiImport *self,
    const QString *value) {
  self->importId = QStringView(*value);
}

//  reads the data member SourceLocation QQmlJS::AST::UiImport::importToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST8UiImport11importToken(
    QQmlJS::AST::UiImport *self) {
  return &self->importToken;
}

//  writes the data member SourceLocation QQmlJS::AST::UiImport::importToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport11importToken(
    QQmlJS::AST::UiImport *self,
    const QQmlJS::SourceLocation *value) {
  self->importToken = *value;
}

//  reads the data member SourceLocation QQmlJS::AST::UiImport::fileNameToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST8UiImport13fileNameToken(
    QQmlJS::AST::UiImport *self) {
  return &self->fileNameToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiImport::fileNameToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport13fileNameToken(
    QQmlJS::AST::UiImport *self,
    const QQmlJS::SourceLocation *value) {
  self->fileNameToken = *value;
}

//  reads the data member SourceLocation QQmlJS::AST::UiImport::asToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST8UiImport7asToken(
    QQmlJS::AST::UiImport *self) {
  return &self->asToken;
}

//  writes the data member SourceLocation QQmlJS::AST::UiImport::asToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport7asToken(
    QQmlJS::AST::UiImport *self,
    const QQmlJS::SourceLocation *value) {
  self->asToken = *value;
}

//  reads the data member SourceLocation QQmlJS::AST::UiImport::importIdToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST8UiImport13importIdToken(
    QQmlJS::AST::UiImport *self) {
  return &self->importIdToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiImport::importIdToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport13importIdToken(
    QQmlJS::AST::UiImport *self,
    const QQmlJS::SourceLocation *value) {
  self->importIdToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiImport::semicolonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST8UiImport14semicolonToken(
    QQmlJS::AST::UiImport *self) {
  return &self->semicolonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiImport::semicolonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport14semicolonToken(
    QQmlJS::AST::UiImport *self,
    const QQmlJS::SourceLocation *value) {
  self->semicolonToken = *value;
}

//  reads the data member UiVersionSpecifier * QQmlJS::AST::UiImport::version
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiVersionSpecifier *ritual_get_6QQmlJS3AST8UiImport7version(
    QQmlJS::AST::UiImport *self) {
  return self->version;
}

//  writes the data member UiVersionSpecifier *
//      QQmlJS::AST::UiImport::version
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST8UiImport7version(
    QQmlJS::AST::UiImport *self,
    QQmlJS::AST::UiVersionSpecifier *value) {
  self->version = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiImport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiImport() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiImport>());
}
