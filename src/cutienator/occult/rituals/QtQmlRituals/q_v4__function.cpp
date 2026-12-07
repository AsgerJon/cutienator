//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4function_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4function_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlglobal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QV4::Function::Function(ExecutionEngine *engine,
//      ExecutableCompilationUnit *unit, const CompiledData::Function
//      *function, const QQmlPrivate::AOTCompiledFunction *aotFunction)
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_ZN3QV48FunctionC1EPNS_15ExecutionEngineEPNS_25ExecutableCompilationUnitEPKNS_12CompiledData8FunctionEPKN11QQmlPrivate19AOTCompiledFunctionE(
    QV4::ExecutionEngine *engine,
    QV4::ExecutableCompilationUnit *unit,
    const QV4::CompiledData::Function *function,
    const QQmlPrivate::AOTCompiledFunction *aotFunction) {
  return new QV4::Function(engine, unit, function, aotFunction);
}

//  QV4::Function::~Function()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48FunctionD1Ev(QV4::Function *self) {
  delete self;
}

//  QV4::ExecutableCompilationUnit
//      *QV4::Function::executableCompilationUnit() const
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit *ritual_ZNK3QV48Function25executableCompilationUnitEv(
    const QV4::Function *self) {
  return self->executableCompilationUnit();
}

//  QV4::Heap::String *QV4::Function::runtimeString(uint i) const
extern "C" Q_DECL_EXPORT
QV4::Heap::String *ritual_ZNK3QV48Function13runtimeStringEj(
    const QV4::Function *self,
    uint i) {
  return self->runtimeString(i);
}

//  bool QV4::Function::call(QObject *thisObject, void **a, const QMetaType
//      *types, int argc, ExecutionContext *context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Function4callEP7QObjectPPvPK9QMetaTypeiPNS_16ExecutionContextE(
    QV4::Function *self,
    QObject *thisObject,
    void **a,
    const QMetaType *types,
    int argc,
    QV4::ExecutionContext *context) {
  return self->call(thisObject, a, types, argc, context);
}

//  ReturnedValue QV4::Function::call(const Value *thisObject, const Value
//      *argv, int argc, ExecutionContext *context)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV48Function4callEPKNS_5ValueES3_iPNS_16ExecutionContextE(
    QV4::Function *self,
    const QV4::Value *thisObject,
    const QV4::Value *argv,
    int argc,
    QV4::ExecutionContext *context) {
  return self->call(thisObject, argv, argc, context);
}

//  Function *QV4::Function::create(ExecutionEngine *engine,
//      ExecutableCompilationUnit *unit, const CompiledData::Function
//      *function, const QQmlPrivate::AOTCompiledFunction *aotFunction)
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_ZN3QV48Function6createEPNS_15ExecutionEngineEPNS_25ExecutableCompilationUnitEPKNS_12CompiledData8FunctionEPKN11QQmlPrivate19AOTCompiledFunctionE(
    QV4::ExecutionEngine *engine,
    QV4::ExecutableCompilationUnit *unit,
    const QV4::CompiledData::Function *function,
    const QQmlPrivate::AOTCompiledFunction *aotFunction) {
  return QV4::Function::create(engine, unit, function, aotFunction);
}

//  void QV4::Function::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Function7destroyEv(QV4::Function *self) {
  self->destroy();
}

//  void QV4::Function::mark(QV4::MarkStack *ms)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Function4markEPNS_9MarkStackE(
    QV4::Function *self,
    QV4::MarkStack *ms) {
  self->mark(ms);
}

//  void QV4::Function::updateInternalClass(ExecutionEngine *engine, const
//      QList<QByteArray> &parameters)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Function19updateInternalClassEPNS_15ExecutionEngineERK5QListI10QByteArrayE(
    QV4::Function *self,
    QV4::ExecutionEngine *engine,
    const QList<QByteArray> *parameters) {
  self->updateInternalClass(engine, *parameters);
}

//  Heap::String *QV4::Function::name() const
extern "C" Q_DECL_EXPORT
QV4::Heap::String *ritual_ZNK3QV48Function4nameEv(
    const QV4::Function *self) {
  return self->name();
}

//  QString QV4::Function::prettyName(const Function *function, const void
//      *address)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN3QV48Function10prettyNameEPKS0_PKv(
    const QV4::Function *function,
    const void *address) {
  return new QString(QV4::Function::prettyName(function, address));
}

//  QString QV4::Function::sourceFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK3QV48Function10sourceFileEv(const QV4::Function *self) {
  return new QString(self->sourceFile());
}

//  QUrl QV4::Function::finalUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK3QV48Function8finalUrlEv(const QV4::Function *self) {
  return new QUrl(self->finalUrl());
}

