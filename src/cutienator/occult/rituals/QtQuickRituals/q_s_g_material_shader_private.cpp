//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgmaterialshader_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgmaterialshader.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgmaterialshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QSGMaterialShader *QSGMaterialShaderPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_ZN24QSGMaterialShaderPrivate6q_funcEv(
    QSGMaterialShaderPrivate *self) {
  return self->q_func();
}

//  const QSGMaterialShader *QSGMaterialShaderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSGMaterialShader *ritual_ZNK24QSGMaterialShaderPrivate6q_funcEv(
    const QSGMaterialShaderPrivate *self) {
  return self->q_func();
}

//  QSGMaterialShaderPrivate::QSGMaterialShaderPrivate(QSGMaterialShader *q)
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate *ritual_ZN24QSGMaterialShaderPrivateC1EP17QSGMaterialShader(
    QSGMaterialShader *q) {
  return new QSGMaterialShaderPrivate(q);
}

//  QSGMaterialShaderPrivate *QSGMaterialShaderPrivate::get(QSGMaterialShader
//      *s)
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate *ritual_ZN24QSGMaterialShaderPrivate3getEP17QSGMaterialShader(
    QSGMaterialShader *s) {
  return QSGMaterialShaderPrivate::get(s);
}

//  const QSGMaterialShaderPrivate *QSGMaterialShaderPrivate::get(const
//      QSGMaterialShader *s)
extern "C" Q_DECL_EXPORT
const QSGMaterialShaderPrivate *ritual_ZN24QSGMaterialShaderPrivate3getEPK17QSGMaterialShader(
    const QSGMaterialShader *s) {
  return QSGMaterialShaderPrivate::get(s);
}

//  void QSGMaterialShaderPrivate::clearCachedRendererData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSGMaterialShaderPrivate23clearCachedRendererDataEv(
    QSGMaterialShaderPrivate *self) {
  self->clearCachedRendererData();
}

//  void QSGMaterialShaderPrivate::prepare(QShader::Variant
//      vertexShaderVariant)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSGMaterialShaderPrivate7prepareEN7QShader7VariantE(
    QSGMaterialShaderPrivate *self,
    QShader::Variant vertexShaderVariant) {
  self->prepare(vertexShaderVariant);
}

//  QShader QSGMaterialShaderPrivate::shader(QShader::Stage stage) const
extern "C" Q_DECL_EXPORT
QShader *ritual_ZNK24QSGMaterialShaderPrivate6shaderEN7QShader5StageE(
    const QSGMaterialShaderPrivate *self,
    QShader::Stage stage) {
  return new QShader(self->shader(stage));
}

//  QShader QSGMaterialShaderPrivate::loadShader(const QString &filename)
extern "C" Q_DECL_EXPORT
QShader *ritual_ZN24QSGMaterialShaderPrivate10loadShaderERK7QString(
    const QString *filename) {
  return new QShader(QSGMaterialShaderPrivate::loadShader(*filename));
}

//  QSGMaterialShaderPrivate::~QSGMaterialShaderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSGMaterialShaderPrivateD1Ev(
    QSGMaterialShaderPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSGMaterialShaderPrivate::QSGMaterialShaderPrivate(const
//      QSGMaterialShaderPrivate &other)
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate *ritual_ZN24QSGMaterialShaderPrivateC1ERKS_(
    const QSGMaterialShaderPrivate *other) {
  return new QSGMaterialShaderPrivate(*other);
}

//  reads the data member QSGMaterialShader * QSGMaterialShaderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_get_24QSGMaterialShaderPrivate5q_ptr(
    QSGMaterialShaderPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QSGMaterialShader *
//      QSGMaterialShaderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate5q_ptr(
    QSGMaterialShaderPrivate *self,
    QSGMaterialShader *value) {
  self->q_ptr = value;
}

