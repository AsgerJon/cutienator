//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadernode_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/quuid.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadernodeport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderformat_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/QList>

//  Type Qt3DRender::QShaderNode::type() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode::Type ritual_ZNK10Qt3DRender11QShaderNode4typeEv(
    const Qt3DRender::QShaderNode *self) {
  return self->type();
}

//  QUuid Qt3DRender::QShaderNode::uuid() const
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZNK10Qt3DRender11QShaderNode4uuidEv(
    const Qt3DRender::QShaderNode *self) {
  return new QUuid(self->uuid());
}

//  void Qt3DRender::QShaderNode::setUuid(const QUuid &uuid)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode7setUuidERK5QUuid(
    Qt3DRender::QShaderNode *self,
    const QUuid *uuid) {
  self->setUuid(*uuid);
}

//  QStringList Qt3DRender::QShaderNode::layers() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10Qt3DRender11QShaderNode6layersEv(
    const Qt3DRender::QShaderNode *self) {
  return new QList<QString>(self->layers());
}

//  void Qt3DRender::QShaderNode::setLayers(const QStringList &layers)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode9setLayersERK5QListI7QStringE(
    Qt3DRender::QShaderNode *self,
    const QList<QString> *layers) {
  self->setLayers(*layers);
}

//  QList<QShaderNodePort> Qt3DRender::QShaderNode::ports() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderNodePort> *ritual_ZNK10Qt3DRender11QShaderNode5portsEv(
    const Qt3DRender::QShaderNode *self) {
  return new QList<Qt3DRender::QShaderNodePort>(self->ports());
}

//  void Qt3DRender::QShaderNode::addPort(const QShaderNodePort &port)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode7addPortERKNS_15QShaderNodePortE(
    Qt3DRender::QShaderNode *self,
    const Qt3DRender::QShaderNodePort *port) {
  self->addPort(*port);
}

//  void Qt3DRender::QShaderNode::removePort(const QShaderNodePort &port)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode10removePortERKNS_15QShaderNodePortE(
    Qt3DRender::QShaderNode *self,
    const Qt3DRender::QShaderNodePort *port) {
  self->removePort(*port);
}

//  QStringList Qt3DRender::QShaderNode::parameterNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10Qt3DRender11QShaderNode14parameterNamesEv(
    const Qt3DRender::QShaderNode *self) {
  return new QList<QString>(self->parameterNames());
}

//  QVariant Qt3DRender::QShaderNode::parameter(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10Qt3DRender11QShaderNode9parameterERK7QString(
    const Qt3DRender::QShaderNode *self,
    const QString *name) {
  return new QVariant(self->parameter(*name));
}

//  void Qt3DRender::QShaderNode::setParameter(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode12setParameterERK7QStringRK8QVariant(
    Qt3DRender::QShaderNode *self,
    const QString *name,
    const QVariant *value) {
  self->setParameter(*name, *value);
}

//  void Qt3DRender::QShaderNode::clearParameter(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode14clearParameterERK7QString(
    Qt3DRender::QShaderNode *self,
    const QString *name) {
  self->clearParameter(*name);
}

//  void Qt3DRender::QShaderNode::addRule(const QShaderFormat &format, const
//      Rule &rule)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode7addRuleERKNS_13QShaderFormatERKNS0_4RuleE(
    Qt3DRender::QShaderNode *self,
    const Qt3DRender::QShaderFormat *format,
    const Qt3DRender::QShaderNode::Rule *rule) {
  self->addRule(*format, *rule);
}

//  void Qt3DRender::QShaderNode::removeRule(const QShaderFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode10removeRuleERKNS_13QShaderFormatE(
    Qt3DRender::QShaderNode *self,
    const Qt3DRender::QShaderFormat *format) {
  self->removeRule(*format);
}

//  QList<QShaderFormat> Qt3DRender::QShaderNode::availableFormats() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderFormat> *ritual_ZNK10Qt3DRender11QShaderNode16availableFormatsEv(
    const Qt3DRender::QShaderNode *self) {
  return new QList<Qt3DRender::QShaderFormat>(self->availableFormats());
}

//  Rule Qt3DRender::QShaderNode::rule(const QShaderFormat &format) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode::Rule *ritual_ZNK10Qt3DRender11QShaderNode4ruleERKNS_13QShaderFormatE(
    const Qt3DRender::QShaderNode *self,
    const Qt3DRender::QShaderFormat *format) {
  return new Qt3DRender::QShaderNode::Rule(self->rule(*format));
}

