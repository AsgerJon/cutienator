//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qshaderdescription_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qshaderdescription_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsondocument.h>

//  QShaderDescriptionPrivate::QShaderDescriptionPrivate()
extern "C" Q_DECL_EXPORT
QShaderDescriptionPrivate *ritual_ZN25QShaderDescriptionPrivateC1Ev() {
  return new QShaderDescriptionPrivate();
}

//  QShaderDescriptionPrivate::QShaderDescriptionPrivate(const
//      QShaderDescriptionPrivate &other)
extern "C" Q_DECL_EXPORT
QShaderDescriptionPrivate *ritual_ZN25QShaderDescriptionPrivateC1ERKS_(
    const QShaderDescriptionPrivate *other) {
  return new QShaderDescriptionPrivate(*other);
}

//  QShaderDescriptionPrivate
//      *QShaderDescriptionPrivate::get(QShaderDescription *desc)
extern "C" Q_DECL_EXPORT
QShaderDescriptionPrivate *ritual_ZN25QShaderDescriptionPrivate3getEP18QShaderDescription(
    QShaderDescription *desc) {
  return QShaderDescriptionPrivate::get(desc);
}

//  const QShaderDescriptionPrivate *QShaderDescriptionPrivate::get(const
//      QShaderDescription *desc)
extern "C" Q_DECL_EXPORT
const QShaderDescriptionPrivate *ritual_ZN25QShaderDescriptionPrivate3getEPK18QShaderDescription(
    const QShaderDescription *desc) {
  return QShaderDescriptionPrivate::get(desc);
}

//  QJsonDocument QShaderDescriptionPrivate::makeDoc()
extern "C" Q_DECL_EXPORT
QJsonDocument *ritual_ZN25QShaderDescriptionPrivate7makeDocEv(
    QShaderDescriptionPrivate *self) {
  return new QJsonDocument(self->makeDoc());
}

//  void QShaderDescriptionPrivate::writeToStream(QDataStream *stream, int
//      version)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QShaderDescriptionPrivate13writeToStreamEP11QDataStreami(
    QShaderDescriptionPrivate *self,
    QDataStream *stream,
    int version) {
  self->writeToStream(stream, version);
}

//  void QShaderDescriptionPrivate::loadFromStream(QDataStream *stream, int
//      version)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QShaderDescriptionPrivate14loadFromStreamEP11QDataStreami(
    QShaderDescriptionPrivate *self,
    QDataStream *stream,
    int version) {
  self->loadFromStream(stream, version);
}

//  QShaderDescriptionPrivate::~QShaderDescriptionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QShaderDescriptionPrivateD1Ev(
    QShaderDescriptionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qlist.h>

//  reads the data member QAtomicInt QShaderDescriptionPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_25QShaderDescriptionPrivate3ref(
    QShaderDescriptionPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QShaderDescriptionPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate3ref(
    QShaderDescriptionPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::inVars
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_get_25QShaderDescriptionPrivate6inVars(
    QShaderDescriptionPrivate *self) {
  return &self->inVars;
}

//  writes the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::inVars
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate6inVars(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::InOutVariable> *value) {
  self->inVars = *value;
}

//  reads the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::outVars
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_get_25QShaderDescriptionPrivate7outVars(
    QShaderDescriptionPrivate *self) {
  return &self->outVars;
}

//  writes the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::outVars
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate7outVars(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::InOutVariable> *value) {
  self->outVars = *value;
}

//  reads the data member QList<QShaderDescription::UniformBlock>
//      QShaderDescriptionPrivate::uniformBlocks
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::UniformBlock> *ritual_get_25QShaderDescriptionPrivate13uniformBlocks(
    QShaderDescriptionPrivate *self) {
  return &self->uniformBlocks;
}

//  writes the data member QList<QShaderDescription::UniformBlock>
//      QShaderDescriptionPrivate::uniformBlocks
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate13uniformBlocks(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::UniformBlock> *value) {
  self->uniformBlocks = *value;
}

//  reads the data member QList<QShaderDescription::PushConstantBlock>
//      QShaderDescriptionPrivate::pushConstantBlocks
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::PushConstantBlock> *ritual_get_25QShaderDescriptionPrivate18pushConstantBlocks(
    QShaderDescriptionPrivate *self) {
  return &self->pushConstantBlocks;
}

//  writes the data member QList<QShaderDescription::PushConstantBlock>
//      QShaderDescriptionPrivate::pushConstantBlocks
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate18pushConstantBlocks(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::PushConstantBlock> *value) {
  self->pushConstantBlocks = *value;
}

//  reads the data member QList<QShaderDescription::StorageBlock>
//      QShaderDescriptionPrivate::storageBlocks
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::StorageBlock> *ritual_get_25QShaderDescriptionPrivate13storageBlocks(
    QShaderDescriptionPrivate *self) {
  return &self->storageBlocks;
}

//  writes the data member QList<QShaderDescription::StorageBlock>
//      QShaderDescriptionPrivate::storageBlocks
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate13storageBlocks(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::StorageBlock> *value) {
  self->storageBlocks = *value;
}

//  reads the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::combinedImageSamplers
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_get_25QShaderDescriptionPrivate21combinedImageSamplers(
    QShaderDescriptionPrivate *self) {
  return &self->combinedImageSamplers;
}

//  writes the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::combinedImageSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate21combinedImageSamplers(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::InOutVariable> *value) {
  self->combinedImageSamplers = *value;
}

