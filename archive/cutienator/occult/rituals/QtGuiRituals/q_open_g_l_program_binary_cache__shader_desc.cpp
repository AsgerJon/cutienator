//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglprogrambinarycache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglprogrambinarycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc()
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::ShaderDesc *ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescC1Ev() {
  return new QOpenGLProgramBinaryCache::ShaderDesc();
}

//  QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc(QShader::Stage stage,
//      const QByteArray &source)
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::ShaderDesc *ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescC1EN7QShader5StageERK10QByteArray(
    QShader::Stage stage,
    const QByteArray *source) {
  return new QOpenGLProgramBinaryCache::ShaderDesc(stage, *source);
}

//  QOpenGLProgramBinaryCache::ShaderDesc::~ShaderDesc()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescD1Ev(
    QOpenGLProgramBinaryCache::ShaderDesc *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtCore/qlist.h>

//  QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc(const
//      QOpenGLProgramBinaryCache::ShaderDesc &other)
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::ShaderDesc *ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescC1ERKS0_(
    const QOpenGLProgramBinaryCache::ShaderDesc *other) {
  return new QOpenGLProgramBinaryCache::ShaderDesc(*other);
}

//  reads the data member QShader::Stage
//      QOpenGLProgramBinaryCache::ShaderDesc::stage
extern "C" Q_DECL_EXPORT
QShader::Stage ritual_get_25QOpenGLProgramBinaryCache10ShaderDesc5stage(
    QOpenGLProgramBinaryCache::ShaderDesc *self) {
  return self->stage;
}

//  writes the data member QShader::Stage
//      QOpenGLProgramBinaryCache::ShaderDesc::stage
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache10ShaderDesc5stage(
    QOpenGLProgramBinaryCache::ShaderDesc *self,
    QShader::Stage value) {
  self->stage = value;
}

//  reads the data member QByteArray
//      QOpenGLProgramBinaryCache::ShaderDesc::source
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_25QOpenGLProgramBinaryCache10ShaderDesc6source(
    QOpenGLProgramBinaryCache::ShaderDesc *self) {
  return &self->source;
}

//  writes the data member QByteArray
//      QOpenGLProgramBinaryCache::ShaderDesc::source
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache10ShaderDesc6source(
    QOpenGLProgramBinaryCache::ShaderDesc *self,
    const QByteArray *value) {
  self->source = *value;
}

//  QList<QOpenGLProgramBinaryCache::ShaderDesc>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpenGLProgramBinaryCache::ShaderDesc> *ritual_list_make_QOpenGLProgramBinaryCache__ShaderDesc() {
  return new QList<QOpenGLProgramBinaryCache::ShaderDesc>();
}

//  void QList<QOpenGLProgramBinaryCache::ShaderDesc>::append(const
//      QOpenGLProgramBinaryCache::ShaderDesc &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpenGLProgramBinaryCache__ShaderDesc(
    QList<QOpenGLProgramBinaryCache::ShaderDesc> *self,
    const QOpenGLProgramBinaryCache::ShaderDesc *element) {
  self->append(*element);
}

//  qsizetype QList<QOpenGLProgramBinaryCache::ShaderDesc>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpenGLProgramBinaryCache__ShaderDesc(
    const QList<QOpenGLProgramBinaryCache::ShaderDesc> *self) {
  return self->size();
}

//  const QOpenGLProgramBinaryCache::ShaderDesc
//      &QList<QOpenGLProgramBinaryCache::ShaderDesc>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::ShaderDesc *ritual_list_at_QOpenGLProgramBinaryCache__ShaderDesc(
    const QList<QOpenGLProgramBinaryCache::ShaderDesc> *self,
    long long index) {
  return new QOpenGLProgramBinaryCache::ShaderDesc(self->at(index));
}

//  QList<QOpenGLProgramBinaryCache::ShaderDesc>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpenGLProgramBinaryCache__ShaderDesc(
    QList<QOpenGLProgramBinaryCache::ShaderDesc> *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLProgramBinaryCache::ShaderDesc, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLProgramBinaryCache_ShaderDesc() {
  return new QMetaType(QMetaType::fromType<QOpenGLProgramBinaryCache::ShaderDesc>());
}

//  the QMetaType of QList<QOpenGLProgramBinaryCache::ShaderDesc>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpenGLProgramBinaryCache__ShaderDesc() {
  return new QMetaType(QMetaType::fromType<QList<QOpenGLProgramBinaryCache::ShaderDesc>>());
}

//  the QMetaSequence of QList<QOpenGLProgramBinaryCache::ShaderDesc>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpenGLProgramBinaryCache__ShaderDesc() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpenGLProgramBinaryCache::ShaderDesc>>());
}

#endif  // QT_CONFIG(opengl)
