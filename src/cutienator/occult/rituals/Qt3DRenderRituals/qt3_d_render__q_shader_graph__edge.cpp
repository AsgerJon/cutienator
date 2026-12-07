//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadergraph_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadergraph_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QShaderGraph::Edge::~Edge()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraph4EdgeD1Ev(
    Qt3DRender::QShaderGraph::Edge *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/quuid.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QShaderGraph::Edge::Edge()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph::Edge *ritual_ZN10Qt3DRender12QShaderGraph4EdgeC1Ev() {
  return new Qt3DRender::QShaderGraph::Edge();
}

//  Qt3DRender::QShaderGraph::Edge::Edge(const Qt3DRender::QShaderGraph::Edge
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph::Edge *ritual_ZN10Qt3DRender12QShaderGraph4EdgeC1ERKS1_(
    const Qt3DRender::QShaderGraph::Edge *other) {
  return new Qt3DRender::QShaderGraph::Edge(*other);
}

//  reads the data member QStringList Qt3DRender::QShaderGraph::Edge::layers
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender12QShaderGraph4Edge6layers(
    Qt3DRender::QShaderGraph::Edge *self) {
  return &self->layers;
}

//  writes the data member QStringList Qt3DRender::QShaderGraph::Edge::layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph4Edge6layers(
    Qt3DRender::QShaderGraph::Edge *self,
    const QList<QString> *value) {
  self->layers = *value;
}

//  reads the data member QUuid
//      Qt3DRender::QShaderGraph::Edge::sourceNodeUuid
extern "C" Q_DECL_EXPORT
QUuid *ritual_get_10Qt3DRender12QShaderGraph4Edge14sourceNodeUuid(
    Qt3DRender::QShaderGraph::Edge *self) {
  return &self->sourceNodeUuid;
}

//  writes the data member QUuid
//      Qt3DRender::QShaderGraph::Edge::sourceNodeUuid
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph4Edge14sourceNodeUuid(
    Qt3DRender::QShaderGraph::Edge *self,
    const QUuid *value) {
  self->sourceNodeUuid = *value;
}

//  reads the data member QString
//      Qt3DRender::QShaderGraph::Edge::sourcePortName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender12QShaderGraph4Edge14sourcePortName(
    Qt3DRender::QShaderGraph::Edge *self) {
  return new QString(self->sourcePortName);
}

//  writes the data member QString
//      Qt3DRender::QShaderGraph::Edge::sourcePortName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph4Edge14sourcePortName(
    Qt3DRender::QShaderGraph::Edge *self,
    const QString *value) {
  self->sourcePortName = *value;
}

//  reads the data member QUuid
//      Qt3DRender::QShaderGraph::Edge::targetNodeUuid
extern "C" Q_DECL_EXPORT
QUuid *ritual_get_10Qt3DRender12QShaderGraph4Edge14targetNodeUuid(
    Qt3DRender::QShaderGraph::Edge *self) {
  return &self->targetNodeUuid;
}

//  writes the data member QUuid
//      Qt3DRender::QShaderGraph::Edge::targetNodeUuid
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph4Edge14targetNodeUuid(
    Qt3DRender::QShaderGraph::Edge *self,
    const QUuid *value) {
  self->targetNodeUuid = *value;
}

//  reads the data member QString
//      Qt3DRender::QShaderGraph::Edge::targetPortName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender12QShaderGraph4Edge14targetPortName(
    Qt3DRender::QShaderGraph::Edge *self) {
  return new QString(self->targetPortName);
}

//  writes the data member QString
//      Qt3DRender::QShaderGraph::Edge::targetPortName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph4Edge14targetPortName(
    Qt3DRender::QShaderGraph::Edge *self,
    const QString *value) {
  self->targetPortName = *value;
}

//  QList<Qt3DRender::QShaderGraph::Edge>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderGraph::Edge> *ritual_list_make_Qt3DRender__QShaderGraph__Edge() {
  return new QList<Qt3DRender::QShaderGraph::Edge>();
}

//  void QList<Qt3DRender::QShaderGraph::Edge>::append(const
//      Qt3DRender::QShaderGraph::Edge &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QShaderGraph__Edge(
    QList<Qt3DRender::QShaderGraph::Edge> *self,
    const Qt3DRender::QShaderGraph::Edge *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::QShaderGraph::Edge>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QShaderGraph__Edge(
    const QList<Qt3DRender::QShaderGraph::Edge> *self) {
  return self->size();
}

//  const Qt3DRender::QShaderGraph::Edge
//      &QList<Qt3DRender::QShaderGraph::Edge>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph::Edge *ritual_list_at_Qt3DRender__QShaderGraph__Edge(
    const QList<Qt3DRender::QShaderGraph::Edge> *self,
    long long index) {
  return new Qt3DRender::QShaderGraph::Edge(self->at(index));
}

//  QList<Qt3DRender::QShaderGraph::Edge>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QShaderGraph__Edge(
    QList<Qt3DRender::QShaderGraph::Edge> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderGraph::Edge, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderGraph_Edge() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderGraph::Edge>());
}

//  the QMetaType of QList<Qt3DRender::QShaderGraph::Edge>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QShaderGraph__Edge() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QShaderGraph::Edge>>());
}

//  the QMetaSequence of QList<Qt3DRender::QShaderGraph::Edge>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QShaderGraph__Edge() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QShaderGraph::Edge>>());
}
