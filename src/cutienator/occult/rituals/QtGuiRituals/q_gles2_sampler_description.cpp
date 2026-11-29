//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2SamplerDescription::~QGles2SamplerDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGles2SamplerDescriptionD1Ev(
    QGles2SamplerDescription *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2SamplerDescription::QGles2SamplerDescription()
extern "C" Q_DECL_EXPORT
QGles2SamplerDescription *ritual_ZN24QGles2SamplerDescriptionC1Ev() {
  return new QGles2SamplerDescription();
}

//  QGles2SamplerDescription::QGles2SamplerDescription(const
//      QGles2SamplerDescription &other)
extern "C" Q_DECL_EXPORT
QGles2SamplerDescription *ritual_ZN24QGles2SamplerDescriptionC1ERKS_(
    const QGles2SamplerDescription *other) {
  return new QGles2SamplerDescription(*other);
}

//  reads the data member int QGles2SamplerDescription::glslLocation
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2SamplerDescription12glslLocation(
    QGles2SamplerDescription *self) {
  return self->glslLocation;
}

//  writes the data member int QGles2SamplerDescription::glslLocation
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2SamplerDescription12glslLocation(
    QGles2SamplerDescription *self,
    int value) {
  self->glslLocation = value;
}

//  reads the data member int QGles2SamplerDescription::combinedBinding
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2SamplerDescription15combinedBinding(
    QGles2SamplerDescription *self) {
  return self->combinedBinding;
}

//  writes the data member int QGles2SamplerDescription::combinedBinding
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2SamplerDescription15combinedBinding(
    QGles2SamplerDescription *self,
    int value) {
  self->combinedBinding = value;
}

//  reads the data member int QGles2SamplerDescription::tbinding
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2SamplerDescription8tbinding(
    QGles2SamplerDescription *self) {
  return self->tbinding;
}

//  writes the data member int QGles2SamplerDescription::tbinding
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2SamplerDescription8tbinding(
    QGles2SamplerDescription *self,
    int value) {
  self->tbinding = value;
}

//  reads the data member int QGles2SamplerDescription::sbinding
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2SamplerDescription8sbinding(
    QGles2SamplerDescription *self) {
  return self->sbinding;
}

//  writes the data member int QGles2SamplerDescription::sbinding
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2SamplerDescription8sbinding(
    QGles2SamplerDescription *self,
    int value) {
  self->sbinding = value;
}

#endif  // QT_CONFIG(opengl)
