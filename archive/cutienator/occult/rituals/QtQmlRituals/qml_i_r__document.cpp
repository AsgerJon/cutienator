//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QmlIR::Document::Document(const QString &fileName, const QString
//      &finalUrl, bool debugMode)
extern "C" Q_DECL_EXPORT
QmlIR::Document *ritual_ZN5QmlIR8DocumentC1ERK7QStringS3_b(
    const QString *fileName,
    const QString *finalUrl,
    bool debugMode) {
  return new QmlIR::Document(*fileName, *finalUrl, debugMode);
}

//  bool QmlIR::Document::isSingleton() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QmlIR8Document11isSingletonEv(const QmlIR::Document *self) {
  return self->isSingleton();
}

//  int QmlIR::Document::registerString(const QString &str)
extern "C" Q_DECL_EXPORT
int ritual_ZN5QmlIR8Document14registerStringERK7QString(
    QmlIR::Document *self,
    const QString *str) {
  return self->registerString(*str);
}

//  QString QmlIR::Document::stringAt(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5QmlIR8Document8stringAtEi(
    const QmlIR::Document *self,
    int index) {
  return new QString(self->stringAt(index));
}

//  int QmlIR::Document::objectCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QmlIR8Document11objectCountEv(const QmlIR::Document *self) {
  return self->objectCount();
}

//  Object *QmlIR::Document::objectAt(int i) const
extern "C" Q_DECL_EXPORT
QmlIR::Object *ritual_ZNK5QmlIR8Document8objectAtEi(
    const QmlIR::Document *self,
    int i) {
  return self->objectAt(i);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4compilercontext_p.h>
#include <QtQml/private/qv4compiler_p.h>
#include <QtCore/qlist.h>

//  reads the data member QString QmlIR::Document::code
extern "C" Q_DECL_EXPORT
QString *ritual_get_5QmlIR8Document4code(QmlIR::Document *self) {
  return new QString(self->code);
}

//  writes the data member QString QmlIR::Document::code
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Document4code(
    QmlIR::Document *self,
    const QString *value) {
  self->code = *value;
}

//  reads the data member QV4::Compiler::Module QmlIR::Document::jsModule
extern "C" Q_DECL_EXPORT
QV4::Compiler::Module *ritual_get_5QmlIR8Document8jsModule(
    QmlIR::Document *self) {
  return &self->jsModule;
}

//  writes the data member QV4::Compiler::Module QmlIR::Document::jsModule
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Document8jsModule(
    QmlIR::Document *self,
    const QV4::Compiler::Module *value) {
  self->jsModule = *value;
}

//  reads the data member QList<Pragma *> QmlIR::Document::pragmas
extern "C" Q_DECL_EXPORT
QList<QmlIR::Pragma *> *ritual_get_5QmlIR8Document7pragmas(
    QmlIR::Document *self) {
  return &self->pragmas;
}

//  writes the data member QList<Pragma *> QmlIR::Document::pragmas
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Document7pragmas(
    QmlIR::Document *self,
    const QList<QmlIR::Pragma *> *value) {
  self->pragmas = *value;
}

//  reads the data member QQmlJS::AST::UiProgram * QmlIR::Document::program
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiProgram *ritual_get_5QmlIR8Document7program(
    QmlIR::Document *self) {
  return self->program;
}

//  writes the data member QQmlJS::AST::UiProgram * QmlIR::Document::program
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Document7program(
    QmlIR::Document *self,
    QQmlJS::AST::UiProgram *value) {
  self->program = value;
}

//  reads the data member QList<Object *> QmlIR::Document::objects
extern "C" Q_DECL_EXPORT
QList<QmlIR::Object *> *ritual_get_5QmlIR8Document7objects(
    QmlIR::Document *self) {
  return &self->objects;
}

//  writes the data member QList<Object *> QmlIR::Document::objects
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Document7objects(
    QmlIR::Document *self,
    const QList<QmlIR::Object *> *value) {
  self->objects = *value;
}

//  reads the data member QV4::Compiler::JSUnitGenerator
//      QmlIR::Document::jsGenerator
extern "C" Q_DECL_EXPORT
QV4::Compiler::JSUnitGenerator *ritual_get_5QmlIR8Document11jsGenerator(
    QmlIR::Document *self) {
  return &self->jsGenerator;
}

//  writes the data member QV4::Compiler::JSUnitGenerator
//      QmlIR::Document::jsGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Document11jsGenerator(
    QmlIR::Document *self,
    const QV4::Compiler::JSUnitGenerator *value) {
  self->jsGenerator = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Document, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Document() {
  return new QMetaType(QMetaType::fromType<QmlIR::Document>());
}
