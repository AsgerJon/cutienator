//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsbasicblocks_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsbasicblocks_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSBasicBlocks::BasicBlocksValidationResult::~BasicBlocksValidationRes
//      ult()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSBasicBlocks27BasicBlocksValidationResultD1Ev(
    QQmlJSBasicBlocks::BasicBlocksValidationResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlJSBasicBlocks::BasicBlocksValidationResult::BasicBlocksValidationResu
//      lt()
extern "C" Q_DECL_EXPORT
QQmlJSBasicBlocks::BasicBlocksValidationResult *ritual_ZN17QQmlJSBasicBlocks27BasicBlocksValidationResultC1Ev() {
  return new QQmlJSBasicBlocks::BasicBlocksValidationResult();
}

//  QQmlJSBasicBlocks::BasicBlocksValidationResult::BasicBlocksValidationResu
//      lt(const QQmlJSBasicBlocks::BasicBlocksValidationResult &other)
extern "C" Q_DECL_EXPORT
QQmlJSBasicBlocks::BasicBlocksValidationResult *ritual_ZN17QQmlJSBasicBlocks27BasicBlocksValidationResultC1ERKS0_(
    const QQmlJSBasicBlocks::BasicBlocksValidationResult *other) {
  return new QQmlJSBasicBlocks::BasicBlocksValidationResult(*other);
}

//  reads the data member bool
//      QQmlJSBasicBlocks::BasicBlocksValidationResult::success
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSBasicBlocks27BasicBlocksValidationResult7success(
    QQmlJSBasicBlocks::BasicBlocksValidationResult *self) {
  return self->success;
}

//  writes the data member bool
//      QQmlJSBasicBlocks::BasicBlocksValidationResult::success
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSBasicBlocks27BasicBlocksValidationResult7success(
    QQmlJSBasicBlocks::BasicBlocksValidationResult *self,
    bool value) {
  self->success = value;
}

//  reads the data member QString
//      QQmlJSBasicBlocks::BasicBlocksValidationResult::errorMessage
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQmlJSBasicBlocks27BasicBlocksValidationResult12errorMessage(
    QQmlJSBasicBlocks::BasicBlocksValidationResult *self) {
  return new QString(self->errorMessage);
}

//  writes the data member QString
//      QQmlJSBasicBlocks::BasicBlocksValidationResult::errorMessage
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSBasicBlocks27BasicBlocksValidationResult12errorMessage(
    QQmlJSBasicBlocks::BasicBlocksValidationResult *self,
    const QString *value) {
  self->errorMessage = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSBasicBlocks::BasicBlocksValidationResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSBasicBlocks_BasicBlocksValidationResult() {
  return new QMetaType(QMetaType::fromType<QQmlJSBasicBlocks::BasicBlocksValidationResult>());
}
