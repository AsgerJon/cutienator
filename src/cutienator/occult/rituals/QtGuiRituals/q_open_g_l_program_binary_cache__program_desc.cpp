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

//  QByteArray QOpenGLProgramBinaryCache::ProgramDesc::cacheKey() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK25QOpenGLProgramBinaryCache11ProgramDesc8cacheKeyEv(
    const QOpenGLProgramBinaryCache::ProgramDesc *self) {
  return new QByteArray(self->cacheKey());
}

//  QOpenGLProgramBinaryCache::ProgramDesc::~ProgramDesc()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLProgramBinaryCache11ProgramDescD1Ev(
    QOpenGLProgramBinaryCache::ProgramDesc *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtCore/qlist.h>

//  QOpenGLProgramBinaryCache::ProgramDesc::ProgramDesc()
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::ProgramDesc *ritual_ZN25QOpenGLProgramBinaryCache11ProgramDescC1Ev() {
  return new QOpenGLProgramBinaryCache::ProgramDesc();
}

//  QOpenGLProgramBinaryCache::ProgramDesc::ProgramDesc(const
//      QOpenGLProgramBinaryCache::ProgramDesc &other)
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::ProgramDesc *ritual_ZN25QOpenGLProgramBinaryCache11ProgramDescC1ERKS0_(
    const QOpenGLProgramBinaryCache::ProgramDesc *other) {
  return new QOpenGLProgramBinaryCache::ProgramDesc(*other);
}

//  reads the data member QList<ShaderDesc>
//      QOpenGLProgramBinaryCache::ProgramDesc::shaders
extern "C" Q_DECL_EXPORT
QList<QOpenGLProgramBinaryCache::ShaderDesc> *ritual_get_25QOpenGLProgramBinaryCache11ProgramDesc7shaders(
    QOpenGLProgramBinaryCache::ProgramDesc *self) {
  return &self->shaders;
}

//  writes the data member QList<ShaderDesc>
//      QOpenGLProgramBinaryCache::ProgramDesc::shaders
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache11ProgramDesc7shaders(
    QOpenGLProgramBinaryCache::ProgramDesc *self,
    const QList<QOpenGLProgramBinaryCache::ShaderDesc> *value) {
  self->shaders = *value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLProgramBinaryCache::ProgramDesc, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLProgramBinaryCache_ProgramDesc() {
  return new QMetaType(QMetaType::fromType<QOpenGLProgramBinaryCache::ProgramDesc>());
}

#endif  // QT_CONFIG(opengl)
