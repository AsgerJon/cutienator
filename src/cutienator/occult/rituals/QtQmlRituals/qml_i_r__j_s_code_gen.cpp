//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>

//  QmlIR::JSCodeGen::JSCodeGen(Document *document,
//      QV4::Compiler::CodegenWarningInterface *iface, bool
//      storeSourceLocations)
extern "C" Q_DECL_EXPORT
QmlIR::JSCodeGen *ritual_ZN5QmlIR9JSCodeGenC1EPNS_8DocumentEPN3QV48Compiler23CodegenWarningInterfaceEb(
    QmlIR::Document *document,
    QV4::Compiler::CodegenWarningInterface *iface,
    bool storeSourceLocations) {
  return new QmlIR::JSCodeGen(document, iface, storeSourceLocations);
}

//  QList<int> QmlIR::JSCodeGen::generateJSCodeForFunctionsAndBindings(const
//      QList<CompiledFunctionOrExpression> &functions)
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZN5QmlIR9JSCodeGen37generateJSCodeForFunctionsAndBindingsERK5QListINS_28CompiledFunctionOrExpressionEE(
    QmlIR::JSCodeGen *self,
    const QList<QmlIR::CompiledFunctionOrExpression> *functions) {
  return new QList<int>(
      self->generateJSCodeForFunctionsAndBindings(
          *functions));
}

//  bool QmlIR::JSCodeGen::generateRuntimeFunctions(QmlIR::Object *object)
extern "C" Q_DECL_EXPORT
bool ritual_ZN5QmlIR9JSCodeGen24generateRuntimeFunctionsEPNS_6ObjectE(
    QmlIR::JSCodeGen *self,
    QmlIR::Object *object) {
  return self->generateRuntimeFunctions(object);
}

//  a QList<int> a ritual of QmlIR::JSCodeGen gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlIR_JSCodeGen__QList_int(QList<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Document * QmlIR::JSCodeGen::document
extern "C" Q_DECL_EXPORT
QmlIR::Document *ritual_get_5QmlIR9JSCodeGen8document(
    QmlIR::JSCodeGen *self) {
  return self->document;
}

//  writes the data member Document * QmlIR::JSCodeGen::document
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR9JSCodeGen8document(
    QmlIR::JSCodeGen *self,
    QmlIR::Document *value) {
  self->document = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::JSCodeGen, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_JSCodeGen() {
  return new QMetaType(QMetaType::fromType<QmlIR::JSCodeGen>());
}
