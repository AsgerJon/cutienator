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

//  QGles2UniformDescription::~QGles2UniformDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGles2UniformDescriptionD1Ev(
    QGles2UniformDescription *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2UniformDescription::QGles2UniformDescription()
extern "C" Q_DECL_EXPORT
QGles2UniformDescription *ritual_ZN24QGles2UniformDescriptionC1Ev() {
  return new QGles2UniformDescription();
}

//  QGles2UniformDescription::QGles2UniformDescription(const
//      QGles2UniformDescription &other)
extern "C" Q_DECL_EXPORT
QGles2UniformDescription *ritual_ZN24QGles2UniformDescriptionC1ERKS_(
    const QGles2UniformDescription *other) {
  return new QGles2UniformDescription(*other);
}

//  reads the data member QShaderDescription::VariableType
//      QGles2UniformDescription::type
extern "C" Q_DECL_EXPORT
QShaderDescription::VariableType ritual_get_24QGles2UniformDescription4type(
    QGles2UniformDescription *self) {
  return self->type;
}

//  writes the data member QShaderDescription::VariableType
//      QGles2UniformDescription::type
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2UniformDescription4type(
    QGles2UniformDescription *self,
    QShaderDescription::VariableType value) {
  self->type = value;
}

//  reads the data member int QGles2UniformDescription::glslLocation
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2UniformDescription12glslLocation(
    QGles2UniformDescription *self) {
  return self->glslLocation;
}

//  writes the data member int QGles2UniformDescription::glslLocation
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2UniformDescription12glslLocation(
    QGles2UniformDescription *self,
    int value) {
  self->glslLocation = value;
}

//  reads the data member int QGles2UniformDescription::binding
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2UniformDescription7binding(
    QGles2UniformDescription *self) {
  return self->binding;
}

//  writes the data member int QGles2UniformDescription::binding
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2UniformDescription7binding(
    QGles2UniformDescription *self,
    int value) {
  self->binding = value;
}

//  reads the data member quint32 QGles2UniformDescription::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_24QGles2UniformDescription6offset(
    QGles2UniformDescription *self) {
  return self->offset;
}

//  writes the data member quint32 QGles2UniformDescription::offset
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2UniformDescription6offset(
    QGles2UniformDescription *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32 QGles2UniformDescription::size
extern "C" Q_DECL_EXPORT
quint32 ritual_get_24QGles2UniformDescription4size(
    QGles2UniformDescription *self) {
  return self->size;
}

//  writes the data member quint32 QGles2UniformDescription::size
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2UniformDescription4size(
    QGles2UniformDescription *self,
    quint32 value) {
  self->size = value;
}

//  reads the data member int QGles2UniformDescription::arrayDim
extern "C" Q_DECL_EXPORT
int ritual_get_24QGles2UniformDescription8arrayDim(
    QGles2UniformDescription *self) {
  return self->arrayDim;
}

//  writes the data member int QGles2UniformDescription::arrayDim
extern "C" Q_DECL_EXPORT
void ritual_set_24QGles2UniformDescription8arrayDim(
    QGles2UniformDescription *self,
    int value) {
  self->arrayDim = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2UniformDescription, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2UniformDescription() {
  return new QMetaType(QMetaType::fromType<QGles2UniformDescription>());
}

#endif  // QT_CONFIG(opengl)
