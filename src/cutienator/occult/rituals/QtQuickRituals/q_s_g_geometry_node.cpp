//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgnode.h>
#include <cstring>

//  A QSGGeometryNode that Python can take functions over in. Every QSGGeometryNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGGeometryNodeCall0)(const void *, int *);
typedef void (*CuteQSGGeometryNodeCall1)(const void *, int *);
class CuteQSGGeometryNode : public QSGGeometryNode {
public:
  using QSGGeometryNode::QSGGeometryNode;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QSGNode16isSubtreeBlockedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QSGNode10preprocessEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  bool QSGNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSGGeometryNodeCall0 call = reinterpret_cast<CuteQSGGeometryNodeCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSGGeometryNodeCall1 call = reinterpret_cast<CuteQSGGeometryNodeCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGGeometryNode::QSGGeometryNode()
extern "C" Q_DECL_EXPORT
QSGGeometryNode *ritual_ZN15QSGGeometryNodeC1Ev() {
  return new CuteQSGGeometryNode();
}

//  QSGGeometryNode::~QSGGeometryNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGGeometryNodeD1Ev(QSGGeometryNode *self) {
  delete self;
}

//  void QSGGeometryNode::setMaterial(QSGMaterial *material)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGGeometryNode11setMaterialEP11QSGMaterial(
    QSGGeometryNode *self,
    QSGMaterial *material) {
  self->setMaterial(material);
}

//  QSGMaterial *QSGGeometryNode::material() const
extern "C" Q_DECL_EXPORT
QSGMaterial *ritual_ZNK15QSGGeometryNode8materialEv(
    const QSGGeometryNode *self) {
  return self->material();
}

//  void QSGGeometryNode::setOpaqueMaterial(QSGMaterial *material)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGGeometryNode17setOpaqueMaterialEP11QSGMaterial(
    QSGGeometryNode *self,
    QSGMaterial *material) {
  self->setOpaqueMaterial(material);
}

//  QSGMaterial *QSGGeometryNode::opaqueMaterial() const
extern "C" Q_DECL_EXPORT
QSGMaterial *ritual_ZNK15QSGGeometryNode14opaqueMaterialEv(
    const QSGGeometryNode *self) {
  return self->opaqueMaterial();
}

//  QSGMaterial *QSGGeometryNode::activeMaterial() const
extern "C" Q_DECL_EXPORT
QSGMaterial *ritual_ZNK15QSGGeometryNode14activeMaterialEv(
    const QSGGeometryNode *self) {
  return self->activeMaterial();
}

//  void QSGGeometryNode::setRenderOrder(int order)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGGeometryNode14setRenderOrderEi(
    QSGGeometryNode *self,
    int order) {
  self->setRenderOrder(order);
}

//  int QSGGeometryNode::renderOrder() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSGGeometryNode11renderOrderEv(const QSGGeometryNode *self) {
  return self->renderOrder();
}

//  void QSGGeometryNode::setInheritedOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGGeometryNode19setInheritedOpacityEd(
    QSGGeometryNode *self,
    qreal opacity) {
  self->setInheritedOpacity(opacity);
}

//  qreal QSGGeometryNode::inheritedOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QSGGeometryNode16inheritedOpacityEv(
    const QSGGeometryNode *self) {
  return self->inheritedOpacity();
}

//  QSGGeometryNode::QSGGeometryNode(QSGGeometryNodePrivate &dd)
extern "C" Q_DECL_EXPORT
QSGGeometryNode *ritual_ZN15QSGGeometryNodeC1ER22QSGGeometryNodePrivate(
    QSGGeometryNodePrivate *dd) {
  return new CuteQSGGeometryNode(*dd);
}

//  a Python function taken by a CuteQSGGeometryNode, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGGeometryNode(
    QSGGeometryNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGGeometryNode *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QSGGeometryNode::m_render_order
extern "C" Q_DECL_EXPORT
int ritual_get_15QSGGeometryNode14m_render_order(QSGGeometryNode *self) {
  return self->m_render_order;
}

//  writes the data member int QSGGeometryNode::m_render_order
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGGeometryNode14m_render_order(
    QSGGeometryNode *self,
    int value) {
  self->m_render_order = value;
}

//  reads the data member QSGMaterial * QSGGeometryNode::m_material
extern "C" Q_DECL_EXPORT
QSGMaterial *ritual_get_15QSGGeometryNode10m_material(
    QSGGeometryNode *self) {
  return self->m_material;
}

//  writes the data member QSGMaterial * QSGGeometryNode::m_material
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGGeometryNode10m_material(
    QSGGeometryNode *self,
    QSGMaterial *value) {
  self->m_material = value;
}

//  reads the data member QSGMaterial * QSGGeometryNode::m_opaque_material
extern "C" Q_DECL_EXPORT
QSGMaterial *ritual_get_15QSGGeometryNode17m_opaque_material(
    QSGGeometryNode *self) {
  return self->m_opaque_material;
}

//  writes the data member QSGMaterial * QSGGeometryNode::m_opaque_material
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGGeometryNode17m_opaque_material(
    QSGGeometryNode *self,
    QSGMaterial *value) {
  self->m_opaque_material = value;
}

//  reads the data member qreal QSGGeometryNode::m_opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSGGeometryNode9m_opacity(QSGGeometryNode *self) {
  return self->m_opacity;
}

//  writes the data member qreal QSGGeometryNode::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGGeometryNode9m_opacity(
    QSGGeometryNode *self,
    qreal value) {
  self->m_opacity = value;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int, QSGGeometryNode
//  *>, which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QSGGeometryNode *>: QHash<int, QSGGeometryNode *>()
extern "C" Q_DECL_EXPORT
QHash<int, QSGGeometryNode *> *ritual_map_make_QHash_int_QSGGeometryNode_ptr() {
  return new QHash<int, QSGGeometryNode *>();
}

//  QHash<int, QSGGeometryNode *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QSGGeometryNode_ptr(
    QHash<int, QSGGeometryNode *> *self,
    int key,
    QSGGeometryNode *value) {
  self->insert(key, value);
}

//  QHash<int, QSGGeometryNode *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QSGGeometryNode_ptr(
    const QHash<int, QSGGeometryNode *> *self) {
  return self->size();
}

//  QHash<int, QSGGeometryNode *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QSGGeometryNode_ptr(
    const QHash<int, QSGGeometryNode *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QSGGeometryNode *>: the value at a place
extern "C" Q_DECL_EXPORT
QSGGeometryNode *ritual_map_value_QHash_int_QSGGeometryNode_ptr(
    const QHash<int, QSGGeometryNode *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, QSGGeometryNode *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QSGGeometryNode_ptr(
    const QHash<int, QSGGeometryNode *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QSGGeometryNode *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSGGeometryNode *ritual_map_get_QHash_int_QSGGeometryNode_ptr(
    const QHash<int, QSGGeometryNode *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, QSGGeometryNode *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QSGGeometryNode_ptr(QHash<int, QSGGeometryNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometryNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometryNode() {
  return new QMetaType(QMetaType::fromType<QSGGeometryNode>());
}

//  the QMetaType of QHash<int, QSGGeometryNode *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QSGGeometryNode_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, QSGGeometryNode *>>());
}

//  the QMetaAssociation of QHash<int, QSGGeometryNode *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QSGGeometryNode_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QSGGeometryNode *>>());
}