//  Qt3DRender::QShaderNode::~QShaderNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNodeD1Ev(Qt3DRender::QShaderNode *self) {
  delete self;
}

//  a QList<Qt3DRender::QShaderNodePort> a ritual of Qt3DRender::QShaderNode
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderNode__QList_Qt3DRender_QShaderNodePort(
    QList<Qt3DRender::QShaderNodePort> *self) {
  delete self;
}

//  a QList<Qt3DRender::QShaderFormat> a ritual of Qt3DRender::QShaderNode
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderNode__QList_Qt3DRender_QShaderFormat(
    QList<Qt3DRender::QShaderFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  Qt3DRender::QShaderNode::QShaderNode()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode *ritual_ZN10Qt3DRender11QShaderNodeC1Ev() {
  return new Qt3DRender::QShaderNode();
}

//  Qt3DRender::QShaderNode::QShaderNode(const Qt3DRender::QShaderNode
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode *ritual_ZN10Qt3DRender11QShaderNodeC1ERKS0_(
    const Qt3DRender::QShaderNode *other) {
  return new Qt3DRender::QShaderNode(*other);
}

//  reads the data member QUuid Qt3DRender::QShaderNode::m_uuid
extern "C" Q_DECL_EXPORT
QUuid *ritual_get_10Qt3DRender11QShaderNode6m_uuid(
    Qt3DRender::QShaderNode *self) {
  return &self->m_uuid;
}

//  writes the data member QUuid Qt3DRender::QShaderNode::m_uuid
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender11QShaderNode6m_uuid(
    Qt3DRender::QShaderNode *self,
    const QUuid *value) {
  self->m_uuid = *value;
}

//  reads the data member QStringList Qt3DRender::QShaderNode::m_layers
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender11QShaderNode8m_layers(
    Qt3DRender::QShaderNode *self) {
  return &self->m_layers;
}

//  writes the data member QStringList Qt3DRender::QShaderNode::m_layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender11QShaderNode8m_layers(
    Qt3DRender::QShaderNode *self,
    const QList<QString> *value) {
  self->m_layers = *value;
}

//  reads the data member QList<QShaderNodePort>
//      Qt3DRender::QShaderNode::m_ports
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderNodePort> *ritual_get_10Qt3DRender11QShaderNode7m_ports(
    Qt3DRender::QShaderNode *self) {
  return &self->m_ports;
}

//  writes the data member QList<QShaderNodePort>
//      Qt3DRender::QShaderNode::m_ports
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender11QShaderNode7m_ports(
    Qt3DRender::QShaderNode *self,
    const QList<Qt3DRender::QShaderNodePort> *value) {
  self->m_ports = *value;
}

//  reads the data member QHash<QString, QVariant>
//      Qt3DRender::QShaderNode::m_parameters
extern "C" Q_DECL_EXPORT
QHash<QString, QVariant> *ritual_get_10Qt3DRender11QShaderNode12m_parameters(
    Qt3DRender::QShaderNode *self) {
  return &self->m_parameters;
}

//  writes the data member QHash<QString, QVariant>
//      Qt3DRender::QShaderNode::m_parameters
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender11QShaderNode12m_parameters(
    Qt3DRender::QShaderNode *self,
    const QHash<QString, QVariant> *value) {
  self->m_parameters = *value;
}

//  QList<Qt3DRender::QShaderNode>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderNode> *ritual_list_make_Qt3DRender__QShaderNode() {
  return new QList<Qt3DRender::QShaderNode>();
}

//  void QList<Qt3DRender::QShaderNode>::append(const Qt3DRender::QShaderNode
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QShaderNode(
    QList<Qt3DRender::QShaderNode> *self,
    const Qt3DRender::QShaderNode *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::QShaderNode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QShaderNode(
    const QList<Qt3DRender::QShaderNode> *self) {
  return self->size();
}

//  const Qt3DRender::QShaderNode
//      &QList<Qt3DRender::QShaderNode>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode *ritual_list_at_Qt3DRender__QShaderNode(
    const QList<Qt3DRender::QShaderNode> *self,
    long long index) {
  return new Qt3DRender::QShaderNode(self->at(index));
}

//  QList<Qt3DRender::QShaderNode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QShaderNode(
    QList<Qt3DRender::QShaderNode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderNode() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderNode>());
}

//  the QMetaType of QList<Qt3DRender::QShaderNode>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QShaderNode() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QShaderNode>>());
}

//  the QMetaSequence of QList<Qt3DRender::QShaderNode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QShaderNode() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QShaderNode>>());
}
