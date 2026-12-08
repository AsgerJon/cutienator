//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4bytecodegenerator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4bytecodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::BytecodeGenerator::BytecodeGenerator(int line, bool debug,
//      bool storeSourceLocation)
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator *ritual_ZN3QV44Moth17BytecodeGeneratorC1Eibb(
    int line,
    bool debug,
    bool storeSourceLocation) {
  return new QV4::Moth::BytecodeGenerator(line, debug, storeSourceLocation);
}

//  Label QV4::Moth::BytecodeGenerator::label()
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Label *ritual_ZN3QV44Moth17BytecodeGenerator5labelEv(
    QV4::Moth::BytecodeGenerator *self) {
  return new QV4::Moth::BytecodeGenerator::Label(self->label());
}

//  Label QV4::Moth::BytecodeGenerator::newLabel()
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Label *ritual_ZN3QV44Moth17BytecodeGenerator8newLabelEv(
    QV4::Moth::BytecodeGenerator *self) {
  return new QV4::Moth::BytecodeGenerator::Label(self->newLabel());
}

//  ExceptionHandler QV4::Moth::BytecodeGenerator::newExceptionHandler()
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::ExceptionHandler *ritual_ZN3QV44Moth17BytecodeGenerator19newExceptionHandlerEv(
    QV4::Moth::BytecodeGenerator *self) {
  return new QV4::Moth::BytecodeGenerator::ExceptionHandler(
      self->newExceptionHandler());
}

//  ExceptionHandler *QV4::Moth::BytecodeGenerator::exceptionHandler() const
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::ExceptionHandler *ritual_ZNK3QV44Moth17BytecodeGenerator16exceptionHandlerEv(
    const QV4::Moth::BytecodeGenerator *self) {
  return self->exceptionHandler();
}

//  int QV4::Moth::BytecodeGenerator::registerCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth17BytecodeGenerator13registerCountEv(
    const QV4::Moth::BytecodeGenerator *self) {
  return self->registerCount();
}

//  int QV4::Moth::BytecodeGenerator::currentRegister() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth17BytecodeGenerator15currentRegisterEv(
    const QV4::Moth::BytecodeGenerator *self) {
  return self->currentRegister();
}

//  void QV4::Moth::BytecodeGenerator::clearLastInstruction()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator20clearLastInstructionEv(
    QV4::Moth::BytecodeGenerator *self) {
  self->clearLastInstruction();
}

//  void QV4::Moth::BytecodeGenerator::addLoopStart(const Label &start)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator12addLoopStartERKNS1_5LabelE(
    QV4::Moth::BytecodeGenerator *self,
    const QV4::Moth::BytecodeGenerator::Label *start) {
  self->addLoopStart(*start);
}

//  void QV4::Moth::BytecodeGenerator::setError(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator8setErrorEb(
    QV4::Moth::BytecodeGenerator *self,
    bool b) {
  self->setError(b);
}

//  a QV4::Moth::BytecodeGenerator::Jump a ritual of
//      QV4::Moth::BytecodeGenerator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QV4_Moth_BytecodeGenerator__QV4_Moth_BytecodeGenerator_Jump(
    QV4::Moth::BytecodeGenerator::Jump *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtQml/private/qv4instr_moth_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<int> QV4::Moth::BytecodeGenerator::labels
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_3QV44Moth17BytecodeGenerator6labels(
    QV4::Moth::BytecodeGenerator *self) {
  return &self->labels;
}

//  writes the data member QList<int> QV4::Moth::BytecodeGenerator::labels
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator6labels(
    QV4::Moth::BytecodeGenerator *self,
    const QList<int> *value) {
  self->labels = *value;
}

//  reads the data member ExceptionHandler *
//      QV4::Moth::BytecodeGenerator::currentExceptionHandler
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::ExceptionHandler *ritual_get_3QV44Moth17BytecodeGenerator23currentExceptionHandler(
    QV4::Moth::BytecodeGenerator *self) {
  return self->currentExceptionHandler;
}

