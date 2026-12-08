//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopengltexturecache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopengltexturecache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLTextureCache::BindResult::~BindResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpenGLTextureCache10BindResultD1Ev(
    QOpenGLTextureCache::BindResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOpenGLTextureCache::BindResult::BindResult()
extern "C" Q_DECL_EXPORT
QOpenGLTextureCache::BindResult *ritual_ZN19QOpenGLTextureCache10BindResultC1Ev() {
  return new QOpenGLTextureCache::BindResult();
}

//  QOpenGLTextureCache::BindResult::BindResult(const
//      QOpenGLTextureCache::BindResult &other)
extern "C" Q_DECL_EXPORT
QOpenGLTextureCache::BindResult *ritual_ZN19QOpenGLTextureCache10BindResultC1ERKS0_(
    const QOpenGLTextureCache::BindResult *other) {
  return new QOpenGLTextureCache::BindResult(*other);
}

//  reads the data member GLuint QOpenGLTextureCache::BindResult::id
extern "C" Q_DECL_EXPORT
GLuint ritual_get_19QOpenGLTextureCache10BindResult2id(
    QOpenGLTextureCache::BindResult *self) {
  return self->id;
}

//  writes the data member GLuint QOpenGLTextureCache::BindResult::id
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpenGLTextureCache10BindResult2id(
    QOpenGLTextureCache::BindResult *self,
    GLuint value) {
  self->id = value;
}

//  reads the data member BindResultFlags
//      QOpenGLTextureCache::BindResult::flags
extern "C" Q_DECL_EXPORT
int ritual_get_19QOpenGLTextureCache10BindResult5flags(
    QOpenGLTextureCache::BindResult *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member BindResultFlags
//      QOpenGLTextureCache::BindResult::flags
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpenGLTextureCache10BindResult5flags(
    QOpenGLTextureCache::BindResult *self,
    int value) {
  self->flags = QFlags<QOpenGLTextureCache::BindResultFlag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLTextureCache::BindResult, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLTextureCache_BindResult() {
  return new QMetaType(QMetaType::fromType<QOpenGLTextureCache::BindResult>());
}
