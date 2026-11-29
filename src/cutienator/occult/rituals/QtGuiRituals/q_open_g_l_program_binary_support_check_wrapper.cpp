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
