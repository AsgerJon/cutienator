//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglfunctions.h>

//  QOpenGLFunctionsPrivate::~QOpenGLFunctionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOpenGLFunctionsPrivateD1Ev(QOpenGLFunctionsPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QOpenGLFunctionsPrivate::QOpenGLFunctionsPrivate(const
//      QOpenGLFunctionsPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctionsPrivate *ritual_ZN23QOpenGLFunctionsPrivateC1ERKS_(
    const QOpenGLFunctionsPrivate *other) {
  return new QOpenGLFunctionsPrivate(*other);
}

#endif  // !defined(QT_NO_OPENGL)
