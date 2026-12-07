//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGSceneDesc::Node::Node(QByteArray name, Node::Type type,
//      Node::RuntimeType rt)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node *ritual_ZN13QSSGSceneDesc4NodeC1E10QByteArrayNS0_4TypeEN21QSSGRenderGraphObject4TypeE(
    const QByteArray *name,
    QSSGSceneDesc::Node::Type type,
    QSSGSceneDesc::Node::RuntimeType rt) {
  return new QSSGSceneDesc::Node(*name, type, rt);
}

//  QSSGSceneDesc::Node::Node(Node::Type type, Node::RuntimeType rt)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node *ritual_ZN13QSSGSceneDesc4NodeC1ENS0_4TypeEN21QSSGRenderGraphObject4TypeE(
    QSSGSceneDesc::Node::Type type,
    QSSGSceneDesc::Node::RuntimeType rt) {
  return new QSSGSceneDesc::Node(type, rt);
}

//  QSSGSceneDesc::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc4NodeD1Ev(QSSGSceneDesc::Node *self) {
  delete self;
}

//  void QSSGSceneDesc::Node::cleanupChildren()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc4Node15cleanupChildrenEv(
    QSSGSceneDesc::Node *self) {
  self->cleanupChildren();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGSceneDesc::Node::Node(const QSSGSceneDesc::Node &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node *ritual_ZN13QSSGSceneDesc4NodeC1ERKS0_(
    const QSSGSceneDesc::Node *other) {
  return new QSSGSceneDesc::Node(*other);
}

//  reads the data member QByteArray QSSGSceneDesc::Node::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QSSGSceneDesc4Node4name(QSSGSceneDesc::Node *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGSceneDesc::Node::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node4name(
    QSSGSceneDesc::Node *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member Scene * QSSGSceneDesc::Node::scene
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Scene *ritual_get_13QSSGSceneDesc4Node5scene(
    QSSGSceneDesc::Node *self) {
  return self->scene;
}

//  writes the data member Scene * QSSGSceneDesc::Node::scene
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node5scene(
    QSSGSceneDesc::Node *self,
    QSSGSceneDesc::Scene *value) {
  self->scene = value;
}

//  reads the data member QObject * QSSGSceneDesc::Node::obj
extern "C" Q_DECL_EXPORT
QObject *ritual_get_13QSSGSceneDesc4Node3obj(QSSGSceneDesc::Node *self) {
  return self->obj;
}

//  writes the data member QObject * QSSGSceneDesc::Node::obj
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node3obj(
    QSSGSceneDesc::Node *self,
    QObject *value) {
  self->obj = value;
}

//  reads the data member ChildList QSSGSceneDesc::Node::children
extern "C" Q_DECL_EXPORT
QList<QSSGSceneDesc::Node *> *ritual_get_13QSSGSceneDesc4Node8children(
    QSSGSceneDesc::Node *self) {
  return &self->children;
}

//  writes the data member ChildList QSSGSceneDesc::Node::children
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node8children(
    QSSGSceneDesc::Node *self,
    const QList<QSSGSceneDesc::Node *> *value) {
  self->children = *value;
}

//  reads the data member PropertyList QSSGSceneDesc::Node::properties
extern "C" Q_DECL_EXPORT
QList<QSSGSceneDesc::Property *> *ritual_get_13QSSGSceneDesc4Node10properties(
    QSSGSceneDesc::Node *self) {
  return &self->properties;
}

//  writes the data member PropertyList QSSGSceneDesc::Node::properties
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node10properties(
    QSSGSceneDesc::Node *self,
    const QList<QSSGSceneDesc::Property *> *value) {
  self->properties = *value;
}

//  reads the data member quint16 QSSGSceneDesc::Node::id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_13QSSGSceneDesc4Node2id(QSSGSceneDesc::Node *self) {
  return self->id;
}

//  writes the data member quint16 QSSGSceneDesc::Node::id
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node2id(
    QSSGSceneDesc::Node *self,
    quint16 value) {
  self->id = value;
}

//  reads the data member RuntimeType QSSGSceneDesc::Node::runtimeType
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node::RuntimeType ritual_get_13QSSGSceneDesc4Node11runtimeType(
    QSSGSceneDesc::Node *self) {
  return self->runtimeType;
}

//  writes the data member RuntimeType QSSGSceneDesc::Node::runtimeType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node11runtimeType(
    QSSGSceneDesc::Node *self,
    QSSGSceneDesc::Node::RuntimeType value) {
  self->runtimeType = value;
}

//  reads the data member Type QSSGSceneDesc::Node::nodeType
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node::Type ritual_get_13QSSGSceneDesc4Node8nodeType(
    QSSGSceneDesc::Node *self) {
  return self->nodeType;
}

//  writes the data member Type QSSGSceneDesc::Node::nodeType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Node8nodeType(
    QSSGSceneDesc::Node *self,
    QSSGSceneDesc::Node::Type value) {
  self->nodeType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Node, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Node() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Node>());
}
