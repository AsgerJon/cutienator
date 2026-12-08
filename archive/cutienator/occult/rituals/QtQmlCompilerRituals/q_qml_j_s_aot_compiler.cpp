//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompiler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtQml/private/qqmljsdiagnosticmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>
#include <variant>
#include <QtCore/QList>
#include <QtCore/QString>
#include <optional>

//  Only a class built on QQmlJSAotCompiler may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlJSAotCompiler : QQmlJSAotCompiler {
  using QQmlJSAotCompiler::diagnose;
};

//  A QQmlJSAotCompiler that Python can take functions over in. Every QQmlJSAotCompiler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlJSAotCompilerCall0)(const void *, const QmlIR::JSCodeGen *, const QmlIR::Document *, int *);
typedef void (*CuteQQmlJSAotCompilerCall1)(const void *, const QmlIR::Object *, const QmlIR::Object *, int *);
typedef const QQmlJSAotFunction * (*CuteQQmlJSAotCompilerCall2)(const void *, int *);
typedef const QQmlJS::DiagnosticMessage * (*CuteQQmlJSAotCompilerCall3)(const void *, const QString *, int, const QQmlJS::SourceLocation *, int *);
class CuteQQmlJSAotCompiler : public QQmlJSAotCompiler {
public:
  using QQmlJSAotCompiler::QQmlJSAotCompiler;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQmlJSAotCompiler11setDocumentEPKN5QmlIR9JSCodeGenEPKNS0_8DocumentE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQmlJSAotCompiler8setScopeEPKN5QmlIR6ObjectES3_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQmlJSAotCompiler10globalCodeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQmlJSAotCompiler8diagnoseERK7QString9QtMsgTypeRKN6QQmlJS14SourceLocationE")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QQmlJSAotCompiler::setDocument(const QmlIR::JSCodeGen *codegen,
  //      const QmlIR::Document *document)
  void setDocument(
      const QmlIR::JSCodeGen *codegen,
      const QmlIR::Document *document) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlJSAotCompilerCall0 call = reinterpret_cast<CuteQQmlJSAotCompilerCall0>(taken[0]);
      call(this, codegen, document, &handled);
      if (handled) return;
    }
    QQmlJSAotCompiler::setDocument(codegen, document);
  }

  //  void QQmlJSAotCompiler::setScope(const QmlIR::Object *object, const
  //      QmlIR::Object *scope)
  void setScope(
      const QmlIR::Object *object,
      const QmlIR::Object *scope) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlJSAotCompilerCall1 call = reinterpret_cast<CuteQQmlJSAotCompilerCall1>(taken[1]);
      call(this, object, scope, &handled);
      if (handled) return;
    }
    QQmlJSAotCompiler::setScope(object, scope);
  }

  //  QQmlJSAotFunction QQmlJSAotCompiler::globalCode() const
  QQmlJSAotFunction globalCode() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlJSAotCompilerCall2 call = reinterpret_cast<CuteQQmlJSAotCompilerCall2>(taken[2]);
      const QQmlJSAotFunction * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQmlJSAotCompiler::globalCode();
  }

  //  QQmlJS::DiagnosticMessage QQmlJSAotCompiler::diagnose(const QString
  //      &message, QtMsgType type, const QQmlJS::SourceLocation &location)
  //      const
  QQmlJS::DiagnosticMessage diagnose(
      const QString &message,
      QtMsgType type,
      const QQmlJS::SourceLocation &location) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlJSAotCompilerCall3 call = reinterpret_cast<CuteQQmlJSAotCompilerCall3>(taken[3]);
      const QQmlJS::DiagnosticMessage * given = call(this, &message, static_cast<int>(type), &location, &handled);
      if (handled && given) return *given;
    }
    return QQmlJSAotCompiler::diagnose(message, type, location);
  }
};

//  QQmlJSAotCompiler::QQmlJSAotCompiler(QQmlJSImporter *importer, const
//      QString &resourcePath, const QStringList &qmldirFiles, QQmlJSLogger
//      *logger)
extern "C" Q_DECL_EXPORT
QQmlJSAotCompiler *ritual_ZN17QQmlJSAotCompilerC1EP14QQmlJSImporterRK7QStringRK5QListIS2_EP12QQmlJSLogger(
    QQmlJSImporter *importer,
    const QString *resourcePath,
    const QList<QString> *qmldirFiles,
    QQmlJSLogger *logger) {
  return new CuteQQmlJSAotCompiler(
      importer,
      *resourcePath,
      *qmldirFiles,
      logger);
}

