//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgsoftwarerenderablenode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgsoftwarerenderablenode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qregion.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#include <QtCore/qlist.h>

//  QSGSoftwareRenderableNode::QSGSoftwareRenderableNode(NodeType type,
//      QSGNode *node)
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode *ritual_ZN25QSGSoftwareRenderableNodeC1ENS_8NodeTypeEP7QSGNode(
    QSGSoftwareRenderableNode::NodeType type,
    QSGNode *node) {
  return new QSGSoftwareRenderableNode(type, node);
}

//  QSGSoftwareRenderableNode::~QSGSoftwareRenderableNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNodeD1Ev(
    QSGSoftwareRenderableNode *self) {
  delete self;
}

//  void QSGSoftwareRenderableNode::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode6updateEv(
    QSGSoftwareRenderableNode *self) {
  self->update();
}

//  QRegion QSGSoftwareRenderableNode::renderNode(QPainter *painter, bool
//      forceOpaquePainting)
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZN25QSGSoftwareRenderableNode10renderNodeEP8QPainterb(
    QSGSoftwareRenderableNode *self,
    QPainter *painter,
    bool forceOpaquePainting) {
  return new QRegion(self->renderNode(painter, forceOpaquePainting));
}

//  QRect QSGSoftwareRenderableNode::boundingRectMin() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK25QSGSoftwareRenderableNode15boundingRectMinEv(
    const QSGSoftwareRenderableNode *self) {
  return new QRect(self->boundingRectMin());
}

//  QRect QSGSoftwareRenderableNode::boundingRectMax() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK25QSGSoftwareRenderableNode15boundingRectMaxEv(
    const QSGSoftwareRenderableNode *self) {
  return new QRect(self->boundingRectMax());
}

//  NodeType QSGSoftwareRenderableNode::type() const
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode::NodeType ritual_ZNK25QSGSoftwareRenderableNode4typeEv(
    const QSGSoftwareRenderableNode *self) {
  return self->type();
}

//  bool QSGSoftwareRenderableNode::isOpaque() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSGSoftwareRenderableNode8isOpaqueEv(
    const QSGSoftwareRenderableNode *self) {
  return self->isOpaque();
}

//  bool QSGSoftwareRenderableNode::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSGSoftwareRenderableNode7isDirtyEv(
    const QSGSoftwareRenderableNode *self) {
  return self->isDirty();
}

//  bool QSGSoftwareRenderableNode::isDirtyRegionEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSGSoftwareRenderableNode18isDirtyRegionEmptyEv(
    const QSGSoftwareRenderableNode *self) {
  return self->isDirtyRegionEmpty();
}

//  QSGNode *QSGSoftwareRenderableNode::handle() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK25QSGSoftwareRenderableNode6handleEv(
    const QSGSoftwareRenderableNode *self) {
  return self->handle();
}

//  void QSGSoftwareRenderableNode::setTransform(const QTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode12setTransformERK10QTransform(
    QSGSoftwareRenderableNode *self,
    const QTransform *transform) {
  self->setTransform(*transform);
}

//  void QSGSoftwareRenderableNode::setClipRegion(const QRegion &clipRegion,
//      bool hasClipRegion)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode13setClipRegionERK7QRegionb(
    QSGSoftwareRenderableNode *self,
    const QRegion *clipRegion,
    bool hasClipRegion) {
  self->setClipRegion(*clipRegion, hasClipRegion);
}

//  void QSGSoftwareRenderableNode::setOpacity(float opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode10setOpacityEf(
    QSGSoftwareRenderableNode *self,
    float opacity) {
  self->setOpacity(opacity);
}

//  QTransform QSGSoftwareRenderableNode::transform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK25QSGSoftwareRenderableNode9transformEv(
    const QSGSoftwareRenderableNode *self) {
  return new QTransform(self->transform());
}

//  QRegion QSGSoftwareRenderableNode::clipRegion() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK25QSGSoftwareRenderableNode10clipRegionEv(
    const QSGSoftwareRenderableNode *self) {
  return new QRegion(self->clipRegion());
}

//  float QSGSoftwareRenderableNode::opacity() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK25QSGSoftwareRenderableNode7opacityEv(
    const QSGSoftwareRenderableNode *self) {
  return self->opacity();
}

//  void QSGSoftwareRenderableNode::markGeometryDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode17markGeometryDirtyEv(
    QSGSoftwareRenderableNode *self) {
  self->markGeometryDirty();
}

//  void QSGSoftwareRenderableNode::markMaterialDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode17markMaterialDirtyEv(
    QSGSoftwareRenderableNode *self) {
  self->markMaterialDirty();
}

//  void QSGSoftwareRenderableNode::addDirtyRegion(const QRegion
//      &dirtyRegion, bool forceDirty)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode14addDirtyRegionERK7QRegionb(
    QSGSoftwareRenderableNode *self,
    const QRegion *dirtyRegion,
    bool forceDirty) {
  self->addDirtyRegion(*dirtyRegion, forceDirty);
}

