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

//  QOpenGLProgramBinaryCache::MemCacheEntry::MemCacheEntry(const void *p,
//      qsizetype size, uint format)
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinaryCache::MemCacheEntry *ritual_ZN25QOpenGLProgramBinaryCache13MemCacheEntryC1EPKvxj(
    const void *p,
    qsizetype size,
    uint format) {
  return new QOpenGLProgramBinaryCache::MemCacheEntry(p, size, format);
}

//  reads the data member QByteArray
//      QOpenGLProgramBinaryCache::MemCacheEntry::blob
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_25QOpenGLProgramBinaryCache13MemCacheEntry4blob(
    QOpenGLProgramBinaryCache::MemCacheEntry *self) {
  return &self->blob;
}

//  writes the data member QByteArray
//      QOpenGLProgramBinaryCache::MemCacheEntry::blob
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache13MemCacheEntry4blob(
    QOpenGLProgramBinaryCache::MemCacheEntry *self,
    const QByteArray *value) {
  self->blob = *value;
}

//  reads the data member uint
//      QOpenGLProgramBinaryCache::MemCacheEntry::format
extern "C" Q_DECL_EXPORT
uint ritual_get_25QOpenGLProgramBinaryCache13MemCacheEntry6format(
    QOpenGLProgramBinaryCache::MemCacheEntry *self) {
  return self->format;
}

//  writes the data member uint
//      QOpenGLProgramBinaryCache::MemCacheEntry::format
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLProgramBinaryCache13MemCacheEntry6format(
    QOpenGLProgramBinaryCache::MemCacheEntry *self,
    uint value) {
  self->format = value;
}

#endif  // QT_CONFIG(opengl)
