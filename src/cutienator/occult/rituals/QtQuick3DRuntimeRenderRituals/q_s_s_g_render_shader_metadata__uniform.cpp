//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h>
#include <QtCore/QPair>
#include <QtCore/QJsonDocument>
#include <QtCore/QJsonArray>
#include <QtCore/QJsonObject>
#include <QtCore/QJsonValue>
#include <QtCore/QtDebug>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/qssgrendershadermetadata.cpp, line 36, as _ZN24QSSGRenderShaderMetadata7Uniform19conditionFromStringERK7QString
namespace QSSGRenderShaderMetadata {
inline Uniform::Condition Uniform::conditionFromString(const QString &condition)
{
    if (condition.isEmpty())
        return Uniform::Condition::None;

    if (condition.at(0) == QChar::fromLatin1('!'))
        return Uniform::Negated;

    return Uniform::Regular;
}
}  // namespace QSSGRenderShaderMetadata
//  -----------------------------------------------------------------------

//  Condition QSSGRenderShaderMetadata::Uniform::conditionFromString(const
//      QString &condition)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform::Condition ritual_ZN24QSSGRenderShaderMetadata7Uniform19conditionFromStringERK7QString(
    const QString *condition) {
  return QSSGRenderShaderMetadata::Uniform::conditionFromString(*condition);
}

//  QSSGRenderShaderMetadata::Uniform::~Uniform()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderShaderMetadata7UniformD1Ev(
    QSSGRenderShaderMetadata::Uniform *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGRenderShaderMetadata::Uniform::Uniform()
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform *ritual_ZN24QSSGRenderShaderMetadata7UniformC1Ev() {
  return new QSSGRenderShaderMetadata::Uniform();
}

//  QSSGRenderShaderMetadata::Uniform::Uniform(const
//      QSSGRenderShaderMetadata::Uniform &other)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform *ritual_ZN24QSSGRenderShaderMetadata7UniformC1ERKS0_(
    const QSSGRenderShaderMetadata::Uniform *other) {
  return new QSSGRenderShaderMetadata::Uniform(*other);
}

//  reads the data member QByteArray QSSGRenderShaderMetadata::Uniform::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata7Uniform4type(
    QSSGRenderShaderMetadata::Uniform *self) {
  return &self->type;
}

//  writes the data member QByteArray QSSGRenderShaderMetadata::Uniform::type
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata7Uniform4type(
    QSSGRenderShaderMetadata::Uniform *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member Condition
//      QSSGRenderShaderMetadata::Uniform::condition
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform::Condition ritual_get_24QSSGRenderShaderMetadata7Uniform9condition(
    QSSGRenderShaderMetadata::Uniform *self) {
  return self->condition;
}

//  writes the data member Condition
//      QSSGRenderShaderMetadata::Uniform::condition
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata7Uniform9condition(
    QSSGRenderShaderMetadata::Uniform *self,
    QSSGRenderShaderMetadata::Uniform::Condition value) {
  self->condition = value;
}

//  reads the data member QByteArray QSSGRenderShaderMetadata::Uniform::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata7Uniform4name(
    QSSGRenderShaderMetadata::Uniform *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGRenderShaderMetadata::Uniform::name
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata7Uniform4name(
    QSSGRenderShaderMetadata::Uniform *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::Uniform::conditionName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata7Uniform13conditionName(
    QSSGRenderShaderMetadata::Uniform *self) {
  return &self->conditionName;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::Uniform::conditionName
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata7Uniform13conditionName(
    QSSGRenderShaderMetadata::Uniform *self,
    const QByteArray *value) {
  self->conditionName = *value;
}

//  reads the data member bool QSSGRenderShaderMetadata::Uniform::multiview
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSSGRenderShaderMetadata7Uniform9multiview(
    QSSGRenderShaderMetadata::Uniform *self) {
  return self->multiview;
}

//  writes the data member bool QSSGRenderShaderMetadata::Uniform::multiview
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata7Uniform9multiview(
    QSSGRenderShaderMetadata::Uniform *self,
    bool value) {
  self->multiview = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderShaderMetadata::Uniform>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::Uniform> *ritual_list_make_QSSGRenderShaderMetadata__Uniform() {
  return new QList<QSSGRenderShaderMetadata::Uniform>();
}

//  void QList<QSSGRenderShaderMetadata::Uniform>::append(const
//      QSSGRenderShaderMetadata::Uniform &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderShaderMetadata__Uniform(
    QList<QSSGRenderShaderMetadata::Uniform> *self,
    const QSSGRenderShaderMetadata::Uniform *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderShaderMetadata::Uniform>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderShaderMetadata__Uniform(
    const QList<QSSGRenderShaderMetadata::Uniform> *self) {
  return self->size();
}

//  const QSSGRenderShaderMetadata::Uniform
//      &QList<QSSGRenderShaderMetadata::Uniform>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform *ritual_list_at_QSSGRenderShaderMetadata__Uniform(
    const QList<QSSGRenderShaderMetadata::Uniform> *self,
    long long index) {
  return new QSSGRenderShaderMetadata::Uniform(self->at(index));
}

//  QList<QSSGRenderShaderMetadata::Uniform>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderShaderMetadata__Uniform(
    QList<QSSGRenderShaderMetadata::Uniform> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderShaderMetadata::Uniform, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderShaderMetadata_Uniform() {
  return new QMetaType(QMetaType::fromType<QSSGRenderShaderMetadata::Uniform>());
}

//  the QMetaType of QList<QSSGRenderShaderMetadata::Uniform>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderShaderMetadata__Uniform() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderShaderMetadata::Uniform>>());
}

//  the QMetaSequence of QList<QSSGRenderShaderMetadata::Uniform>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderShaderMetadata__Uniform() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderShaderMetadata::Uniform>>());
}
