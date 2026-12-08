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

//  QGles2UniformState::~QGles2UniformState()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGles2UniformStateD1Ev(QGles2UniformState *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2UniformState::QGles2UniformState()
extern "C" Q_DECL_EXPORT
QGles2UniformState *ritual_ZN18QGles2UniformStateC1Ev() {
  return new QGles2UniformState();
}

//  QGles2UniformState::QGles2UniformState(const QGles2UniformState &other)
extern "C" Q_DECL_EXPORT
QGles2UniformState *ritual_ZN18QGles2UniformStateC1ERKS_(
    const QGles2UniformState *other) {
  return new QGles2UniformState(*other);
}

//  reads the data member int QGles2UniformState::componentCount
extern "C" Q_DECL_EXPORT
int ritual_get_18QGles2UniformState14componentCount(
    QGles2UniformState *self) {
  return self->componentCount;
}

//  writes the data member int QGles2UniformState::componentCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QGles2UniformState14componentCount(
    QGles2UniformState *self,
    int value) {
  self->componentCount = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2UniformState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2UniformState() {
  return new QMetaType(QMetaType::fromType<QGles2UniformState>());
}

#endif  // QT_CONFIG(opengl)
