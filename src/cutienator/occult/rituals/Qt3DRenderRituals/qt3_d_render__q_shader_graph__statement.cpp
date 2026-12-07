//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadergraph_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadergraph_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/quuid.h>
#include <QtCore/qstring.h>

//  QUuid Qt3DRender::QShaderGraph::Statement::uuid() const
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZNK10Qt3DRender12QShaderGraph9Statement4uuidEv(
    const Qt3DRender::QShaderGraph::Statement *self) {
  return new QUuid(self->uuid());
}

//  int
//      Qt3DRender::QShaderGraph::Statement::portIndex(QShaderNodePort::Direc
//      tion direction, const QString &portName) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender12QShaderGraph9Statement9portIndexENS_15QShaderNodePort9DirectionERK7QString(
    const Qt3DRender::QShaderGraph::Statement *self,
    Qt3DRender::QShaderNodePort::Direction direction,
    const QString *portName) {
  return self->portIndex(direction, *portName);
}

//  Qt3DRender::QShaderGraph::Statement::~Statement()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraph9StatementD1Ev(
    Qt3DRender::QShaderGraph::Statement *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qshadernode_p.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QShaderGraph::Statement::Statement()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph::Statement *ritual_ZN10Qt3DRender12QShaderGraph9StatementC1Ev() {
  return new Qt3DRender::QShaderGraph::Statement();
}

//  Qt3DRender::QShaderGraph::Statement::Statement(const
//      Qt3DRender::QShaderGraph::Statement &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph::Statement *ritual_ZN10Qt3DRender12QShaderGraph9StatementC1ERKS1_(
    const Qt3DRender::QShaderGraph::Statement *other) {
  return new Qt3DRender::QShaderGraph::Statement(*other);
}

//  reads the data member QShaderNode
//      Qt3DRender::QShaderGraph::Statement::node
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode *ritual_get_10Qt3DRender12QShaderGraph9Statement4node(
    Qt3DRender::QShaderGraph::Statement *self) {
  return &self->node;
}

//  writes the data member QShaderNode
//      Qt3DRender::QShaderGraph::Statement::node
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph9Statement4node(
    Qt3DRender::QShaderGraph::Statement *self,
    const Qt3DRender::QShaderNode *value) {
  self->node = *value;
}

//  reads the data member QList<int>
//      Qt3DRender::QShaderGraph::Statement::inputs
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_10Qt3DRender12QShaderGraph9Statement6inputs(
    Qt3DRender::QShaderGraph::Statement *self) {
  return &self->inputs;
}

//  writes the data member QList<int>
//      Qt3DRender::QShaderGraph::Statement::inputs
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph9Statement6inputs(
    Qt3DRender::QShaderGraph::Statement *self,
    const QList<int> *value) {
  self->inputs = *value;
}

//  reads the data member QList<int>
//      Qt3DRender::QShaderGraph::Statement::outputs
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_10Qt3DRender12QShaderGraph9Statement7outputs(
    Qt3DRender::QShaderGraph::Statement *self) {
  return &self->outputs;
}

//  writes the data member QList<int>
//      Qt3DRender::QShaderGraph::Statement::outputs
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph9Statement7outputs(
    Qt3DRender::QShaderGraph::Statement *self,
    const QList<int> *value) {
  self->outputs = *value;
}

//  QList<Qt3DRender::QShaderGraph::Statement>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderGraph::Statement> *ritual_list_make_Qt3DRender__QShaderGraph__Statement() {
  return new QList<Qt3DRender::QShaderGraph::Statement>();
}

//  void QList<Qt3DRender::QShaderGraph::Statement>::append(const
//      Qt3DRender::QShaderGraph::Statement &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QShaderGraph__Statement(
    QList<Qt3DRender::QShaderGraph::Statement> *self,
    const Qt3DRender::QShaderGraph::Statement *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::QShaderGraph::Statement>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QShaderGraph__Statement(
    const QList<Qt3DRender::QShaderGraph::Statement> *self) {
  return self->size();
}

//  const Qt3DRender::QShaderGraph::Statement
//      &QList<Qt3DRender::QShaderGraph::Statement>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph::Statement *ritual_list_at_Qt3DRender__QShaderGraph__Statement(
    const QList<Qt3DRender::QShaderGraph::Statement> *self,
    long long index) {
  return new Qt3DRender::QShaderGraph::Statement(self->at(index));
}

//  QList<Qt3DRender::QShaderGraph::Statement>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QShaderGraph__Statement(
    QList<Qt3DRender::QShaderGraph::Statement> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderGraph::Statement, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderGraph_Statement() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderGraph::Statement>());
}

//  the QMetaType of QList<Qt3DRender::QShaderGraph::Statement>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QShaderGraph__Statement() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QShaderGraph::Statement>>());
}

//  the QMetaSequence of QList<Qt3DRender::QShaderGraph::Statement>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QShaderGraph__Statement() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QShaderGraph::Statement>>());
}
