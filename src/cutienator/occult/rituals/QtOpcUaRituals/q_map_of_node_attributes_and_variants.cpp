//  Written by hand on 2026-12-07, whole: the rituals of Qt's map
//  'QMap<QOpcUa::NodeAttribute, QVariant>', which Qt names
//  'QOpcUaNode::AttributeMap' and 'QMap[QOpcUa.NodeAttribute, QVariant]'
//  gives, for QOpcUaNode.writeAttributes. Qt declares the enum in its
//  namespace 'QOpcUa' and in no class, so no ritual file of a class holds
//  them: RitualGenerator's MapExpert writes the rituals of a map with an
//  enum for its keys into the ritual file of the class declaring the
//  enum. These are its rituals in that shape. A key crosses as its
//  number, an 'int', which C++ keeps the 'enum class NodeAttribute' in; a
//  value as the address of a QVariant, and one given back is a copy made
//  for Python.
#include <QtOpcUa/qopcuatype.h>
#include <QtCore/qmap.h>
#include <QtCore/qvariant.h>
#include <iterator>

//  QMap<QOpcUa::NodeAttribute, QVariant>: QMap()
extern "C" Q_DECL_EXPORT
QMap<QOpcUa::NodeAttribute, QVariant> *ritual_cute_attribute_map_make() {
  return new QMap<QOpcUa::NodeAttribute, QVariant>();
}

//  the QMetaType of QMap<QOpcUa::NodeAttribute, QVariant>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_attribute_map_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QMap<QOpcUa::NodeAttribute, QVariant>>());
}

//  the QMetaAssociation of QMap<QOpcUa::NodeAttribute, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_cute_attribute_map_meta_association() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<
      QMap<QOpcUa::NodeAttribute, QVariant>>());
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_attribute_map_put(
    QMap<QOpcUa::NodeAttribute, QVariant> *self,
    int key,
    const QVariant *value) {
  self->insert(static_cast<QOpcUa::NodeAttribute>(key), *value);
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_attribute_map_size(
    const QMap<QOpcUa::NodeAttribute, QVariant> *self) {
  return self->size();
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_cute_attribute_map_key(
    const QMap<QOpcUa::NodeAttribute, QVariant> *self,
    long long index) {
  return static_cast<int>(*std::next(self->keyBegin(), index));
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_attribute_map_value(
    const QMap<QOpcUa::NodeAttribute, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_attribute_map_has(
    const QMap<QOpcUa::NodeAttribute, QVariant> *self,
    int key) {
  return self->contains(static_cast<QOpcUa::NodeAttribute>(key));
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_attribute_map_get(
    const QMap<QOpcUa::NodeAttribute, QVariant> *self,
    int key) {
  return new QVariant(self->value(static_cast<QOpcUa::NodeAttribute>(key)));
}

//  QMap<QOpcUa::NodeAttribute, QVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_cute_attribute_map_drop(
    QMap<QOpcUa::NodeAttribute, QVariant> *self) {
  delete self;
}
