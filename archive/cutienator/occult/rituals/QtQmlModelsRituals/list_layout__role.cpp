//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistmodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistmodel_p_p.h>
#include <QtQmlModels/private/qqmllistmodelworkeragent_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtQml/private/qqmlcustomparser_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljsengine_p.h>
#include <QtQml/private/qqmllistwrapper_p.h>
#include <QtQml/private/qqmlnotifier_p.h>
#include <QtQml/private/qqmlopenmetaobject_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/private/qv4dateobject_p.h>
#include <QtQml/private/qv4lookup_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4objectiterator_p.h>
#include <QtQml/private/qv4qmlcontext_p.h>
#include <QtQml/private/qv4sequenceobject_p.h>
#include <QtQml/private/qv4urlobject_p.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/qdebug.h>
#include <QtCore/qstack.h>
#include <QtCore/QXmlStreamReader>
#include <QtCore/qdatetime.h>
#include <QtCore/QScopedValueRollback>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 156, as _ZN10ListLayoutC1EPKS_
inline ListLayout::ListLayout(const ListLayout *other) : currentBlock(0), currentBlockOffset(0)
{
    const int otherRolesCount = other->roles.size();
    roles.reserve(otherRolesCount);
    for (int i=0 ; i < otherRolesCount; ++i) {
        Role *role = new Role(other->roles[i]);
        roles.append(role);
        roleHash.insert(role->name, role);
    }
    currentBlockOffset = other->currentBlockOffset;
    currentBlock = other->currentBlock;
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 169, as _ZN10ListLayoutD1Ev
inline ListLayout::~ListLayout()
{
    qDeleteAll(roles);
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 189, as _ZN10ListLayout4RoleC1EPKS0_
inline ListLayout::Role::Role(const Role *other)
{
    name = other->name;
    type = other->type;
    blockIndex = other->blockIndex;
    blockOffset = other->blockOffset;
    index = other->index;
    if (other->subLayout)
        subLayout = new ListLayout(other->subLayout);
    else
        subLayout = nullptr;
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 202, as _ZN10ListLayout4RoleD1Ev
inline ListLayout::Role::~Role()
{
    delete subLayout;
}
//  -----------------------------------------------------------------------

//  ListLayout::Role::Role()
extern "C" Q_DECL_EXPORT
ListLayout::Role *ritual_ZN10ListLayout4RoleC1Ev() {
  return new ListLayout::Role();
}

//  ListLayout::Role::Role(const Role *other)
extern "C" Q_DECL_EXPORT
ListLayout::Role *ritual_ZN10ListLayout4RoleC1EPKS0_(
    const ListLayout::Role *other) {
  return new ListLayout::Role(other);
}

//  ListLayout::Role::~Role()
extern "C" Q_DECL_EXPORT
void ritual_ZN10ListLayout4RoleD1Ev(ListLayout::Role *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  ListLayout::Role::Role(const ListLayout::Role &other)
extern "C" Q_DECL_EXPORT
ListLayout::Role *ritual_ZN10ListLayout4RoleC1ERKS0_(
    const ListLayout::Role *other) {
  return new ListLayout::Role(*other);
}

//  reads the data member QString ListLayout::Role::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10ListLayout4Role4name(ListLayout::Role *self) {
  return new QString(self->name);
}

//  writes the data member QString ListLayout::Role::name
extern "C" Q_DECL_EXPORT
void ritual_set_10ListLayout4Role4name(
    ListLayout::Role *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member DataType ListLayout::Role::type
extern "C" Q_DECL_EXPORT
ListLayout::Role::DataType ritual_get_10ListLayout4Role4type(
    ListLayout::Role *self) {
  return self->type;
}

//  writes the data member DataType ListLayout::Role::type
extern "C" Q_DECL_EXPORT
void ritual_set_10ListLayout4Role4type(
    ListLayout::Role *self,
    ListLayout::Role::DataType value) {
  self->type = value;
}

//  reads the data member int ListLayout::Role::blockIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10ListLayout4Role10blockIndex(ListLayout::Role *self) {
  return self->blockIndex;
}

//  writes the data member int ListLayout::Role::blockIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10ListLayout4Role10blockIndex(
    ListLayout::Role *self,
    int value) {
  self->blockIndex = value;
}

//  reads the data member int ListLayout::Role::blockOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10ListLayout4Role11blockOffset(ListLayout::Role *self) {
  return self->blockOffset;
}

//  writes the data member int ListLayout::Role::blockOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10ListLayout4Role11blockOffset(
    ListLayout::Role *self,
    int value) {
  self->blockOffset = value;
}

//  reads the data member int ListLayout::Role::index
extern "C" Q_DECL_EXPORT
int ritual_get_10ListLayout4Role5index(ListLayout::Role *self) {
  return self->index;
}

//  writes the data member int ListLayout::Role::index
extern "C" Q_DECL_EXPORT
void ritual_set_10ListLayout4Role5index(ListLayout::Role *self, int value) {
  self->index = value;
}

//  reads the data member ListLayout * ListLayout::Role::subLayout
extern "C" Q_DECL_EXPORT
ListLayout *ritual_get_10ListLayout4Role9subLayout(ListLayout::Role *self) {
  return self->subLayout;
}

//  writes the data member ListLayout * ListLayout::Role::subLayout
extern "C" Q_DECL_EXPORT
void ritual_set_10ListLayout4Role9subLayout(
    ListLayout::Role *self,
    ListLayout *value) {
  self->subLayout = value;
}

//  QList<ListLayout::Role *>::QList()
extern "C" Q_DECL_EXPORT
QList<ListLayout::Role *> *ritual_list_make_ListLayout__Role_ptr() {
  return new QList<ListLayout::Role *>();
}

//  void QList<ListLayout::Role *>::append(const ListLayout::Role * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_ListLayout__Role_ptr(
    QList<ListLayout::Role *> *self,
    ListLayout::Role *element) {
  self->append(element);
}

//  qsizetype QList<ListLayout::Role *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_ListLayout__Role_ptr(
    const QList<ListLayout::Role *> *self) {
  return self->size();
}

//  const ListLayout::Role * &QList<ListLayout::Role *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
ListLayout::Role *ritual_list_at_ListLayout__Role_ptr(
    const QList<ListLayout::Role *> *self,
    long long index) {
  return self->at(index);
}

//  QList<ListLayout::Role *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_ListLayout__Role_ptr(QList<ListLayout::Role *> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)

//  the QMetaType of ListLayout::Role, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ListLayout_Role() {
  return new QMetaType(QMetaType::fromType<ListLayout::Role>());
}

//  the QMetaType of QList<ListLayout::Role *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_ListLayout__Role_ptr() {
  return new QMetaType(QMetaType::fromType<QList<ListLayout::Role *>>());
}

//  the QMetaSequence of QList<ListLayout::Role *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_ListLayout__Role_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<ListLayout::Role *>>());
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)
