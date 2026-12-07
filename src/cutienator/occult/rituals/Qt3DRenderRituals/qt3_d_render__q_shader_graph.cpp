//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadergraph_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadergraph_p.h>
#include <Qt3DRender/private/qshadernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtCore/QString>

//  void Qt3DRender::QShaderGraph::addNode(const QShaderNode &node)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraph7addNodeERKNS_11QShaderNodeE(
    Qt3DRender::QShaderGraph *self,
    const Qt3DRender::QShaderNode *node) {
  self->addNode(*node);
}

//  void Qt3DRender::QShaderGraph::removeNode(const QShaderNode &node)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraph10removeNodeERKNS_11QShaderNodeE(
    Qt3DRender::QShaderGraph *self,
    const Qt3DRender::QShaderNode *node) {
  self->removeNode(*node);
}

//  QList<QShaderNode> Qt3DRender::QShaderGraph::nodes() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderNode> *ritual_ZNK10Qt3DRender12QShaderGraph5nodesEv(
    const Qt3DRender::QShaderGraph *self) {
  return new QList<Qt3DRender::QShaderNode>(self->nodes());
}

//  void Qt3DRender::QShaderGraph::addEdge(const Edge &edge)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraph7addEdgeERKNS0_4EdgeE(
    Qt3DRender::QShaderGraph *self,
    const Qt3DRender::QShaderGraph::Edge *edge) {
  self->addEdge(*edge);
}

//  void Qt3DRender::QShaderGraph::removeEdge(const Edge &edge)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraph10removeEdgeERKNS0_4EdgeE(
    Qt3DRender::QShaderGraph *self,
    const Qt3DRender::QShaderGraph::Edge *edge) {
  self->removeEdge(*edge);
}

//  QList<Edge> Qt3DRender::QShaderGraph::edges() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderGraph::Edge> *ritual_ZNK10Qt3DRender12QShaderGraph5edgesEv(
    const Qt3DRender::QShaderGraph *self) {
  return new QList<Qt3DRender::QShaderGraph::Edge>(self->edges());
}

//  QList<Statement> Qt3DRender::QShaderGraph::createStatements(const
//      QStringList &enabledLayers) const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderGraph::Statement> *ritual_ZNK10Qt3DRender12QShaderGraph16createStatementsERK5QListI7QStringE(
    const Qt3DRender::QShaderGraph *self,
    const QList<QString> *enabledLayers) {
  return new QList<Qt3DRender::QShaderGraph::Statement>(
      self->createStatements(
          *enabledLayers));
}

//  Qt3DRender::QShaderGraph::~QShaderGraph()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QShaderGraphD1Ev(
    Qt3DRender::QShaderGraph *self) {
  delete self;
}

//  a QList<Qt3DRender::QShaderNode> a ritual of Qt3DRender::QShaderGraph
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderGraph__QList_Qt3DRender_QShaderNode(
    QList<Qt3DRender::QShaderNode> *self) {
  delete self;
}

//  a QList<Qt3DRender::QShaderGraph::Edge> a ritual of
//      Qt3DRender::QShaderGraph gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderGraph__QList_Qt3DRender_QShaderGraph_Edge(
    QList<Qt3DRender::QShaderGraph::Edge> *self) {
  delete self;
}

//  a QList<Qt3DRender::QShaderGraph::Statement> a ritual of
//      Qt3DRender::QShaderGraph gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderGraph__QList_Qt3DRender_QShaderGraph_Statement(
    QList<Qt3DRender::QShaderGraph::Statement> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QShaderGraph::QShaderGraph()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph *ritual_ZN10Qt3DRender12QShaderGraphC1Ev() {
  return new Qt3DRender::QShaderGraph();
}

//  Qt3DRender::QShaderGraph::QShaderGraph(const Qt3DRender::QShaderGraph
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph *ritual_ZN10Qt3DRender12QShaderGraphC1ERKS0_(
    const Qt3DRender::QShaderGraph *other) {
  return new Qt3DRender::QShaderGraph(*other);
}

//  reads the data member QList<QShaderNode>
//      Qt3DRender::QShaderGraph::m_nodes
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderNode> *ritual_get_10Qt3DRender12QShaderGraph7m_nodes(
    Qt3DRender::QShaderGraph *self) {
  return &self->m_nodes;
}

//  writes the data member QList<QShaderNode>
//      Qt3DRender::QShaderGraph::m_nodes
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph7m_nodes(
    Qt3DRender::QShaderGraph *self,
    const QList<Qt3DRender::QShaderNode> *value) {
  self->m_nodes = *value;
}

//  reads the data member QList<Edge> Qt3DRender::QShaderGraph::m_edges
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderGraph::Edge> *ritual_get_10Qt3DRender12QShaderGraph7m_edges(
    Qt3DRender::QShaderGraph *self) {
  return &self->m_edges;
}

//  writes the data member QList<Edge> Qt3DRender::QShaderGraph::m_edges
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QShaderGraph7m_edges(
    Qt3DRender::QShaderGraph *self,
    const QList<Qt3DRender::QShaderGraph::Edge> *value) {
  self->m_edges = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderGraph, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderGraph() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderGraph>());
}