//  void QSGSoftwareRenderableNode::subtractDirtyRegion(const QRegion
//      &dirtyRegion)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSGSoftwareRenderableNode19subtractDirtyRegionERK7QRegion(
    QSGSoftwareRenderableNode *self,
    const QRegion *dirtyRegion) {
  self->subtractDirtyRegion(*dirtyRegion);
}

//  QRegion QSGSoftwareRenderableNode::previousDirtyRegion(bool wasRemoved)
//      const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK25QSGSoftwareRenderableNode19previousDirtyRegionEb(
    const QSGSoftwareRenderableNode *self,
    bool wasRemoved) {
  return new QRegion(self->previousDirtyRegion(wasRemoved));
}

//  QRegion QSGSoftwareRenderableNode::dirtyRegion() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK25QSGSoftwareRenderableNode11dirtyRegionEv(
    const QSGSoftwareRenderableNode *self) {
  return new QRegion(self->dirtyRegion());
}

//  QList<QSGSoftwareRenderableNode *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGSoftwareRenderableNode *> *ritual_list_make_QSGSoftwareRenderableNode_ptr() {
  return new QList<QSGSoftwareRenderableNode *>();
}

//  void QList<QSGSoftwareRenderableNode *>::append(const
//      QSGSoftwareRenderableNode * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGSoftwareRenderableNode_ptr(
    QList<QSGSoftwareRenderableNode *> *self,
    QSGSoftwareRenderableNode *element) {
  self->append(element);
}

//  qsizetype QList<QSGSoftwareRenderableNode *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGSoftwareRenderableNode_ptr(
    const QList<QSGSoftwareRenderableNode *> *self) {
  return self->size();
}

//  const QSGSoftwareRenderableNode * &QList<QSGSoftwareRenderableNode
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode *ritual_list_at_QSGSoftwareRenderableNode_ptr(
    const QList<QSGSoftwareRenderableNode *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSGSoftwareRenderableNode *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGSoftwareRenderableNode_ptr(
    QList<QSGSoftwareRenderableNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGSoftwareRenderableNode::QSGSoftwareRenderableNode(const
//      QSGSoftwareRenderableNode &other)
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode *ritual_ZN25QSGSoftwareRenderableNodeC1ERKS_(
    const QSGSoftwareRenderableNode *other) {
  return new QSGSoftwareRenderableNode(*other);
}

//  reads the data member const NodeType
//      QSGSoftwareRenderableNode::m_nodeType
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode::NodeType ritual_get_25QSGSoftwareRenderableNode10m_nodeType(
    QSGSoftwareRenderableNode *self) {
  return self->m_nodeType;
}

//  reads the data member bool QSGSoftwareRenderableNode::m_isOpaque
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSGSoftwareRenderableNode10m_isOpaque(
    QSGSoftwareRenderableNode *self) {
  return self->m_isOpaque;
}

//  writes the data member bool QSGSoftwareRenderableNode::m_isOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode10m_isOpaque(
    QSGSoftwareRenderableNode *self,
    bool value) {
  self->m_isOpaque = value;
}

//  reads the data member bool QSGSoftwareRenderableNode::m_isDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSGSoftwareRenderableNode9m_isDirty(
    QSGSoftwareRenderableNode *self) {
  return self->m_isDirty;
}

//  writes the data member bool QSGSoftwareRenderableNode::m_isDirty
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode9m_isDirty(
    QSGSoftwareRenderableNode *self,
    bool value) {
  self->m_isDirty = value;
}

//  reads the data member QRegion QSGSoftwareRenderableNode::m_dirtyRegion
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_25QSGSoftwareRenderableNode13m_dirtyRegion(
    QSGSoftwareRenderableNode *self) {
  return &self->m_dirtyRegion;
}

//  writes the data member QRegion QSGSoftwareRenderableNode::m_dirtyRegion
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode13m_dirtyRegion(
    QSGSoftwareRenderableNode *self,
    const QRegion *value) {
  self->m_dirtyRegion = *value;
}

//  reads the data member QRegion
//      QSGSoftwareRenderableNode::m_previousDirtyRegion
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_25QSGSoftwareRenderableNode21m_previousDirtyRegion(
    QSGSoftwareRenderableNode *self) {
  return &self->m_previousDirtyRegion;
}

//  writes the data member QRegion
//      QSGSoftwareRenderableNode::m_previousDirtyRegion
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode21m_previousDirtyRegion(
    QSGSoftwareRenderableNode *self,
    const QRegion *value) {
  self->m_previousDirtyRegion = *value;
}

//  reads the data member QTransform QSGSoftwareRenderableNode::m_transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_25QSGSoftwareRenderableNode11m_transform(
    QSGSoftwareRenderableNode *self) {
  return &self->m_transform;
}

//  writes the data member QTransform QSGSoftwareRenderableNode::m_transform
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode11m_transform(
    QSGSoftwareRenderableNode *self,
    const QTransform *value) {
  self->m_transform = *value;
}

//  reads the data member QRegion QSGSoftwareRenderableNode::m_clipRegion
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_25QSGSoftwareRenderableNode12m_clipRegion(
    QSGSoftwareRenderableNode *self) {
  return &self->m_clipRegion;
}

