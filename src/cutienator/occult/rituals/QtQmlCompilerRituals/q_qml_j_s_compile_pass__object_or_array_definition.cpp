//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilepass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSCompilePass::ObjectOrArrayDefinition::~ObjectOrArrayDefinition()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass23ObjectOrArrayDefinitionD1Ev(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlJSCompilePass::ObjectOrArrayDefinition::ObjectOrArrayDefinition()
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::ObjectOrArrayDefinition *ritual_ZN17QQmlJSCompilePass23ObjectOrArrayDefinitionC1Ev() {
  return new QQmlJSCompilePass::ObjectOrArrayDefinition();
}

//  QQmlJSCompilePass::ObjectOrArrayDefinition::ObjectOrArrayDefinition(const
//      QQmlJSCompilePass::ObjectOrArrayDefinition &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::ObjectOrArrayDefinition *ritual_ZN17QQmlJSCompilePass23ObjectOrArrayDefinitionC1ERKS0_(
    const QQmlJSCompilePass::ObjectOrArrayDefinition *other) {
  return new QQmlJSCompilePass::ObjectOrArrayDefinition(*other);
}

//  reads the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::instructionOffset
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition17instructionOffset(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self) {
  return self->instructionOffset;
}

//  writes the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::instructionOffset
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition17instructionOffset(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self,
    int value) {
  self->instructionOffset = value;
}

//  reads the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::internalClassId
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition15internalClassId(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self) {
  return self->internalClassId;
}

//  writes the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::internalClassId
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition15internalClassId(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self,
    int value) {
  self->internalClassId = value;
}

//  reads the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::argc
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition4argc(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self) {
  return self->argc;
}

//  writes the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::argc
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition4argc(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self,
    int value) {
  self->argc = value;
}

//  reads the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::argv
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition4argv(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self) {
  return self->argv;
}

//  writes the data member int
//      QQmlJSCompilePass::ObjectOrArrayDefinition::argv
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition4argv(
    QQmlJSCompilePass::ObjectOrArrayDefinition *self,
    int value) {
  self->argv = value;
}

//  QList<QQmlJSCompilePass::ObjectOrArrayDefinition>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSCompilePass::ObjectOrArrayDefinition> *ritual_list_make_QQmlJSCompilePass__ObjectOrArrayDefinition() {
  return new QList<QQmlJSCompilePass::ObjectOrArrayDefinition>();
}

//  void QList<QQmlJSCompilePass::ObjectOrArrayDefinition>::append(const
//      QQmlJSCompilePass::ObjectOrArrayDefinition &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSCompilePass__ObjectOrArrayDefinition(
    QList<QQmlJSCompilePass::ObjectOrArrayDefinition> *self,
    const QQmlJSCompilePass::ObjectOrArrayDefinition *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSCompilePass::ObjectOrArrayDefinition>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSCompilePass__ObjectOrArrayDefinition(
    const QList<QQmlJSCompilePass::ObjectOrArrayDefinition> *self) {
  return self->size();
}

//  const QQmlJSCompilePass::ObjectOrArrayDefinition
//      &QList<QQmlJSCompilePass::ObjectOrArrayDefinition>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::ObjectOrArrayDefinition *ritual_list_at_QQmlJSCompilePass__ObjectOrArrayDefinition(
    const QList<QQmlJSCompilePass::ObjectOrArrayDefinition> *self,
    long long index) {
  return new QQmlJSCompilePass::ObjectOrArrayDefinition(self->at(index));
}

//  QList<QQmlJSCompilePass::ObjectOrArrayDefinition>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSCompilePass__ObjectOrArrayDefinition(
    QList<QQmlJSCompilePass::ObjectOrArrayDefinition> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompilePass::ObjectOrArrayDefinition, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompilePass_ObjectOrArrayDefinition() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompilePass::ObjectOrArrayDefinition>());
}

//  the QMetaType of QList<QQmlJSCompilePass::ObjectOrArrayDefinition>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSCompilePass__ObjectOrArrayDefinition() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSCompilePass::ObjectOrArrayDefinition>>());
}

//  the QMetaSequence of QList<QQmlJSCompilePass::ObjectOrArrayDefinition>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSCompilePass__ObjectOrArrayDefinition() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSCompilePass::ObjectOrArrayDefinition>>());
}
