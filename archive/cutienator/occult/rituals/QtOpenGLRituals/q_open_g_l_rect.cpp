//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopengl2pexvertexarray_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopengl2pexvertexarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QOpenGLRect::QOpenGLRect(const QRectF &r)
extern "C" Q_DECL_EXPORT
QOpenGLRect *ritual_ZN11QOpenGLRectC1ERK6QRectF(const QRectF *r) {
  return new QOpenGLRect(*r);
}

//  QOpenGLRect::QOpenGLRect(GLfloat l, GLfloat t, GLfloat r, GLfloat b)
extern "C" Q_DECL_EXPORT
QOpenGLRect *ritual_ZN11QOpenGLRectC1Effff(
    GLfloat l,
    GLfloat t,
    GLfloat r,
    GLfloat b) {
  return new QOpenGLRect(l, t, r, b);
}

//  QRectF QOpenGLRect::operator QRectF() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QOpenGLRectcv6QRectFEv(const QOpenGLRect *self) {
  return new QRectF(self->operator QRectF());
}

//  QOpenGLRect::~QOpenGLRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QOpenGLRectD1Ev(QOpenGLRect *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOpenGLRect::QOpenGLRect(const QOpenGLRect &other)
extern "C" Q_DECL_EXPORT
QOpenGLRect *ritual_ZN11QOpenGLRectC1ERKS_(const QOpenGLRect *other) {
  return new QOpenGLRect(*other);
}

//  reads the data member GLfloat QOpenGLRect::left
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_11QOpenGLRect4left(QOpenGLRect *self) {
  return self->left;
}

//  writes the data member GLfloat QOpenGLRect::left
extern "C" Q_DECL_EXPORT
void ritual_set_11QOpenGLRect4left(QOpenGLRect *self, GLfloat value) {
  self->left = value;
}

//  reads the data member GLfloat QOpenGLRect::top
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_11QOpenGLRect3top(QOpenGLRect *self) {
  return self->top;
}

//  writes the data member GLfloat QOpenGLRect::top
extern "C" Q_DECL_EXPORT
void ritual_set_11QOpenGLRect3top(QOpenGLRect *self, GLfloat value) {
  self->top = value;
}

//  reads the data member GLfloat QOpenGLRect::right
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_11QOpenGLRect5right(QOpenGLRect *self) {
  return self->right;
}

//  writes the data member GLfloat QOpenGLRect::right
extern "C" Q_DECL_EXPORT
void ritual_set_11QOpenGLRect5right(QOpenGLRect *self, GLfloat value) {
  self->right = value;
}

//  reads the data member GLfloat QOpenGLRect::bottom
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_11QOpenGLRect6bottom(QOpenGLRect *self) {
  return self->bottom;
}

//  writes the data member GLfloat QOpenGLRect::bottom
extern "C" Q_DECL_EXPORT
void ritual_set_11QOpenGLRect6bottom(QOpenGLRect *self, GLfloat value) {
  self->bottom = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLRect, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLRect() {
  return new QMetaType(QMetaType::fromType<QOpenGLRect>());
}
