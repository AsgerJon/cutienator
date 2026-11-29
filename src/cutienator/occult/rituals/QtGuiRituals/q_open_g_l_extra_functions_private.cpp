//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglextrafunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglextrafunctions.h>

//  QOpenGLExtraFunctionsPrivate::~QOpenGLExtraFunctionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOpenGLExtraFunctionsPrivateD1Ev(
    QOpenGLExtraFunctionsPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QOpenGLExtraFunctionsPrivate::QOpenGLExtraFunctionsPrivate(const
//      QOpenGLExtraFunctionsPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLExtraFunctionsPrivate *ritual_ZN28QOpenGLExtraFunctionsPrivateC1ERKS_(
    const QOpenGLExtraFunctionsPrivate *other) {
  return new QOpenGLExtraFunctionsPrivate(*other);
}

#endif  // !defined(QT_NO_OPENGL)
