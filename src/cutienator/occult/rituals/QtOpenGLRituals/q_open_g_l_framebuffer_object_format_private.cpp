//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglframebufferobject_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglframebufferobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLFramebufferObjectFormatPrivate::QOpenGLFramebufferObjectFormatPriv
//      ate()
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectFormatPrivate *ritual_ZN37QOpenGLFramebufferObjectFormatPrivateC1Ev() {
  return new QOpenGLFramebufferObjectFormatPrivate();
}

//  QOpenGLFramebufferObjectFormatPrivate::QOpenGLFramebufferObjectFormatPriv
//      ate(const QOpenGLFramebufferObjectFormatPrivate *other)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectFormatPrivate *ritual_ZN37QOpenGLFramebufferObjectFormatPrivateC1EPKS_(
    const QOpenGLFramebufferObjectFormatPrivate *other) {
  return new QOpenGLFramebufferObjectFormatPrivate(other);
}

//  bool QOpenGLFramebufferObjectFormatPrivate::equals(const
//      QOpenGLFramebufferObjectFormatPrivate *other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN37QOpenGLFramebufferObjectFormatPrivate6equalsEPKS_(
    QOpenGLFramebufferObjectFormatPrivate *self,
    const QOpenGLFramebufferObjectFormatPrivate *other) {
  return self->equals(other);
}

//  QOpenGLFramebufferObjectFormatPrivate::~QOpenGLFramebufferObjectFormatPri
//      vate()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QOpenGLFramebufferObjectFormatPrivateD1Ev(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  QOpenGLFramebufferObjectFormatPrivate::QOpenGLFramebufferObjectFormatPriv
//      ate(const QOpenGLFramebufferObjectFormatPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectFormatPrivate *ritual_ZN37QOpenGLFramebufferObjectFormatPrivateC1ERKS_(
    const QOpenGLFramebufferObjectFormatPrivate *other) {
  return new QOpenGLFramebufferObjectFormatPrivate(*other);
}

//  reads the data member QAtomicInt
//      QOpenGLFramebufferObjectFormatPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_37QOpenGLFramebufferObjectFormatPrivate3ref(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt
//      QOpenGLFramebufferObjectFormatPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_37QOpenGLFramebufferObjectFormatPrivate3ref(
    QOpenGLFramebufferObjectFormatPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member int QOpenGLFramebufferObjectFormatPrivate::samples
extern "C" Q_DECL_EXPORT
int ritual_get_37QOpenGLFramebufferObjectFormatPrivate7samples(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  return self->samples;
}

//  writes the data member int QOpenGLFramebufferObjectFormatPrivate::samples
extern "C" Q_DECL_EXPORT
void ritual_set_37QOpenGLFramebufferObjectFormatPrivate7samples(
    QOpenGLFramebufferObjectFormatPrivate *self,
    int value) {
  self->samples = value;
}

//  reads the data member QOpenGLFramebufferObject::Attachment
//      QOpenGLFramebufferObjectFormatPrivate::attachment
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject::Attachment ritual_get_37QOpenGLFramebufferObjectFormatPrivate10attachment(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  return self->attachment;
}

//  writes the data member QOpenGLFramebufferObject::Attachment
//      QOpenGLFramebufferObjectFormatPrivate::attachment
extern "C" Q_DECL_EXPORT
void ritual_set_37QOpenGLFramebufferObjectFormatPrivate10attachment(
    QOpenGLFramebufferObjectFormatPrivate *self,
    QOpenGLFramebufferObject::Attachment value) {
  self->attachment = value;
}

//  reads the data member GLenum
//      QOpenGLFramebufferObjectFormatPrivate::target
extern "C" Q_DECL_EXPORT
GLenum ritual_get_37QOpenGLFramebufferObjectFormatPrivate6target(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  return self->target;
}

//  writes the data member GLenum
//      QOpenGLFramebufferObjectFormatPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_37QOpenGLFramebufferObjectFormatPrivate6target(
    QOpenGLFramebufferObjectFormatPrivate *self,
    GLenum value) {
  self->target = value;
}

//  reads the data member GLenum
//      QOpenGLFramebufferObjectFormatPrivate::internal_format
extern "C" Q_DECL_EXPORT
GLenum ritual_get_37QOpenGLFramebufferObjectFormatPrivate15internal_format(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  return self->internal_format;
}

//  writes the data member GLenum
//      QOpenGLFramebufferObjectFormatPrivate::internal_format
extern "C" Q_DECL_EXPORT
void ritual_set_37QOpenGLFramebufferObjectFormatPrivate15internal_format(
    QOpenGLFramebufferObjectFormatPrivate *self,
    GLenum value) {
  self->internal_format = value;
}

//  reads the data member uint QOpenGLFramebufferObjectFormatPrivate::mipmap
extern "C" Q_DECL_EXPORT
uint ritual_get_37QOpenGLFramebufferObjectFormatPrivate6mipmap(
    QOpenGLFramebufferObjectFormatPrivate *self) {
  return self->mipmap;
}

//  writes the data member uint QOpenGLFramebufferObjectFormatPrivate::mipmap
extern "C" Q_DECL_EXPORT
void ritual_set_37QOpenGLFramebufferObjectFormatPrivate6mipmap(
    QOpenGLFramebufferObjectFormatPrivate *self,
    uint value) {
  self->mipmap = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLFramebufferObjectFormatPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFramebufferObjectFormatPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLFramebufferObjectFormatPrivate>());
}
