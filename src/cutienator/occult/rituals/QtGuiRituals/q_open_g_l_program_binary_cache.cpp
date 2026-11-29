//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglprogrambinarycache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qopenglprogrambinarycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  QOpenGLProgramBinaryCache::QOpenGLProgramBinaryCache()
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache *ritual_ZN25QOpenGLProgramBinaryCacheC1Ev() {
  return new QOpenGLProgramBinaryCache();
}

//  bool QOpenGLProgramBinaryCache::load(const QByteArray &cacheKey, uint
//      programId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QOpenGLProgramBinaryCache4loadERK10QByteArrayj(
    QOpenGLProgramBinaryCache *self,
    const QByteArray *cacheKey,
    uint programId) {
  return self->load(*cacheKey, programId);
}

//  void QOpenGLProgramBinaryCache::save(const QByteArray &cacheKey, uint
//      programId)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLProgramBinaryCache4saveERK10QByteArrayj(
    QOpenGLProgramBinaryCache *self,
    const QByteArray *cacheKey,
    uint programId) {
  self->save(*cacheKey, programId);
}

//  QString QOpenGLProgramBinaryCache::cacheFileName(const QByteArray
//      &cacheKey) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK25QOpenGLProgramBinaryCache13cacheFileNameERK10QByteArray(
    const QOpenGLProgramBinaryCache *self,
    const QByteArray *cacheKey) {
  return new QString(self->cacheFileName(*cacheKey));
}

//  bool QOpenGLProgramBinaryCache::verifyHeader(const QByteArray &buf) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QOpenGLProgramBinaryCache12verifyHeaderERK10QByteArray(
    const QOpenGLProgramBinaryCache *self,
    const QByteArray *buf) {
  return self->verifyHeader(*buf);
}

//  bool QOpenGLProgramBinaryCache::setProgramBinary(uint programId, uint
//      blobFormat, const void *p, uint blobSize)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QOpenGLProgramBinaryCache16setProgramBinaryEjjPKvj(
    QOpenGLProgramBinaryCache *self,
    uint programId,
    uint blobFormat,
    const void *p,
    uint blobSize) {
  return self->setProgramBinary(programId, blobFormat, p, blobSize);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  reads the data member QString QOpenGLProgramBinaryCache::m_cacheDir
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QOpenGLProgramBinaryCache10m_cacheDir(
    QOpenGLProgramBinaryCache *self) {
  return new QString(self->m_cacheDir);
}

//  writes the data member QString QOpenGLProgramBinaryCache::m_cacheDir
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache10m_cacheDir(
    QOpenGLProgramBinaryCache *self,
    const QString *value) {
  self->m_cacheDir = *value;
}

//  reads the data member bool QOpenGLProgramBinaryCache::m_cacheWritable
extern "C" Q_DECL_EXPORT
bool ritual_get_25QOpenGLProgramBinaryCache15m_cacheWritable(
    QOpenGLProgramBinaryCache *self) {
  return self->m_cacheWritable;
}

//  writes the data member bool QOpenGLProgramBinaryCache::m_cacheWritable
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache15m_cacheWritable(
    QOpenGLProgramBinaryCache *self,
    bool value) {
  self->m_cacheWritable = value;
}

#endif  // QT_CONFIG(opengl)
