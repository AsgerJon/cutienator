//  Written by dev_tooling.RitualGenerator from the records of QtLabsQmlModel
//  s/6.12.0/QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/qtlabsqmlmodelsexports.h>
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/QtLabsQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlengine.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtdeclarative/src/labs/models/qqmlabstractcolumnmodel.cpp, line 230, as _ZN23QQmlAbstractColumnModel18ColumnRoleMetadataC1Ev
inline QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata()
    = default;

//  from ../qtdeclarative/src/labs/models/qqmlabstractcolumnmodel.cpp, line 233, as _ZN23QQmlAbstractColumnModel18ColumnRoleMetadataC1ENS_10ColumnRoleE7QStringiS2_
inline QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata(
    ColumnRole role, QString name, int type, QString typeName) :
    columnRole(role),
    name(std::move(name)),
    type(type),
    typeName(std::move(typeName))
{
}

//  from ../qtdeclarative/src/labs/models/qqmlabstractcolumnmodel.cpp, line 242, as _ZNK23QQmlAbstractColumnModel18ColumnRoleMetadata7isValidEv
inline bool QQmlAbstractColumnModel::ColumnRoleMetadata::isValid() const
{
    return !name.isEmpty();
}
//  -----------------------------------------------------------------------

//  QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata()
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel::ColumnRoleMetadata *ritual_ZN23QQmlAbstractColumnModel18ColumnRoleMetadataC1Ev() {
  return new QQmlAbstractColumnModel::ColumnRoleMetadata();
}

//  QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata(ColumnRol
//      e role, QString name, int type, QString typeName)
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel::ColumnRoleMetadata *ritual_ZN23QQmlAbstractColumnModel18ColumnRoleMetadataC1ENS_10ColumnRoleE7QStringiS2_(
    QQmlAbstractColumnModel::ColumnRole role,
    const QString *name,
    int type,
    const QString *typeName) {
  return new QQmlAbstractColumnModel::ColumnRoleMetadata(
      role,
      *name,
      type,
      *typeName);
}

//  bool QQmlAbstractColumnModel::ColumnRoleMetadata::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQmlAbstractColumnModel18ColumnRoleMetadata7isValidEv(
    const QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  return self->isValid();
}

//  reads the data member ColumnRole
//      QQmlAbstractColumnModel::ColumnRoleMetadata::columnRole
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel::ColumnRole ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata10columnRole(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  return self->columnRole;
}

//  writes the data member ColumnRole
//      QQmlAbstractColumnModel::ColumnRoleMetadata::columnRole
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata10columnRole(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self,
    QQmlAbstractColumnModel::ColumnRole value) {
  self->columnRole = value;
}

//  reads the data member QString
//      QQmlAbstractColumnModel::ColumnRoleMetadata::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata4name(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QQmlAbstractColumnModel::ColumnRoleMetadata::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata4name(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int
//      QQmlAbstractColumnModel::ColumnRoleMetadata::type
extern "C" Q_DECL_EXPORT
int ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata4type(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  return self->type;
}

//  writes the data member int
//      QQmlAbstractColumnModel::ColumnRoleMetadata::type
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata4type(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self,
    int value) {
  self->type = value;
}

//  reads the data member QString
//      QQmlAbstractColumnModel::ColumnRoleMetadata::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata8typeName(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  return new QString(self->typeName);
}

//  writes the data member QString
//      QQmlAbstractColumnModel::ColumnRoleMetadata::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata8typeName(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self,
    const QString *value) {
  self->typeName = *value;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QQmlAbstractColumnModel::ColumnRoleMetadata::~ColumnRoleMetadata()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel18ColumnRoleMetadataD1Ev(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_table_model)

//  the QMetaType of QQmlAbstractColumnModel::ColumnRoleMetadata, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAbstractColumnModel_ColumnRoleMetadata() {
  return new QMetaType(QMetaType::fromType<QQmlAbstractColumnModel::ColumnRoleMetadata>());
}

#endif  // QT_CONFIG(qml_table_model)