//  reads the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::separateImages
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_get_25QShaderDescriptionPrivate14separateImages(
    QShaderDescriptionPrivate *self) {
  return &self->separateImages;
}

//  writes the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::separateImages
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate14separateImages(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::InOutVariable> *value) {
  self->separateImages = *value;
}

//  reads the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::separateSamplers
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_get_25QShaderDescriptionPrivate16separateSamplers(
    QShaderDescriptionPrivate *self) {
  return &self->separateSamplers;
}

//  writes the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::separateSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate16separateSamplers(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::InOutVariable> *value) {
  self->separateSamplers = *value;
}

//  reads the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::storageImages
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_get_25QShaderDescriptionPrivate13storageImages(
    QShaderDescriptionPrivate *self) {
  return &self->storageImages;
}

//  writes the data member QList<QShaderDescription::InOutVariable>
//      QShaderDescriptionPrivate::storageImages
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate13storageImages(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::InOutVariable> *value) {
  self->storageImages = *value;
}

//  reads the data member QList<QShaderDescription::BuiltinVariable>
//      QShaderDescriptionPrivate::inBuiltins
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BuiltinVariable> *ritual_get_25QShaderDescriptionPrivate10inBuiltins(
    QShaderDescriptionPrivate *self) {
  return &self->inBuiltins;
}

//  writes the data member QList<QShaderDescription::BuiltinVariable>
//      QShaderDescriptionPrivate::inBuiltins
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate10inBuiltins(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::BuiltinVariable> *value) {
  self->inBuiltins = *value;
}

//  reads the data member QList<QShaderDescription::BuiltinVariable>
//      QShaderDescriptionPrivate::outBuiltins
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BuiltinVariable> *ritual_get_25QShaderDescriptionPrivate11outBuiltins(
    QShaderDescriptionPrivate *self) {
  return &self->outBuiltins;
}

//  writes the data member QList<QShaderDescription::BuiltinVariable>
//      QShaderDescriptionPrivate::outBuiltins
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate11outBuiltins(
    QShaderDescriptionPrivate *self,
    const QList<QShaderDescription::BuiltinVariable> *value) {
  self->outBuiltins = *value;
}

//  reads the data member uint QShaderDescriptionPrivate::tessOutVertCount
extern "C" Q_DECL_EXPORT
uint ritual_get_25QShaderDescriptionPrivate16tessOutVertCount(
    QShaderDescriptionPrivate *self) {
  return self->tessOutVertCount;
}

//  writes the data member uint QShaderDescriptionPrivate::tessOutVertCount
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate16tessOutVertCount(
    QShaderDescriptionPrivate *self,
    uint value) {
  self->tessOutVertCount = value;
}

//  reads the data member QShaderDescription::TessellationMode
//      QShaderDescriptionPrivate::tessMode
extern "C" Q_DECL_EXPORT
QShaderDescription::TessellationMode ritual_get_25QShaderDescriptionPrivate8tessMode(
    QShaderDescriptionPrivate *self) {
  return self->tessMode;
}

//  writes the data member QShaderDescription::TessellationMode
//      QShaderDescriptionPrivate::tessMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate8tessMode(
    QShaderDescriptionPrivate *self,
    QShaderDescription::TessellationMode value) {
  self->tessMode = value;
}

//  reads the data member QShaderDescription::TessellationWindingOrder
//      QShaderDescriptionPrivate::tessWind
extern "C" Q_DECL_EXPORT
QShaderDescription::TessellationWindingOrder ritual_get_25QShaderDescriptionPrivate8tessWind(
    QShaderDescriptionPrivate *self) {
  return self->tessWind;
}

//  writes the data member QShaderDescription::TessellationWindingOrder
//      QShaderDescriptionPrivate::tessWind
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate8tessWind(
    QShaderDescriptionPrivate *self,
    QShaderDescription::TessellationWindingOrder value) {
  self->tessWind = value;
}

//  reads the data member QShaderDescription::TessellationPartitioning
//      QShaderDescriptionPrivate::tessPart
extern "C" Q_DECL_EXPORT
QShaderDescription::TessellationPartitioning ritual_get_25QShaderDescriptionPrivate8tessPart(
    QShaderDescriptionPrivate *self) {
  return self->tessPart;
}

//  writes the data member QShaderDescription::TessellationPartitioning
//      QShaderDescriptionPrivate::tessPart
extern "C" Q_DECL_EXPORT
void ritual_set_25QShaderDescriptionPrivate8tessPart(
    QShaderDescriptionPrivate *self,
    QShaderDescription::TessellationPartitioning value) {
  self->tessPart = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderDescriptionPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescriptionPrivate() {
  return new QMetaType(QMetaType::fromType<QShaderDescriptionPrivate>());
}