//  QQmlJSAotCompiler::~QQmlJSAotCompiler()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSAotCompilerD1Ev(QQmlJSAotCompiler *self) {
  delete self;
}

//  void QQmlJSAotCompiler::setDocument(const QmlIR::JSCodeGen *codegen,
//      const QmlIR::Document *document)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSAotCompiler11setDocumentEPKN5QmlIR9JSCodeGenEPKNS0_8DocumentE(
    QQmlJSAotCompiler *self,
    const QmlIR::JSCodeGen *codegen,
    const QmlIR::Document *document) {
  self->setDocument(codegen, document);
}

//  void QQmlJSAotCompiler::setScope(const QmlIR::Object *object, const
//      QmlIR::Object *scope)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSAotCompiler8setScopeEPKN5QmlIR6ObjectES3_(
    QQmlJSAotCompiler *self,
    const QmlIR::Object *object,
    const QmlIR::Object *scope) {
  self->setScope(object, scope);
}

//  std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>>
//      QQmlJSAotCompiler::compileBinding(const QV4::Compiler::Context
//      *context, const QmlIR::Binding &irBinding, QQmlJS::AST::Node
//      *astNode)
extern "C" Q_DECL_EXPORT
std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>> *ritual_ZN17QQmlJSAotCompiler14compileBindingEPKN3QV48Compiler7ContextERKN5QmlIR7BindingEPN6QQmlJS3AST4NodeE(
    QQmlJSAotCompiler *self,
    const QV4::Compiler::Context *context,
    const QmlIR::Binding *irBinding,
    QQmlJS::AST::Node *astNode) {
  return new std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>>(
      self->compileBinding(
          context,
          *irBinding,
          astNode));
}

//  std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>>
//      QQmlJSAotCompiler::compileFunction(const QV4::Compiler::Context
//      *context, const QString &name, QQmlJS::AST::Node *astNode)
extern "C" Q_DECL_EXPORT
std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>> *ritual_ZN17QQmlJSAotCompiler15compileFunctionEPKN3QV48Compiler7ContextERK7QStringPN6QQmlJS3AST4NodeE(
    QQmlJSAotCompiler *self,
    const QV4::Compiler::Context *context,
    const QString *name,
    QQmlJS::AST::Node *astNode) {
  return new std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>>(
      self->compileFunction(
          context,
          *name,
          astNode));
}

//  QQmlJSAotFunction QQmlJSAotCompiler::globalCode() const
extern "C" Q_DECL_EXPORT
QQmlJSAotFunction *ritual_ZNK17QQmlJSAotCompiler10globalCodeEv(
    const QQmlJSAotCompiler *self) {
  return new QQmlJSAotFunction(self->globalCode());
}

//  LookupSignatures QQmlJSAotCompiler::lookupSignatures() const
extern "C" Q_DECL_EXPORT
LookupSignatures *ritual_ZNK17QQmlJSAotCompiler16lookupSignaturesEv(
    const QQmlJSAotCompiler *self) {
  return new LookupSignatures(self->lookupSignatures());
}

//  bool QQmlJSAotCompiler::isLintCompiler() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSAotCompiler14isLintCompilerEv(
    const QQmlJSAotCompiler *self) {
  return self->isLintCompiler();
}

//  bool QQmlJSAotCompiler::noAotValidation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSAotCompiler15noAotValidationEv(
    const QQmlJSAotCompiler *self) {
  return self->noAotValidation();
}

//  std::optional<QList<QQmlJS::DiagnosticMessage>>
//      QQmlJSAotCompiler::finalizeBindingOrFunction()
extern "C" Q_DECL_EXPORT
std::optional<QList<QQmlJS::DiagnosticMessage>> *ritual_ZN17QQmlJSAotCompiler25finalizeBindingOrFunctionEv(
    QQmlJSAotCompiler *self) {
  return new std::optional<QList<QQmlJS::DiagnosticMessage>>(
      self->finalizeBindingOrFunction());
}

//  QQmlJS::DiagnosticMessage QQmlJSAotCompiler::diagnose(const QString
//      &message, QtMsgType type, const QQmlJS::SourceLocation &location)
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::DiagnosticMessage *ritual_ZNK17QQmlJSAotCompiler8diagnoseERK7QString9QtMsgTypeRKN6QQmlJS14SourceLocationE(
    const QQmlJSAotCompiler *self,
    const QString *message,
    QtMsgType type,
    const QQmlJS::SourceLocation *location) {
  return new QQmlJS::DiagnosticMessage(
      self->diagnose(
          *message,
          type,
          *location));
}

