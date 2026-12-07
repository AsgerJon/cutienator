//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode()
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::ObjectTreeNode *ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeC1Ev() {
  return new QDBusConnectionPrivate::ObjectTreeNode();
}

//  QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode(const QString &n)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::ObjectTreeNode *ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeC1ERK7QString(
    const QString *n) {
  return new QDBusConnectionPrivate::ObjectTreeNode(*n);
}

//  bool QDBusConnectionPrivate::ObjectTreeNode::operator<(const QString
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QDBusConnectionPrivate14ObjectTreeNodeltERK7QString(
    const QDBusConnectionPrivate::ObjectTreeNode *self,
    const QString *other) {
  return self->operator<(*other);
}

//  bool QDBusConnectionPrivate::ObjectTreeNode::operator<(QStringView other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QDBusConnectionPrivate14ObjectTreeNodeltE11QStringView(
    const QDBusConnectionPrivate::ObjectTreeNode *self,
    const QString *other) {
  return self->operator<(QStringView(*other));
}

//  bool QDBusConnectionPrivate::ObjectTreeNode::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QDBusConnectionPrivate14ObjectTreeNode8isActiveEv(
    const QDBusConnectionPrivate::ObjectTreeNode *self) {
  return self->isActive();
}

//  QDBusConnectionPrivate::ObjectTreeNode::~ObjectTreeNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeD1Ev(
    QDBusConnectionPrivate::ObjectTreeNode *self) {
  delete self;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)
#include <QtCore/qlist.h>

//  QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode(const
//      QDBusConnectionPrivate::ObjectTreeNode &other)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::ObjectTreeNode *ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeC1ERKS0_(
    const QDBusConnectionPrivate::ObjectTreeNode *other) {
  return new QDBusConnectionPrivate::ObjectTreeNode(*other);
}

//  reads the data member QString
//      QDBusConnectionPrivate::ObjectTreeNode::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate14ObjectTreeNode4name(
    QDBusConnectionPrivate::ObjectTreeNode *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QDBusConnectionPrivate::ObjectTreeNode::name
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate14ObjectTreeNode4name(
    QDBusConnectionPrivate::ObjectTreeNode *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString
//      QDBusConnectionPrivate::ObjectTreeNode::interfaceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate14ObjectTreeNode13interfaceName(
    QDBusConnectionPrivate::ObjectTreeNode *self) {
  return new QString(self->interfaceName);
}

//  writes the data member QString
//      QDBusConnectionPrivate::ObjectTreeNode::interfaceName
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate14ObjectTreeNode13interfaceName(
    QDBusConnectionPrivate::ObjectTreeNode *self,
    const QString *value) {
  self->interfaceName = *value;
}

//  reads the data member QDBusConnection::RegisterOptions
//      QDBusConnectionPrivate::ObjectTreeNode::flags
extern "C" Q_DECL_EXPORT
int ritual_get_22QDBusConnectionPrivate14ObjectTreeNode5flags(
    QDBusConnectionPrivate::ObjectTreeNode *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QDBusConnection::RegisterOptions
//      QDBusConnectionPrivate::ObjectTreeNode::flags
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate14ObjectTreeNode5flags(
    QDBusConnectionPrivate::ObjectTreeNode *self,
    int value) {
  self->flags = QFlags<QDBusConnection::RegisterOption>::fromInt(value);
}

//  reads the data member DataList
//      QDBusConnectionPrivate::ObjectTreeNode::children
extern "C" Q_DECL_EXPORT
QList<QDBusConnectionPrivate::ObjectTreeNode> *ritual_get_22QDBusConnectionPrivate14ObjectTreeNode8children(
    QDBusConnectionPrivate::ObjectTreeNode *self) {
  return &self->children;
}

//  writes the data member DataList
//      QDBusConnectionPrivate::ObjectTreeNode::children
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate14ObjectTreeNode8children(
    QDBusConnectionPrivate::ObjectTreeNode *self,
    const QList<QDBusConnectionPrivate::ObjectTreeNode> *value) {
  self->children = *value;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  the QMetaType of QDBusConnectionPrivate::ObjectTreeNode, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusConnectionPrivate_ObjectTreeNode() {
  return new QMetaType(QMetaType::fromType<QDBusConnectionPrivate::ObjectTreeNode>());
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)
