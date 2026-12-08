//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qshader_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderPrivate::QShaderPrivate()
extern "C" Q_DECL_EXPORT
QShaderPrivate *ritual_ZN14QShaderPrivateC1Ev() {
  return new QShaderPrivate();
}

//  QShaderPrivate::QShaderPrivate(const QShaderPrivate &other)
extern "C" Q_DECL_EXPORT
QShaderPrivate *ritual_ZN14QShaderPrivateC1ERKS_(
    const QShaderPrivate *other) {
  return new QShaderPrivate(*other);
}

//  QShaderPrivate *QShaderPrivate::get(QShader *s)
extern "C" Q_DECL_EXPORT
QShaderPrivate *ritual_ZN14QShaderPrivate3getEP7QShader(QShader *s) {
  return QShaderPrivate::get(s);
}

//  const QShaderPrivate *QShaderPrivate::get(const QShader *s)
extern "C" Q_DECL_EXPORT
const QShaderPrivate *ritual_ZN14QShaderPrivate3getEPK7QShader(
    const QShader *s) {
  return QShaderPrivate::get(s);
}

//  bool QShaderPrivate::readCount(QDataStream *stream, int *count)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QShaderPrivate9readCountEP11QDataStreamPi(
    QDataStream *stream,
    int *count) {
  return QShaderPrivate::readCount(stream, count);
}

//  int QShaderPrivate::qtQsbVersion(QShader::SerializedFormatVersion
//      qtVersion)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QShaderPrivate12qtQsbVersionEN7QShader23SerializedFormatVersionE(
    QShader::SerializedFormatVersion qtVersion) {
  return QShaderPrivate::qtQsbVersion(qtVersion);
}

//  QShaderPrivate::~QShaderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QShaderPrivateD1Ev(QShaderPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtGui/rhi/qshaderdescription.h>

//  reads the data member QAtomicInt QShaderPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_14QShaderPrivate3ref(QShaderPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QShaderPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderPrivate3ref(
    QShaderPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member int QShaderPrivate::qsbVersion
extern "C" Q_DECL_EXPORT
int ritual_get_14QShaderPrivate10qsbVersion(QShaderPrivate *self) {
  return self->qsbVersion;
}

//  writes the data member int QShaderPrivate::qsbVersion
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderPrivate10qsbVersion(
    QShaderPrivate *self,
    int value) {
  self->qsbVersion = value;
}

//  reads the data member QShader::Stage QShaderPrivate::stage
extern "C" Q_DECL_EXPORT
QShader::Stage ritual_get_14QShaderPrivate5stage(QShaderPrivate *self) {
  return self->stage;
}

//  writes the data member QShader::Stage QShaderPrivate::stage
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderPrivate5stage(
    QShaderPrivate *self,
    QShader::Stage value) {
  self->stage = value;
}

//  reads the data member QShaderDescription QShaderPrivate::desc
extern "C" Q_DECL_EXPORT
QShaderDescription *ritual_get_14QShaderPrivate4desc(QShaderPrivate *self) {
  return &self->desc;
}

//  writes the data member QShaderDescription QShaderPrivate::desc
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderPrivate4desc(
    QShaderPrivate *self,
    const QShaderDescription *value) {
  self->desc = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/rhi/qshader.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMap<QShaderKey, QShaderCode>
//      QShaderPrivate::shaders
extern "C" Q_DECL_EXPORT
QMap<QShaderKey, QShaderCode> *ritual_get_14QShaderPrivate7shaders(
    QShaderPrivate *self) {
  return &self->shaders;
}

//  writes the data member QMap<QShaderKey, QShaderCode>
//      QShaderPrivate::shaders
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderPrivate7shaders(
    QShaderPrivate *self,
    const QMap<QShaderKey, QShaderCode> *value) {
  self->shaders = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderPrivate() {
  return new QMetaType(QMetaType::fromType<QShaderPrivate>());
}
