//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::AOTCompiledFunction::~AOTCompiledFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate19AOTCompiledFunctionD1Ev(
    QQmlPrivate::AOTCompiledFunction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::AOTCompiledFunction::AOTCompiledFunction()
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTCompiledFunction *ritual_ZN11QQmlPrivate19AOTCompiledFunctionC1Ev() {
  return new QQmlPrivate::AOTCompiledFunction();
}

//  QQmlPrivate::AOTCompiledFunction::AOTCompiledFunction(const
//      QQmlPrivate::AOTCompiledFunction &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTCompiledFunction *ritual_ZN11QQmlPrivate19AOTCompiledFunctionC1ERKS0_(
    const QQmlPrivate::AOTCompiledFunction *other) {
  return new QQmlPrivate::AOTCompiledFunction(*other);
}

//  reads the data member int QQmlPrivate::AOTCompiledFunction::functionIndex
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate19AOTCompiledFunction13functionIndex(
    QQmlPrivate::AOTCompiledFunction *self) {
  return self->functionIndex;
}

//  writes the data member int
//      QQmlPrivate::AOTCompiledFunction::functionIndex
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTCompiledFunction13functionIndex(
    QQmlPrivate::AOTCompiledFunction *self,
    int value) {
  self->functionIndex = value;
}

//  reads the data member int QQmlPrivate::AOTCompiledFunction::numArguments
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate19AOTCompiledFunction12numArguments(
    QQmlPrivate::AOTCompiledFunction *self) {
  return self->numArguments;
}

//  writes the data member int QQmlPrivate::AOTCompiledFunction::numArguments
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTCompiledFunction12numArguments(
    QQmlPrivate::AOTCompiledFunction *self,
    int value) {
  self->numArguments = value;
}

//  reads the data member void (*)(QV4::ExecutableCompilationUnit *,
//      QMetaType *) QQmlPrivate::AOTCompiledFunction::signature
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate19AOTCompiledFunction9signature(
    QQmlPrivate::AOTCompiledFunction *self) {
  return reinterpret_cast<void *>(self->signature);
}

//  writes the data member void (*)(QV4::ExecutableCompilationUnit *,
//      QMetaType *) QQmlPrivate::AOTCompiledFunction::signature
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTCompiledFunction9signature(
    QQmlPrivate::AOTCompiledFunction *self,
    void *value) {
  self->signature = reinterpret_cast<void (*)(QV4::ExecutableCompilationUnit *, QMetaType *)>(value);
}

//  reads the data member void (*)(const AOTCompiledContext *, void **)
//      QQmlPrivate::AOTCompiledFunction::functionPtr
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate19AOTCompiledFunction11functionPtr(
    QQmlPrivate::AOTCompiledFunction *self) {
  return reinterpret_cast<void *>(self->functionPtr);
}

//  writes the data member void (*)(const AOTCompiledContext *, void **)
//      QQmlPrivate::AOTCompiledFunction::functionPtr
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTCompiledFunction11functionPtr(
    QQmlPrivate::AOTCompiledFunction *self,
    void *value) {
  self->functionPtr = reinterpret_cast<void (*)(const QQmlPrivate::AOTCompiledContext *, void **)>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::AOTCompiledFunction, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_AOTCompiledFunction() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::AOTCompiledFunction>());
}
