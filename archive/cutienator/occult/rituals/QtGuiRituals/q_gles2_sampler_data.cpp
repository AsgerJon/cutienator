//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2SamplerData::~QGles2SamplerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGles2SamplerDataD1Ev(QGles2SamplerData *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2SamplerData::QGles2SamplerData()
extern "C" Q_DECL_EXPORT
QGles2SamplerData *ritual_ZN17QGles2SamplerDataC1Ev() {
  return new QGles2SamplerData();
}

//  QGles2SamplerData::QGles2SamplerData(const QGles2SamplerData &other)
extern "C" Q_DECL_EXPORT
QGles2SamplerData *ritual_ZN17QGles2SamplerDataC1ERKS_(
    const QGles2SamplerData *other) {
  return new QGles2SamplerData(*other);
}

//  reads the data member GLenum QGles2SamplerData::glminfilter
extern "C" Q_DECL_EXPORT
GLenum ritual_get_17QGles2SamplerData11glminfilter(QGles2SamplerData *self) {
  return self->glminfilter;
}

//  writes the data member GLenum QGles2SamplerData::glminfilter
extern "C" Q_DECL_EXPORT
void ritual_set_17QGles2SamplerData11glminfilter(
    QGles2SamplerData *self,
    GLenum value) {
  self->glminfilter = value;
}

//  reads the data member GLenum QGles2SamplerData::glmagfilter
extern "C" Q_DECL_EXPORT
GLenum ritual_get_17QGles2SamplerData11glmagfilter(QGles2SamplerData *self) {
  return self->glmagfilter;
}

//  writes the data member GLenum QGles2SamplerData::glmagfilter
extern "C" Q_DECL_EXPORT
void ritual_set_17QGles2SamplerData11glmagfilter(
    QGles2SamplerData *self,
    GLenum value) {
  self->glmagfilter = value;
}

//  reads the data member GLenum QGles2SamplerData::glwraps
extern "C" Q_DECL_EXPORT
GLenum ritual_get_17QGles2SamplerData7glwraps(QGles2SamplerData *self) {
  return self->glwraps;
}

//  writes the data member GLenum QGles2SamplerData::glwraps
extern "C" Q_DECL_EXPORT
void ritual_set_17QGles2SamplerData7glwraps(
    QGles2SamplerData *self,
    GLenum value) {
  self->glwraps = value;
}

//  reads the data member GLenum QGles2SamplerData::glwrapt
extern "C" Q_DECL_EXPORT
GLenum ritual_get_17QGles2SamplerData7glwrapt(QGles2SamplerData *self) {
  return self->glwrapt;
}

//  writes the data member GLenum QGles2SamplerData::glwrapt
extern "C" Q_DECL_EXPORT
void ritual_set_17QGles2SamplerData7glwrapt(
    QGles2SamplerData *self,
    GLenum value) {
  self->glwrapt = value;
}

//  reads the data member GLenum QGles2SamplerData::glwrapr
extern "C" Q_DECL_EXPORT
GLenum ritual_get_17QGles2SamplerData7glwrapr(QGles2SamplerData *self) {
  return self->glwrapr;
}

//  writes the data member GLenum QGles2SamplerData::glwrapr
extern "C" Q_DECL_EXPORT
void ritual_set_17QGles2SamplerData7glwrapr(
    QGles2SamplerData *self,
    GLenum value) {
  self->glwrapr = value;
}

//  reads the data member GLenum QGles2SamplerData::gltexcomparefunc
extern "C" Q_DECL_EXPORT
GLenum ritual_get_17QGles2SamplerData16gltexcomparefunc(
    QGles2SamplerData *self) {
  return self->gltexcomparefunc;
}

//  writes the data member GLenum QGles2SamplerData::gltexcomparefunc
extern "C" Q_DECL_EXPORT
void ritual_set_17QGles2SamplerData16gltexcomparefunc(
    QGles2SamplerData *self,
    GLenum value) {
  self->gltexcomparefunc = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2SamplerData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2SamplerData() {
  return new QMetaType(QMetaType::fromType<QGles2SamplerData>());
}

#endif  // QT_CONFIG(opengl)