//  writes the data member ExceptionHandler *
//      QV4::Moth::BytecodeGenerator::currentExceptionHandler
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator23currentExceptionHandler(
    QV4::Moth::BytecodeGenerator *self,
    QV4::Moth::BytecodeGenerator::ExceptionHandler *value) {
  self->currentExceptionHandler = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::regCount
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator8regCount(
    QV4::Moth::BytecodeGenerator *self) {
  return self->regCount;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::regCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator8regCount(
    QV4::Moth::BytecodeGenerator *self,
    int value) {
  self->regCount = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::currentReg
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator10currentReg(
    QV4::Moth::BytecodeGenerator *self) {
  return self->currentReg;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::currentReg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator10currentReg(
    QV4::Moth::BytecodeGenerator *self,
    int value) {
  self->currentReg = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::startLine
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator9startLine(
    QV4::Moth::BytecodeGenerator *self) {
  return self->startLine;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::startLine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator9startLine(
    QV4::Moth::BytecodeGenerator *self,
    int value) {
  self->startLine = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::currentLine
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator11currentLine(
    QV4::Moth::BytecodeGenerator *self) {
  return self->currentLine;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::currentLine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator11currentLine(
    QV4::Moth::BytecodeGenerator *self,
    int value) {
  self->currentLine = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::currentStatement
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator16currentStatement(
    QV4::Moth::BytecodeGenerator *self) {
  return self->currentStatement;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::currentStatement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator16currentStatement(
    QV4::Moth::BytecodeGenerator *self,
    int value) {
  self->currentStatement = value;
}

//  reads the data member QQmlJS::SourceLocation
//      QV4::Moth::BytecodeGenerator::currentSourceLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_3QV44Moth17BytecodeGenerator21currentSourceLocation(
    QV4::Moth::BytecodeGenerator *self) {
  return &self->currentSourceLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QV4::Moth::BytecodeGenerator::currentSourceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator21currentSourceLocation(
    QV4::Moth::BytecodeGenerator *self,
    const QQmlJS::SourceLocation *value) {
  self->currentSourceLocation = *value;
}

//  reads the data member bool QV4::Moth::BytecodeGenerator::debugMode
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Moth17BytecodeGenerator9debugMode(
    QV4::Moth::BytecodeGenerator *self) {
  return self->debugMode;
}

//  writes the data member bool QV4::Moth::BytecodeGenerator::debugMode
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator9debugMode(
    QV4::Moth::BytecodeGenerator *self,
    bool value) {
  self->debugMode = value;
}

//  reads the data member bool QV4::Moth::BytecodeGenerator::hasError
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Moth17BytecodeGenerator8hasError(
    QV4::Moth::BytecodeGenerator *self) {
  return self->hasError;
}

//  writes the data member bool QV4::Moth::BytecodeGenerator::hasError
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator8hasError(
    QV4::Moth::BytecodeGenerator *self,
    bool value) {
  self->hasError = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::lastInstrType
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator13lastInstrType(
    QV4::Moth::BytecodeGenerator *self) {
  return self->lastInstrType;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::lastInstrType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator13lastInstrType(
    QV4::Moth::BytecodeGenerator *self,
    int value) {
  self->lastInstrType = value;
}

//  reads the data member Moth::Instr QV4::Moth::BytecodeGenerator::lastInstr
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr *ritual_get_3QV44Moth17BytecodeGenerator9lastInstr(
    QV4::Moth::BytecodeGenerator *self) {
  return &self->lastInstr;
}

//  writes the data member Moth::Instr
//      QV4::Moth::BytecodeGenerator::lastInstr
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator9lastInstr(
    QV4::Moth::BytecodeGenerator *self,
    const QV4::Moth::Instr *value) {
  self->lastInstr = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QList<I> QV4::Moth::BytecodeGenerator::instructions
extern "C" Q_DECL_EXPORT
QList<QV4::Moth::BytecodeGenerator::I> *ritual_get_3QV44Moth17BytecodeGenerator12instructions(
    QV4::Moth::BytecodeGenerator *self) {
  return &self->instructions;
}

//  writes the data member QList<I>
//      QV4::Moth::BytecodeGenerator::instructions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator12instructions(
    QV4::Moth::BytecodeGenerator *self,
    const QList<QV4::Moth::BytecodeGenerator::I> *value) {
  self->instructions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::BytecodeGenerator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_BytecodeGenerator() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::BytecodeGenerator>());
}
