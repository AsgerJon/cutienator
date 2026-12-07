//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::CompiledFunctionOrExpression::CompiledFunctionOrExpression()
extern "C" Q_DECL_EXPORT
QmlIR::CompiledFunctionOrExpression *ritual_ZN5QmlIR28CompiledFunctionOrExpressionC1Ev() {
  return new QmlIR::CompiledFunctionOrExpression();
}

//  QmlIR::CompiledFunctionOrExpression::~CompiledFunctionOrExpression()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR28CompiledFunctionOrExpressionD1Ev(
    QmlIR::CompiledFunctionOrExpression *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QmlIR::CompiledFunctionOrExpression::CompiledFunctionOrExpression(const
//      QmlIR::CompiledFunctionOrExpression &other)
extern "C" Q_DECL_EXPORT
QmlIR::CompiledFunctionOrExpression *ritual_ZN5QmlIR28CompiledFunctionOrExpressionC1ERKS0_(
    const QmlIR::CompiledFunctionOrExpression *other) {
  return new QmlIR::CompiledFunctionOrExpression(*other);
}

//  reads the data member QQmlJS::AST::Node *
//      QmlIR::CompiledFunctionOrExpression::parentNode
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Node *ritual_get_5QmlIR28CompiledFunctionOrExpression10parentNode(
    QmlIR::CompiledFunctionOrExpression *self) {
  return self->parentNode;
}

//  writes the data member QQmlJS::AST::Node *
//      QmlIR::CompiledFunctionOrExpression::parentNode
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR28CompiledFunctionOrExpression10parentNode(
    QmlIR::CompiledFunctionOrExpression *self,
    QQmlJS::AST::Node *value) {
  self->parentNode = value;
}

//  reads the data member QQmlJS::AST::Node *
//      QmlIR::CompiledFunctionOrExpression::node
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Node *ritual_get_5QmlIR28CompiledFunctionOrExpression4node(
    QmlIR::CompiledFunctionOrExpression *self) {
  return self->node;
}

//  writes the data member QQmlJS::AST::Node *
//      QmlIR::CompiledFunctionOrExpression::node
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR28CompiledFunctionOrExpression4node(
    QmlIR::CompiledFunctionOrExpression *self,
    QQmlJS::AST::Node *value) {
  self->node = value;
}

//  reads the data member quint32
//      QmlIR::CompiledFunctionOrExpression::nameIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5QmlIR28CompiledFunctionOrExpression9nameIndex(
    QmlIR::CompiledFunctionOrExpression *self) {
  return self->nameIndex;
}

//  writes the data member quint32
//      QmlIR::CompiledFunctionOrExpression::nameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR28CompiledFunctionOrExpression9nameIndex(
    QmlIR::CompiledFunctionOrExpression *self,
    quint32 value) {
  self->nameIndex = value;
}

//  reads the data member CompiledFunctionOrExpression *
//      QmlIR::CompiledFunctionOrExpression::next
extern "C" Q_DECL_EXPORT
QmlIR::CompiledFunctionOrExpression *ritual_get_5QmlIR28CompiledFunctionOrExpression4next(
    QmlIR::CompiledFunctionOrExpression *self) {
  return self->next;
}

//  writes the data member CompiledFunctionOrExpression *
//      QmlIR::CompiledFunctionOrExpression::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR28CompiledFunctionOrExpression4next(
    QmlIR::CompiledFunctionOrExpression *self,
    QmlIR::CompiledFunctionOrExpression *value) {
  self->next = value;
}

//  QList<QmlIR::CompiledFunctionOrExpression>::QList()
extern "C" Q_DECL_EXPORT
QList<QmlIR::CompiledFunctionOrExpression> *ritual_list_make_QmlIR__CompiledFunctionOrExpression() {
  return new QList<QmlIR::CompiledFunctionOrExpression>();
}

//  void QList<QmlIR::CompiledFunctionOrExpression>::append(const
//      QmlIR::CompiledFunctionOrExpression &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QmlIR__CompiledFunctionOrExpression(
    QList<QmlIR::CompiledFunctionOrExpression> *self,
    const QmlIR::CompiledFunctionOrExpression *element) {
  self->append(*element);
}

//  qsizetype QList<QmlIR::CompiledFunctionOrExpression>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QmlIR__CompiledFunctionOrExpression(
    const QList<QmlIR::CompiledFunctionOrExpression> *self) {
  return self->size();
}

//  const QmlIR::CompiledFunctionOrExpression
//      &QList<QmlIR::CompiledFunctionOrExpression>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QmlIR::CompiledFunctionOrExpression *ritual_list_at_QmlIR__CompiledFunctionOrExpression(
    const QList<QmlIR::CompiledFunctionOrExpression> *self,
    long long index) {
  return new QmlIR::CompiledFunctionOrExpression(self->at(index));
}

//  QList<QmlIR::CompiledFunctionOrExpression>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QmlIR__CompiledFunctionOrExpression(
    QList<QmlIR::CompiledFunctionOrExpression> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::CompiledFunctionOrExpression, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_CompiledFunctionOrExpression() {
  return new QMetaType(QMetaType::fromType<QmlIR::CompiledFunctionOrExpression>());
}

//  the QMetaType of QList<QmlIR::CompiledFunctionOrExpression>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QmlIR__CompiledFunctionOrExpression() {
  return new QMetaType(QMetaType::fromType<QList<QmlIR::CompiledFunctionOrExpression>>());
}

//  the QMetaSequence of QList<QmlIR::CompiledFunctionOrExpression>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QmlIR__CompiledFunctionOrExpression() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QmlIR::CompiledFunctionOrExpression>>());
}
