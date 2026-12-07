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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  QOpenGLProgramBinaryCache::MemCacheEntry::~MemCacheEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLProgramBinaryCache13MemCacheEntryD1Ev(
    QOpenGLProgramBinaryCache::MemCacheEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLProgramBinaryCache::MemCacheEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLProgramBinaryCache_MemCacheEntry() {
  return new QMetaType(QMetaType::fromType<QOpenGLProgramBinaryCache::MemCacheEntry>());
}

#endif  // QT_CONFIG(opengl)