//  QQmlJSAotFunction QQmlJSAotCompiler::doCompile(const
//      QV4::Compiler::Context *context, const QQmlJSCompilePass::Function
//      *function)
extern "C" Q_DECL_EXPORT
QQmlJSAotFunction *ritual_ZN17QQmlJSAotCompiler9doCompileEPKN3QV48Compiler7ContextEPKN17QQmlJSCompilePass8FunctionE(
    QQmlJSAotCompiler *self,
    const QV4::Compiler::Context *context,
    const QQmlJSCompilePass::Function *function) {
  return new QQmlJSAotFunction(self->doCompile(context, function));
}

//  QQmlJSAotFunction QQmlJSAotCompiler::doCompileAndRecordAotStats(const
//      QV4::Compiler::Context *context, const QQmlJSCompilePass::Function
//      *function, const QString &name, QQmlJS::SourceLocation location)
extern "C" Q_DECL_EXPORT
QQmlJSAotFunction *ritual_ZN17QQmlJSAotCompiler26doCompileAndRecordAotStatsEPKN3QV48Compiler7ContextEPKN17QQmlJSCompilePass8FunctionERK7QStringN6QQmlJS14SourceLocationE(
    QQmlJSAotCompiler *self,
    const QV4::Compiler::Context *context,
    const QQmlJSCompilePass::Function *function,
    const QString *name,
    const QQmlJS::SourceLocation *location) {
  return new QQmlJSAotFunction(
      self->doCompileAndRecordAotStats(
          context,
          function,
          *name,
          *location));
}

//  a Python function taken by a CuteQQmlJSAotCompiler, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlJSAotCompiler(
    QQmlJSAotCompiler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlJSAotCompiler *>(self)->take(key, call);
}

//  void QQmlJSAotCompiler::setDocument(const QmlIR::JSCodeGen *codegen,
//      const QmlIR::Document *document)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlJSAotCompiler11setDocumentEPKN5QmlIR9JSCodeGenEPKNS0_8DocumentE(
    QQmlJSAotCompiler *self,
    const QmlIR::JSCodeGen *codegen,
    const QmlIR::Document *document) {
  self->QQmlJSAotCompiler::setDocument(codegen, document);
}

//  void QQmlJSAotCompiler::setScope(const QmlIR::Object *object, const
//      QmlIR::Object *scope)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlJSAotCompiler8setScopeEPKN5QmlIR6ObjectES3_(
    QQmlJSAotCompiler *self,
    const QmlIR::Object *object,
    const QmlIR::Object *scope) {
  self->QQmlJSAotCompiler::setScope(object, scope);
}

//  QQmlJSAotFunction QQmlJSAotCompiler::globalCode() const
extern "C" Q_DECL_EXPORT
QQmlJSAotFunction *ritual_own_ZNK17QQmlJSAotCompiler10globalCodeEv(
    const QQmlJSAotCompiler *self) {
  return new QQmlJSAotFunction(self->QQmlJSAotCompiler::globalCode());
}

//  QQmlJS::DiagnosticMessage QQmlJSAotCompiler::diagnose(const QString
//      &message, QtMsgType type, const QQmlJS::SourceLocation &location)
//      const
extern "C" Q_DECL_EXPORT
QQmlJS::DiagnosticMessage *ritual_own_ZNK17QQmlJSAotCompiler8diagnoseERK7QString9QtMsgTypeRKN6QQmlJS14SourceLocationE(
    const QQmlJSAotCompiler *self,
    const QString *message,
    QtMsgType type,
    const QQmlJS::SourceLocation *location) {
  return new QQmlJS::DiagnosticMessage(
      static_cast<const OwnQQmlJSAotCompiler *>(self)->OwnQQmlJSAotCompiler::diagnose(
          *message,
          type,
          *location));
}

//  a std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>> a
//      ritual of QQmlJSAotCompiler gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSAotCompiler__std_variant_QQmlJSAotFunction_QList_QQmlJS_DiagnosticMessage(
    std::variant<QQmlJSAotFunction, QList<QQmlJS::DiagnosticMessage>> *self) {
  delete self;
}

//  a LookupSignatures a ritual of QQmlJSAotCompiler gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSAotCompiler__LookupSignatures(
    LookupSignatures *self) {
  delete self;
}