//  writes the data member QRegion QSGSoftwareRenderableNode::m_clipRegion
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode12m_clipRegion(
    QSGSoftwareRenderableNode *self,
    const QRegion *value) {
  self->m_clipRegion = *value;
}

//  reads the data member bool QSGSoftwareRenderableNode::m_hasClipRegion
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSGSoftwareRenderableNode15m_hasClipRegion(
    QSGSoftwareRenderableNode *self) {
  return self->m_hasClipRegion;
}

//  writes the data member bool QSGSoftwareRenderableNode::m_hasClipRegion
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode15m_hasClipRegion(
    QSGSoftwareRenderableNode *self,
    bool value) {
  self->m_hasClipRegion = value;
}

//  reads the data member float QSGSoftwareRenderableNode::m_opacity
extern "C" Q_DECL_EXPORT
float ritual_get_25QSGSoftwareRenderableNode9m_opacity(
    QSGSoftwareRenderableNode *self) {
  return self->m_opacity;
}

//  writes the data member float QSGSoftwareRenderableNode::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode9m_opacity(
    QSGSoftwareRenderableNode *self,
    float value) {
  self->m_opacity = value;
}

//  reads the data member QRect QSGSoftwareRenderableNode::m_boundingRectMin
extern "C" Q_DECL_EXPORT
QRect *ritual_get_25QSGSoftwareRenderableNode17m_boundingRectMin(
    QSGSoftwareRenderableNode *self) {
  return &self->m_boundingRectMin;
}

//  writes the data member QRect QSGSoftwareRenderableNode::m_boundingRectMin
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode17m_boundingRectMin(
    QSGSoftwareRenderableNode *self,
    const QRect *value) {
  self->m_boundingRectMin = *value;
}

//  reads the data member QRect QSGSoftwareRenderableNode::m_boundingRectMax
extern "C" Q_DECL_EXPORT
QRect *ritual_get_25QSGSoftwareRenderableNode17m_boundingRectMax(
    QSGSoftwareRenderableNode *self) {
  return &self->m_boundingRectMax;
}

//  writes the data member QRect QSGSoftwareRenderableNode::m_boundingRectMax
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode17m_boundingRectMax(
    QSGSoftwareRenderableNode *self,
    const QRect *value) {
  self->m_boundingRectMax = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member RenderableNodeHandle
//      QSGSoftwareRenderableNode::m_handle
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode::RenderableNodeHandle *ritual_get_25QSGSoftwareRenderableNode8m_handle(
    QSGSoftwareRenderableNode *self) {
  return &self->m_handle;
}

//  writes the data member RenderableNodeHandle
//      QSGSoftwareRenderableNode::m_handle
extern "C" Q_DECL_EXPORT
void ritual_set_25QSGSoftwareRenderableNode8m_handle(
    QSGSoftwareRenderableNode *self,
    const QSGSoftwareRenderableNode::RenderableNodeHandle *value) {
  self->m_handle = *value;
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: QHash<QSGNode *,
//      QSGSoftwareRenderableNode *>()
extern "C" Q_DECL_EXPORT
QHash<QSGNode *, QSGSoftwareRenderableNode *> *ritual_map_make_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr() {
  return new QHash<QSGNode *, QSGSoftwareRenderableNode *>();
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    QHash<QSGNode *, QSGSoftwareRenderableNode *> *self,
    QSGNode *key,
    QSGSoftwareRenderableNode *value) {
  self->insert(key, value);
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    const QHash<QSGNode *, QSGSoftwareRenderableNode *> *self) {
  return self->size();
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: the key at a place
extern "C" Q_DECL_EXPORT
QSGNode *ritual_map_key_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    const QHash<QSGNode *, QSGSoftwareRenderableNode *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: the value at a place
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode *ritual_map_value_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    const QHash<QSGNode *, QSGSoftwareRenderableNode *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    const QHash<QSGNode *, QSGSoftwareRenderableNode *> *self,
    QSGNode *key) {
  return self->contains(key);
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNode *ritual_map_get_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    const QHash<QSGNode *, QSGSoftwareRenderableNode *> *self,
    QSGNode *key) {
  return self->value(key);
}

//  QHash<QSGNode *, QSGSoftwareRenderableNode *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr(
    QHash<QSGNode *, QSGSoftwareRenderableNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGSoftwareRenderableNode, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGSoftwareRenderableNode() {
  return new QMetaType(QMetaType::fromType<QSGSoftwareRenderableNode>());
}

//  the QMetaType of QList<QSGSoftwareRenderableNode *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGSoftwareRenderableNode_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSGSoftwareRenderableNode *>>());
}

//  the QMetaSequence of QList<QSGSoftwareRenderableNode *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGSoftwareRenderableNode_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGSoftwareRenderableNode *>>());
}

//  the QMetaType of QHash<QSGNode *, QSGSoftwareRenderableNode *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QSGNode *, QSGSoftwareRenderableNode *>>());
}

//  the QMetaAssociation of QHash<QSGNode *, QSGSoftwareRenderableNode *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSGNode *, QSGSoftwareRenderableNode *>>());
}