//  reads the data member QSGMaterialShader::Flags
//      QSGMaterialShaderPrivate::flags
extern "C" Q_DECL_EXPORT
int ritual_get_24QSGMaterialShaderPrivate5flags(
    QSGMaterialShaderPrivate *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QSGMaterialShader::Flags
//      QSGMaterialShaderPrivate::flags
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate5flags(
    QSGMaterialShaderPrivate *self,
    int value) {
  self->flags = QFlags<QSGMaterialShader::Flag>::fromInt(value);
}

//  reads the data member int QSGMaterialShaderPrivate::ubufBinding
extern "C" Q_DECL_EXPORT
int ritual_get_24QSGMaterialShaderPrivate11ubufBinding(
    QSGMaterialShaderPrivate *self) {
  return self->ubufBinding;
}

//  writes the data member int QSGMaterialShaderPrivate::ubufBinding
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate11ubufBinding(
    QSGMaterialShaderPrivate *self,
    int value) {
  self->ubufBinding = value;
}

//  reads the data member int QSGMaterialShaderPrivate::ubufSize
extern "C" Q_DECL_EXPORT
int ritual_get_24QSGMaterialShaderPrivate8ubufSize(
    QSGMaterialShaderPrivate *self) {
  return self->ubufSize;
}

//  writes the data member int QSGMaterialShaderPrivate::ubufSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate8ubufSize(
    QSGMaterialShaderPrivate *self,
    int value) {
  self->ubufSize = value;
}

//  reads the data member QRhiShaderResourceBinding::StageFlags
//      QSGMaterialShaderPrivate::ubufStages
extern "C" Q_DECL_EXPORT
int ritual_get_24QSGMaterialShaderPrivate10ubufStages(
    QSGMaterialShaderPrivate *self) {
  return static_cast<int>(self->ubufStages.toInt());
}

//  writes the data member QRhiShaderResourceBinding::StageFlags
//      QSGMaterialShaderPrivate::ubufStages
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate10ubufStages(
    QSGMaterialShaderPrivate *self,
    int value) {
  self->ubufStages = QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(value);
}

//  reads the data member ShaderStageData *
//      QSGMaterialShaderPrivate::vertexShader
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate::ShaderStageData *ritual_get_24QSGMaterialShaderPrivate12vertexShader(
    QSGMaterialShaderPrivate *self) {
  return self->vertexShader;
}

//  writes the data member ShaderStageData *
//      QSGMaterialShaderPrivate::vertexShader
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate12vertexShader(
    QSGMaterialShaderPrivate *self,
    QSGMaterialShaderPrivate::ShaderStageData *value) {
  self->vertexShader = value;
}

//  reads the data member ShaderStageData *
//      QSGMaterialShaderPrivate::fragmentShader
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate::ShaderStageData *ritual_get_24QSGMaterialShaderPrivate14fragmentShader(
    QSGMaterialShaderPrivate *self) {
  return self->fragmentShader;
}

//  writes the data member ShaderStageData *
//      QSGMaterialShaderPrivate::fragmentShader
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate14fragmentShader(
    QSGMaterialShaderPrivate *self,
    QSGMaterialShaderPrivate::ShaderStageData *value) {
  self->fragmentShader = value;
}

//  reads the data member QByteArray
//      QSGMaterialShaderPrivate::masterUniformData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSGMaterialShaderPrivate17masterUniformData(
    QSGMaterialShaderPrivate *self) {
  return &self->masterUniformData;
}

//  writes the data member QByteArray
//      QSGMaterialShaderPrivate::masterUniformData
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate17masterUniformData(
    QSGMaterialShaderPrivate *self,
    const QByteArray *value) {
  self->masterUniformData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QShader::Stage, QString>
//      QSGMaterialShaderPrivate::shaderFileNames
extern "C" Q_DECL_EXPORT
QHash<QShader::Stage, QString> *ritual_get_24QSGMaterialShaderPrivate15shaderFileNames(
    QSGMaterialShaderPrivate *self) {
  return &self->shaderFileNames;
}

//  writes the data member QHash<QShader::Stage, QString>
//      QSGMaterialShaderPrivate::shaderFileNames
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate15shaderFileNames(
    QSGMaterialShaderPrivate *self,
    const QHash<QShader::Stage, QString> *value) {
  self->shaderFileNames = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGMaterialShaderPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGMaterialShaderPrivate() {
  return new QMetaType(QMetaType::fromType<QSGMaterialShaderPrivate>());
}