//  a std::optional<QList<QQmlJS::DiagnosticMessage>> a ritual of
//      QQmlJSAotCompiler gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSAotCompiler__std_optional_QList_QQmlJS_DiagnosticMessage(
    std::optional<QList<QQmlJS::DiagnosticMessage>> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Flags QQmlJSAotCompiler::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSAotCompiler7m_flags(QQmlJSAotCompiler *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QQmlJSAotCompiler::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler7m_flags(
    QQmlJSAotCompiler *self,
    int value) {
  self->m_flags = QFlags<QQmlJSAotCompiler::Flag>::fromInt(value);
}

//  reads the data member const QString QQmlJSAotCompiler::m_resourcePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQmlJSAotCompiler14m_resourcePath(
    QQmlJSAotCompiler *self) {
  return new QString(self->m_resourcePath);
}

//  reads the data member const QStringList QQmlJSAotCompiler::m_qmldirFiles
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_17QQmlJSAotCompiler13m_qmldirFiles(
    QQmlJSAotCompiler *self) {
  return new QList<QString>(self->m_qmldirFiles);
}

//  reads the data member const QmlIR::Document *
//      QQmlJSAotCompiler::m_document
extern "C" Q_DECL_EXPORT
const QmlIR::Document *ritual_get_17QQmlJSAotCompiler10m_document(
    QQmlJSAotCompiler *self) {
  return self->m_document;
}

//  writes the data member const QmlIR::Document *
//      QQmlJSAotCompiler::m_document
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler10m_document(
    QQmlJSAotCompiler *self,
    const QmlIR::Document *value) {
  self->m_document = value;
}

//  reads the data member const QmlIR::Object *
//      QQmlJSAotCompiler::m_currentObject
extern "C" Q_DECL_EXPORT
const QmlIR::Object *ritual_get_17QQmlJSAotCompiler15m_currentObject(
    QQmlJSAotCompiler *self) {
  return self->m_currentObject;
}

//  writes the data member const QmlIR::Object *
//      QQmlJSAotCompiler::m_currentObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler15m_currentObject(
    QQmlJSAotCompiler *self,
    const QmlIR::Object *value) {
  self->m_currentObject = value;
}

//  reads the data member const QmlIR::Object *
//      QQmlJSAotCompiler::m_currentScope
extern "C" Q_DECL_EXPORT
const QmlIR::Object *ritual_get_17QQmlJSAotCompiler14m_currentScope(
    QQmlJSAotCompiler *self) {
  return self->m_currentScope;
}

//  writes the data member const QmlIR::Object *
//      QQmlJSAotCompiler::m_currentScope
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler14m_currentScope(
    QQmlJSAotCompiler *self,
    const QmlIR::Object *value) {
  self->m_currentScope = value;
}

//  reads the data member const QV4::Compiler::JSUnitGenerator *
//      QQmlJSAotCompiler::m_unitGenerator
extern "C" Q_DECL_EXPORT
const QV4::Compiler::JSUnitGenerator *ritual_get_17QQmlJSAotCompiler15m_unitGenerator(
    QQmlJSAotCompiler *self) {
  return self->m_unitGenerator;
}

//  writes the data member const QV4::Compiler::JSUnitGenerator *
//      QQmlJSAotCompiler::m_unitGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler15m_unitGenerator(
    QQmlJSAotCompiler *self,
    const QV4::Compiler::JSUnitGenerator *value) {
  self->m_unitGenerator = value;
}

//  reads the data member QQmlJSImporter * QQmlJSAotCompiler::m_importer
extern "C" Q_DECL_EXPORT
QQmlJSImporter *ritual_get_17QQmlJSAotCompiler10m_importer(
    QQmlJSAotCompiler *self) {
  return self->m_importer;
}

//  writes the data member QQmlJSImporter * QQmlJSAotCompiler::m_importer
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler10m_importer(
    QQmlJSAotCompiler *self,
    QQmlJSImporter *value) {
  self->m_importer = value;
}

//  reads the data member QQmlJSLogger * QQmlJSAotCompiler::m_logger
extern "C" Q_DECL_EXPORT
QQmlJSLogger *ritual_get_17QQmlJSAotCompiler8m_logger(
    QQmlJSAotCompiler *self) {
  return self->m_logger;
}

//  writes the data member QQmlJSLogger * QQmlJSAotCompiler::m_logger
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotCompiler8m_logger(
    QQmlJSAotCompiler *self,
    QQmlJSLogger *value) {
  self->m_logger = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSAotCompiler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSAotCompiler() {
  return new QMetaType(QMetaType::fromType<QQmlJSAotCompiler>());
}
