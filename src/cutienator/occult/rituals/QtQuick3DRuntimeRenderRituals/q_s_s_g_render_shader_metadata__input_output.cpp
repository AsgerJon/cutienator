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

//  from ../qtquick3d/src/runtimerender/qssgrendershadermetadata.cpp, line 47, as _ZN24QSSGRenderShaderMetadata11InputOutput15stageFromStringERK7QString
namespace QSSGRenderShaderMetadata {
inline QSSGShaderGeneratorStage InputOutput::stageFromString(const QString &stage)
{
    if (stage == QLatin1String("vertex")) {
        return QSSGShaderGeneratorStage::Vertex;
    } else if (stage == QLatin1String("fragment"))
        return QSSGShaderGeneratorStage::Fragment;
    else {
        qWarning("Unknown stage in shader metadata: %s, assuming vertex", qPrintable(stage));
        return QSSGShaderGeneratorStage::Vertex;
    }
}
}  // namespace QSSGRenderShaderMetadata
//  -----------------------------------------------------------------------

//  QSSGShaderGeneratorStage
//      QSSGRenderShaderMetadata::InputOutput::stageFromString(const QString
//      &stage)
extern "C" Q_DECL_EXPORT
QSSGShaderGeneratorStage ritual_ZN24QSSGRenderShaderMetadata11InputOutput15stageFromStringERK7QString(
    const QString *stage) {
  return QSSGRenderShaderMetadata::InputOutput::stageFromString(*stage);
}

//  QSSGRenderShaderMetadata::InputOutput::~InputOutput()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderShaderMetadata11InputOutputD1Ev(
    QSSGRenderShaderMetadata::InputOutput *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGRenderShaderMetadata::InputOutput::InputOutput()
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::InputOutput *ritual_ZN24QSSGRenderShaderMetadata11InputOutputC1Ev() {
  return new QSSGRenderShaderMetadata::InputOutput();
}

//  QSSGRenderShaderMetadata::InputOutput::InputOutput(const
//      QSSGRenderShaderMetadata::InputOutput &other)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::InputOutput *ritual_ZN24QSSGRenderShaderMetadata11InputOutputC1ERKS0_(
    const QSSGRenderShaderMetadata::InputOutput *other) {
  return new QSSGRenderShaderMetadata::InputOutput(*other);
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::InputOutput::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata11InputOutput4type(
    QSSGRenderShaderMetadata::InputOutput *self) {
  return &self->type;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::InputOutput::type
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata11InputOutput4type(
    QSSGRenderShaderMetadata::InputOutput *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QSSGShaderGeneratorStage
//      QSSGRenderShaderMetadata::InputOutput::stage
extern "C" Q_DECL_EXPORT
QSSGShaderGeneratorStage ritual_get_24QSSGRenderShaderMetadata11InputOutput5stage(
    QSSGRenderShaderMetadata::InputOutput *self) {
  return self->stage;
}

//  writes the data member QSSGShaderGeneratorStage
//      QSSGRenderShaderMetadata::InputOutput::stage
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata11InputOutput5stage(
    QSSGRenderShaderMetadata::InputOutput *self,
    QSSGShaderGeneratorStage value) {
  self->stage = value;
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::InputOutput::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata11InputOutput4name(
    QSSGRenderShaderMetadata::InputOutput *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::InputOutput::name
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata11InputOutput4name(
    QSSGRenderShaderMetadata::InputOutput *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member bool QSSGRenderShaderMetadata::InputOutput::flat
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSSGRenderShaderMetadata11InputOutput4flat(
    QSSGRenderShaderMetadata::InputOutput *self) {
  return self->flat;
}

//  writes the data member bool QSSGRenderShaderMetadata::InputOutput::flat
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata11InputOutput4flat(
    QSSGRenderShaderMetadata::InputOutput *self,
    bool value) {
  self->flat = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderShaderMetadata::InputOutput>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::InputOutput> *ritual_list_make_QSSGRenderShaderMetadata__InputOutput() {
  return new QList<QSSGRenderShaderMetadata::InputOutput>();
}

//  void QList<QSSGRenderShaderMetadata::InputOutput>::append(const
//      QSSGRenderShaderMetadata::InputOutput &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderShaderMetadata__InputOutput(
    QList<QSSGRenderShaderMetadata::InputOutput> *self,
    const QSSGRenderShaderMetadata::InputOutput *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderShaderMetadata::InputOutput>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderShaderMetadata__InputOutput(
    const QList<QSSGRenderShaderMetadata::InputOutput> *self) {
  return self->size();
}

//  const QSSGRenderShaderMetadata::InputOutput
//      &QList<QSSGRenderShaderMetadata::InputOutput>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::InputOutput *ritual_list_at_QSSGRenderShaderMetadata__InputOutput(
    const QList<QSSGRenderShaderMetadata::InputOutput> *self,
    long long index) {
  return new QSSGRenderShaderMetadata::InputOutput(self->at(index));
}

//  QList<QSSGRenderShaderMetadata::InputOutput>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderShaderMetadata__InputOutput(
    QList<QSSGRenderShaderMetadata::InputOutput> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderShaderMetadata::InputOutput, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderShaderMetadata_InputOutput() {
  return new QMetaType(QMetaType::fromType<QSSGRenderShaderMetadata::InputOutput>());
}

//  the QMetaType of QList<QSSGRenderShaderMetadata::InputOutput>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderShaderMetadata__InputOutput() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderShaderMetadata::InputOutput>>());
}

//  the QMetaSequence of QList<QSSGRenderShaderMetadata::InputOutput>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderShaderMetadata__InputOutput() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderShaderMetadata::InputOutput>>());
}