//  bool QV4::Function::isStrict() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Function8isStrictEv(const QV4::Function *self) {
  return self->isStrict();
}

//  bool QV4::Function::isArrowFunction() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Function15isArrowFunctionEv(const QV4::Function *self) {
  return self->isArrowFunction();
}

//  bool QV4::Function::isGenerator() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Function11isGeneratorEv(const QV4::Function *self) {
  return self->isGenerator();
}

//  bool QV4::Function::isClosureWrapper() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Function16isClosureWrapperEv(const QV4::Function *self) {
  return self->isClosureWrapper();
}

//  QQmlSourceLocation QV4::Function::sourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlSourceLocation *ritual_ZNK3QV48Function14sourceLocationEv(
    const QV4::Function *self) {
  return new QQmlSourceLocation(self->sourceLocation());
}

//  Function *QV4::Function::nestedFunction() const
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_ZNK3QV48Function14nestedFunctionEv(
    const QV4::Function *self) {
  return self->nestedFunction();
}

//  bool QV4::Function::isJittable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Function10isJittableEv(const QV4::Function *self) {
  return self->isJittable();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const CompiledData::Function *
//      QV4::Function::compiledFunction
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Function *ritual_get_3QV48Function16compiledFunction(
    QV4::Function *self) {
  return self->compiledFunction;
}

//  writes the data member const CompiledData::Function *
//      QV4::Function::compiledFunction
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function16compiledFunction(
    QV4::Function *self,
    const QV4::CompiledData::Function *value) {
  self->compiledFunction = value;
}

//  reads the data member const char * QV4::Function::codeData
extern "C" Q_DECL_EXPORT
const char *ritual_get_3QV48Function8codeData(QV4::Function *self) {
  return self->codeData;
}

//  writes the data member const char * QV4::Function::codeData
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function8codeData(
    QV4::Function *self,
    const char *value) {
  self->codeData = value;
}

//  reads the data member JSC::MacroAssemblerCodeRef * QV4::Function::codeRef
extern "C" Q_DECL_EXPORT
JSC::MacroAssemblerCodeRef *ritual_get_3QV48Function7codeRef(
    QV4::Function *self) {
  return self->codeRef;
}

//  writes the data member JSC::MacroAssemblerCodeRef *
//      QV4::Function::codeRef
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function7codeRef(
    QV4::Function *self,
    JSC::MacroAssemblerCodeRef *value) {
  self->codeRef = value;
}

//  reads the data member int QV4::Function::interpreterCallCount
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Function20interpreterCallCount(QV4::Function *self) {
  return self->interpreterCallCount;
}

//  writes the data member int QV4::Function::interpreterCallCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function20interpreterCallCount(
    QV4::Function *self,
    int value) {
  self->interpreterCallCount = value;
}

//  reads the data member quint16 QV4::Function::nFormals
extern "C" Q_DECL_EXPORT
quint16 ritual_get_3QV48Function8nFormals(QV4::Function *self) {
  return self->nFormals;
}

//  writes the data member quint16 QV4::Function::nFormals
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function8nFormals(QV4::Function *self, quint16 value) {
  self->nFormals = value;
}

//  reads the data member Kind QV4::Function::kind
extern "C" Q_DECL_EXPORT
QV4::Function::Kind ritual_get_3QV48Function4kind(QV4::Function *self) {
  return self->kind;
}

//  writes the data member Kind QV4::Function::kind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function4kind(
    QV4::Function *self,
    QV4::Function::Kind value) {
  self->kind = value;
}

//  reads the data member bool QV4::Function::detectedInjectedParameters
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Function26detectedInjectedParameters(
    QV4::Function *self) {
  return self->detectedInjectedParameters;
}

//  writes the data member bool QV4::Function::detectedInjectedParameters
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Function26detectedInjectedParameters(
    QV4::Function *self,
    bool value) {
  self->detectedInjectedParameters = value;
}

//  QList<QV4::Function *>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Function *> *ritual_list_make_QV4__Function_ptr() {
  return new QList<QV4::Function *>();
}

//  void QList<QV4::Function *>::append(const QV4::Function * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Function_ptr(
    QList<QV4::Function *> *self,
    QV4::Function *element) {
  self->append(element);
}

//  qsizetype QList<QV4::Function *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Function_ptr(
    const QList<QV4::Function *> *self) {
  return self->size();
}

//  const QV4::Function * &QList<QV4::Function *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_list_at_QV4__Function_ptr(
    const QList<QV4::Function *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QV4::Function *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Function_ptr(QList<QV4::Function *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Function, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Function() {
  return new QMetaType(QMetaType::fromType<QV4::Function>());
}

//  the QMetaType of QList<QV4::Function *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Function_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Function *>>());
}

//  the QMetaSequence of QList<QV4::Function *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Function_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Function *>>());
}
