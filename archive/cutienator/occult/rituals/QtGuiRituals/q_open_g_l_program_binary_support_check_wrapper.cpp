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

//  QOpenGLProgramBinarySupportCheck
//      *QOpenGLProgramBinarySupportCheckWrapper::get(QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinarySupportCheck *ritual_ZN39QOpenGLProgramBinarySupportCheckWrapper3getEP14QOpenGLContext(
    QOpenGLProgramBinarySupportCheckWrapper *self,
    QOpenGLContext *context) {
  return self->get(context);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QOpenGLProgramBinarySupportCheckWrapper::QOpenGLProgramBinarySupportCheck
//      Wrapper()
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinarySupportCheckWrapper *ritual_ZN39QOpenGLProgramBinarySupportCheckWrapperC1Ev() {
  return new QOpenGLProgramBinarySupportCheckWrapper();
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLProgramBinarySupportCheckWrapper, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLProgramBinarySupportCheckWrapper() {
  return new QMetaType(QMetaType::fromType<QOpenGLProgramBinarySupportCheckWrapper>());
}

#endif  // QT_CONFIG(opengl)
